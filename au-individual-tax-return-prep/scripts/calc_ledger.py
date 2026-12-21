#!/usr/bin/env python3
"""Decimal-arithmetic calculation ledger for a version-one Australian individual return.

The script holds NO tax rates. Every rate, threshold and rounding rule comes from the
practice rates file for the selected income year (practice-rates/<year>.json, shaped like
assets/year_parameters_template.json), which a person at the practice has checked against
ATO pages and signed off (verification.status = AGENT_VERIFIED). The script refuses to run
if the file is not signed off or any parameter or source is missing, and it withholds the
net refund/payable figure when any required component is unresolved.

Usage:
    python calc_ledger.py --params practice-rates/2024-25.json --case case_inputs.json [--json]
"""
import argparse
import json
import sys
from decimal import Decimal, ROUND_FLOOR, ROUND_HALF_UP, InvalidOperation

RESOLVED_STATES = {"verified_not_applicable", "calculated"}
ROUNDING_METHODS = {"none", "floor_dollar", "half_up_cent"}


class ParamError(Exception):
    pass


def D(value, label):
    if value is None:
        raise ParamError(f"Missing value: {label}")
    try:
        return Decimal(str(value))
    except InvalidOperation:
        raise ParamError(f"Not a number: {label} = {value!r}")


def rnd(value, method, label):
    if method not in ROUNDING_METHODS:
        raise ParamError(f"Unverified or unknown rounding method for {label}: {method!r}")
    if method == "none":
        return value
    if method == "floor_dollar":
        return value.quantize(Decimal("1"), rounding=ROUND_FLOOR)
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def check_source(block, label):
    src = block.get("source") or {}
    missing = [k for k in ("title", "url", "section", "accessed") if not src.get(k)]
    if missing:
        raise ParamError(f"Source for {label} incomplete: missing {', '.join(missing)}")
    url = src["url"]
    allowed = ("https://www.ato.gov.au/", "https://ato.gov.au/")
    if not url.startswith(allowed):
        raise ParamError(f"Source URL for {label} is not on an approved ATO host: {url}")
    return src


def money(x):
    return f"{x:,.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--params", required=True)
    ap.add_argument("--case", required=True)
    ap.add_argument("--json", action="store_true", help="emit JSON instead of Markdown")
    args = ap.parse_args()

    with open(args.params) as f:
        p = json.load(f)
    with open(args.case) as f:
        c = json.load(f)

    lines = []
    blockers = []

    try:
        if not p.get("income_year"):
            raise ParamError("Missing income_year in parameters")
        ver = p.get("verification") or {}
        if ver.get("status") != "AGENT_VERIFIED" or not ver.get("verified_by") or not ver.get("verified_on"):
            raise ParamError(
                "Rates file is not signed off: verification.status must be AGENT_VERIFIED "
                "with verified_by and verified_on completed")
        rates_label = f"practice rates file, agent-verified by {ver['verified_by']} on {ver['verified_on']}"
        if c.get("income_year") != p["income_year"]:
            raise ParamError(
                f"Income year mismatch: case {c.get('income_year')!r} vs params {p['income_year']!r}")

        # 1. Gross salary/wages
        gross = D(c.get("gross_salary_wages"), "gross_salary_wages")
        lines.append(("Gross taxable salary/wages", "From final income statement", gross, "as stated", "case evidence"))

        # 2. Deductions (agent-approved only)
        deds = c.get("approved_deductions", [])
        if deds is None:
            raise ParamError("approved_deductions is missing: use [] only if the agent confirmed none")
        total_ded = Decimal("0")
        for d in deds:
            if d.get("agent_approved") is not True:
                blockers.append(f"Deduction not agent-approved, excluded: {d.get('description')}")
                continue
            if not d.get("evidence"):
                blockers.append(f"Deduction lacks an evidence reference: {d.get('description')}")
            total_ded += D(d.get("amount"), f"deduction {d.get('description')}")
        lines.append(("Less: approved deductions", f"Sum of {len(deds)} item(s), approved only", total_ded, "none", "agent approval + evidence refs"))
        if total_ded > gross:
            blockers.append("Deductions exceed income: refer to the agent (loss/special rules outside v1)")

        # 3. Taxable income
        tir = p["taxable_income_rounding"]
        src_ti = check_source(tir, "taxable income rounding")
        ti = rnd(gross - total_ded, tir.get("method"), "taxable income")
        if ti < 0:
            ti = Decimal("0")
        lines.append(("Taxable income", "gross - deductions", ti, tir["method"], src_ti["url"]))

        # 4. Income tax on resident brackets (marginal)
        rb = p["resident_brackets"]
        src_rb = check_source(rb, "resident brackets")
        brackets = sorted(
            [(D(b.get("threshold"), "bracket threshold"), D(b.get("rate"), "bracket rate")) for b in rb.get("brackets", [])],
            key=lambda t: t[0])
        if not brackets:
            raise ParamError("No resident brackets supplied")
        tax = Decimal("0")
        parts = []
        for i, (thr, rate) in enumerate(brackets):
            upper = brackets[i + 1][0] if i + 1 < len(brackets) else None
            if ti <= thr:
                break
            slice_top = ti if upper is None else min(ti, upper)
            portion = (slice_top - thr) * rate
            tax += portion
            if rate:
                parts.append(f"{rate}x({money(slice_top)}-{money(thr)})")
        tax = rnd(tax, rb.get("result_rounding"), "income tax")
        lines.append(("Income tax (resident rates)", " + ".join(parts) or "0", tax, rb["result_rounding"], src_rb["url"]))

        # 5. LITO
        lito_p = p["low_income_tax_offset"]
        src_l = check_source(lito_p, "LITO")
        if lito_p.get("applies") is None:
            raise ParamError("LITO 'applies' not verified")
        lito = Decimal("0")
        if lito_p["applies"]:
            lito = D(lito_p.get("max_offset"), "LITO max_offset")
            for s in lito_p.get("taper_segments", []):
                frm = D(s.get("from"), "LITO segment from")
                rate = D(s.get("rate"), "LITO segment rate")
                to = None if s.get("to") is None else D(s["to"], "LITO segment to")
                if ti > frm:
                    top = ti if to is None else min(ti, to)
                    lito -= (top - frm) * rate
            lito = max(lito, Decimal("0"))
            lito = rnd(lito, lito_p.get("result_rounding"), "LITO")
            if lito_p.get("non_refundable_cannot_reduce_below_zero") is None:
                raise ParamError("LITO refundability/floor treatment not verified")
        lito_used = min(lito, tax) if lito_p.get("non_refundable_cannot_reduce_below_zero") else lito
        lines.append(("Less: low income tax offset", f"computed {money(lito)}; applied {money(lito_used)}", lito_used, lito_p.get("result_rounding"), src_l["url"]))
        net_tax = tax - lito_used

        # 6. Medicare levy (single, with low-income shade-in)
        ml = p["medicare_levy"]
        src_m = check_source(ml, "Medicare levy")
        rate = D(ml.get("rate"), "Medicare rate")
        low = D(ml.get("low_income_threshold"), "Medicare low-income threshold")
        shade = D(ml.get("shade_in_rate"), "Medicare shade-in rate")
        if ti <= low:
            levy, formula = Decimal("0"), f"TI <= {money(low)}: nil"
        else:
            full, shaded = ti * rate, (ti - low) * shade
            levy = min(full, shaded)
            formula = f"min({rate}x{money(ti)}, {shade}x({money(ti)}-{money(low)}))"
        levy = rnd(levy, ml.get("result_rounding"), "Medicare levy")
        lines.append(("Medicare levy", formula, levy, ml["result_rounding"], src_m["url"]))

        # 7a. Medicare levy surcharge screen (screening only; v1 does not calculate MLS)
        mls_p = p.get("medicare_levy_surcharge_screen")
        mls_c = c.get("mls_screen")
        if mls_c is not None:
            if not mls_p:
                blockers.append("MLS screen requested but rates file has no medicare_levy_surcharge_screen block")
            else:
                src_s = check_source(mls_p, "MLS screen")
                thr = D(mls_p.get("single_base_threshold"), "MLS single base threshold")
                cover = mls_c.get("hospital_cover_full_year")
                fam = mls_c.get("spouse_or_dependants")
                inc = mls_c.get("income_for_mls_purposes")
                if fam is not False or cover is None or inc is None:
                    state, why = "unresolved", "family status, cover or income for MLS purposes not established"
                elif cover is True:
                    state, why = "verified_not_applicable", "appropriate hospital cover all year"
                elif D(inc, "income for MLS purposes") <= thr:
                    state, why = "verified_not_applicable", f"income for MLS purposes {money(D(inc, 'mls income'))} <= single threshold {money(thr)}"
                else:
                    state, why = "unresolved", "above threshold without full-year cover: surcharge applies, outside v1 calculation"
                if state not in RESOLVED_STATES:
                    blockers.append(f"Component unresolved: Medicare levy surcharge ({why})")
                lines.append(("Medicare levy surcharge (screen)", why, None, "-", src_s["url"]))

        # 7b. Other components
        for name, state in (c.get("other_components") or {}).items():
            if state not in RESOLVED_STATES:
                blockers.append(f"Component unresolved: {name} ({state})")
            lines.append((f"Other component: {name}", state, None, "-", "agent/evidence"))

        payg = D(c.get("payg_withheld"), "payg_withheld")

    except (ParamError, KeyError) as e:
        print(f"STOPPED: {e}", file=sys.stderr)
        sys.exit(2)

    complete = not blockers
    liability = net_tax + levy
    result = {
        "case_reference": c.get("case_reference"),
        "income_year": p["income_year"],
        "rates_basis": rates_label,
        "lines": [
            {"line": l[0], "formula": l[1], "result": None if l[2] is None else str(l[2]), "rounding": l[3], "source": l[4]}
            for l in lines
        ],
        "subtotal_tax_after_lito_plus_medicare": str(liability),
        "payg_withheld": str(payg),
        "blockers": blockers,
        "total_estimated_liability": str(liability) if complete else None,
        "estimated_refund_or_payable": str(payg - liability) if complete else None,
    }

    if args.json:
        print(json.dumps(result, indent=2))
        return

    print(f"## Calculation ledger: {result['case_reference']} ({result['income_year']})\n")
    print(f"Rates basis: {result['rates_basis']} (agent-supplied; not independently re-fetched by the assistant)\n")
    print("| Line | Formula | Result | Rounding | Source |\n|---|---|---|---|---|")
    for l in result["lines"]:
        r = "" if l["result"] is None else money(Decimal(l["result"]))
        print(f"| {l['line']} | {l['formula']} | {r} | {l['rounding']} | {l['source']} |")
    print(f"\nSubtotal (tax after LITO + Medicare levy): {money(liability)}")
    print(f"PAYG withheld: {money(payg)}")
    if complete:
        diff = payg - liability
        label = "Estimated refund" if diff >= 0 else "Estimated amount payable"
        print(f"Total estimated liability: {money(liability)}")
        print(f"{label}: {money(abs(diff))}")
        print("\n_Estimate before any unverified ATO account adjustments or debt offsets; not a promise of payment._")
    else:
        print("\n**Final refund/payable withheld. Blockers:**")
        for b in blockers:
            print(f"- {b}")


if __name__ == "__main__":
    main()
