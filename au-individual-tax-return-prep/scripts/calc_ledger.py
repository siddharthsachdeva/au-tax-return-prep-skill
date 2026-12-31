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
from datetime import date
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


def days_in_income_year(label):
    """'2023-24' -> 366 (1 July 2023 to 30 June 2024)."""
    try:
        start = int(str(label)[:4])
        return (date(start + 1, 7, 1) - date(start, 7, 1)).days
    except ValueError:
        raise ParamError(f"income_year must look like 2024-25, got {label!r}")


def levy_exemption(med):
    """Return (state, reason). State is 'none', 'full_year' or 'unresolved'."""
    ex = med.get("levy_exemption")
    if ex == "none":
        return "none", ""
    if ex == "full_year":
        if med.get("spouse_or_dependants") is not False:
            return "unresolved", "exemption claimed, but spouse/dependants not ruled out"
        if med.get("exemption_agent_approved") is not True or not med.get("exemption_evidence"):
            return "unresolved", "exemption needs agent approval and an evidence reference"
        return "full_year", "full-year exemption approved by the agent"
    if ex == "part_year":
        return "unresolved", "part-year exemption is outside v1"
    return "unresolved", "Medicare entitlement/exemption not established"


def surcharge(med, sp, exemption, ti, low_threshold, year_days):
    """Medicare levy surcharge for a single person. Returns (state, reason, amount)."""
    tiers = [(D(x.get("above"), "surcharge tier threshold"), D(x.get("rate"), "surcharge tier rate"))
             for x in sp.get("single_tiers") or []]
    if not tiers or tiers != sorted(tiers) or len({a for a, _ in tiers}) != len(tiers):
        raise ParamError("Surcharge single_tiers must be listed in ascending order")

    if med.get("spouse_or_dependants") is not False:
        return "unresolved", "spouse/dependants present or not established: family tiers are outside v1", None
    if exemption == "full_year":
        return "verified_not_applicable", "exempt from the Medicare levy all year, no dependants", None

    days = med.get("days_without_hospital_cover")
    if days is not None and (type(days) is not int or not 0 <= days <= year_days):
        raise ParamError(f"days_without_hospital_cover must be a whole number from 0 to {year_days}")
    if days == 0:
        return "verified_not_applicable", "appropriate hospital cover all year", None

    if (med.get("reportable_fringe_benefits") is None or med.get("reportable_super_contributions") is None
            or med.get("other_mls_income_confirmed_none") is not True):
        return "unresolved", "income for surcharge purposes not established", None
    fringe = D(med["reportable_fringe_benefits"], "reportable_fringe_benefits")
    supr = D(med["reportable_super_contributions"], "reportable_super_contributions")
    if fringe < 0 or supr < 0:
        raise ParamError("Reportable fringe benefits and super contributions cannot be negative")
    income = ti + fringe + supr
    if income <= tiers[0][0]:
        return ("verified_not_applicable",
                f"income for surcharge purposes {money(income)} <= single threshold {money(tiers[0][0])}", None)
    if days is None:
        return "unresolved", f"income for surcharge purposes {money(income)} is over the threshold; days without cover not established", None
    if exemption != "none":
        return "unresolved", "over the threshold, and the levy exemption is unresolved", None
    if ti <= low_threshold:
        return "unresolved", "over the threshold, but taxable income is in the low-income range: refer to the agent", None

    # The tier is set by income for surcharge purposes; the rate applies only to
    # taxable income plus reportable fringe benefits.
    rate = [r for above, r in tiers if income > above][-1]
    amount = rnd((ti + fringe) * rate * days / year_days, sp.get("result_rounding"), "Medicare levy surcharge")
    return ("calculated",
            f"{rate}x({money(ti)}+{money(fringe)})x{days}/{year_days} days; tier set by income of {money(income)}", amount)


def loan_tiers(rule):
    """Validated repayment tiers: (from, over, base, rate), in ascending order.

    repayment = base + rate x (repayment income - over). 'over' of 0 charges the whole income,
    so one shape covers both whole-income years and marginal years.
    """
    tiers = [tuple(D(t.get(k), f"study loan tier {k}") for k in ("from", "over", "base", "rate"))
             for t in rule.get("tiers") or []]
    starts = [t[0] for t in tiers]
    if not tiers or starts != sorted(set(starts)):
        raise ParamError("Study loan tiers must be listed in ascending order")
    if any(over > start or min(over, base) < 0 or rate <= 0 for start, over, base, rate in tiers):
        raise ParamError("Study loan tier is not usable: check 'over', 'base' and 'rate'")
    return tiers


def study_loan(block, rule, med, ti, year):
    """Compulsory study loan repayment for a single person. Returns (state, reason, amount)."""
    if not block:
        return "unresolved", "study loan facts not supplied", None
    has_loan = block.get("has_loan")
    if has_loan is False:
        return "verified_not_applicable", "no study or training loan", None
    if not rule:
        return "unresolved", f"the rates file has no study loan rule for {year}", None
    check_source(rule, "study loan repayment")
    tiers = loan_tiers(rule)

    if (med.get("reportable_fringe_benefits") is None or med.get("reportable_super_contributions") is None
            or block.get("other_repayment_income_confirmed_none") is not True):
        return "unresolved", "repayment income not established", None
    fringe = D(med["reportable_fringe_benefits"], "reportable_fringe_benefits")
    supr = D(med["reportable_super_contributions"], "reportable_super_contributions")
    if fringe < 0 or supr < 0:
        raise ParamError("Reportable fringe benefits and super contributions cannot be negative")
    income = rnd(ti + fringe + supr, rule.get("income_rounding"), "repayment income")
    if income < tiers[0][0]:
        return "verified_not_applicable", f"repayment income {money(income)} is below {money(tiers[0][0])}", None
    if has_loan is not True:
        return "unresolved", f"repayment income {money(income)} is high enough for a repayment; loan not established", None
    if med.get("spouse_or_dependants") is not False:
        return "unresolved", "spouse/dependants present or not established: the low family income rule is outside v1", None
    if block.get("balance") is None or not block.get("evidence"):
        return "unresolved", "loan balance not established, or no evidence reference", None

    _, over, base, rate = [t for t in tiers if income >= t[0]][-1]
    amount = rnd(base + rate * (income - over), rule.get("result_rounding"), "study loan repayment")
    balance = D(block["balance"], "study loan balance")
    if balance < amount:
        return "unresolved", f"loan balance {money(balance)} is less than the calculated repayment: refer to the agent", None
    return "calculated", f"{money(base)} + {rate}x({money(income)}-{money(over)}); repayment income {money(income)}", amount


def read_statement(st):
    """Amounts from one income statement. Returns (amounts, reason); amounts is None if unusable."""
    if not st.get("evidence"):
        return None, "no evidence reference"
    if st.get("final") is not True:
        return None, "not confirmed as final or tax ready"
    if st.get("special_payments") is not False:
        return None, "lump sums, termination or other special payments are present or not ruled out"
    amounts = {}
    for key in ("gross", "payg_withheld", "reportable_fringe_benefits", "reportable_super_contributions"):
        if st.get(key) is None:
            return None, f"{key} not established"
        amounts[key] = D(st[key], key)
        if amounts[key] < 0:
            raise ParamError(f"{key} cannot be negative")
    if amounts["payg_withheld"] > amounts["gross"]:
        raise ParamError("payg_withheld is more than gross: check the figures")
    return amounts, ""


def employment(block, blockers):
    """Totals across income statements. Returns (totals, formula).

    A statement that can't be used is left out and named in the blockers. When one payer
    has two statements, neither is used until the agent says how they relate, because
    adding a correction to the original would count the same wages twice.
    """
    if block.get("all_employers_confirmed") is not True:
        blockers.append("Employment: not confirmed that every employer for the year is accounted for")
    statements = block.get("statements") or []
    if not statements:
        raise ParamError("employment.statements is empty: at least one income statement is needed")
    names = [" ".join(str(st.get("payer") or "").split()).casefold() for st in statements]
    if not all(names):
        raise ParamError("Every income statement needs a payer")
    totals = dict.fromkeys(("gross", "payg_withheld", "reportable_fringe_benefits", "reportable_super_contributions"), Decimal("0"))
    parts = []
    for st, name in zip(statements, names):
        if names.count(name) > 1 and st.get("same_payer_separate") is not True:
            blockers.append(f"Income statement excluded, {st['payer']}: more than one statement from this payer, "
                            "and the agent has not confirmed they are separate")
            continue
        amounts, why = read_statement(st)
        if amounts is None:
            blockers.append(f"Income statement excluded, {st['payer']}: {why}")
            continue
        for key in totals:
            totals[key] += amounts[key]
        parts.append(f"{st['payer']} {money(amounts['gross'])}")
    return totals, " + ".join(parts) or "no usable statement"


def check_reportable_totals(med, totals):
    """The medicare block holds the client's totals, so they can't be below the statements' sum."""
    for key in ("reportable_fringe_benefits", "reportable_super_contributions"):
        if med.get(key) is not None and D(med[key], key) < totals[key]:
            raise ParamError(f"medicare.{key} ({money(D(med[key], key))}) is less than the income statements show ({money(totals[key])})")


def client_share(item, kind):
    """The client's fraction of an account or shareholding. Returns (share or None, reason)."""
    joint = item.get("joint")
    if joint is False:
        if item.get("client_share") not in (None, 1, "1"):
            raise ParamError(f"client_share must be 1 or left out when the {kind} is not joint")
        return Decimal("1"), ""
    if joint is not True:
        return None, f"not established whether the {kind} is joint"
    if item.get("client_share") is None or item.get("share_agent_confirmed") is not True:
        return None, f"joint {kind}: the client's share is not confirmed by the agent"
    share = D(item["client_share"], "client_share")
    if not 0 < share <= 1:
        raise ParamError("client_share must be a fraction above 0 and up to 1, for example 0.5")
    return share, ""


def share_interest(acc):
    """Client's share of one account. Returns (gross interest, TFN tax withheld, reason).

    The first two are None when a fact is missing: the account is then left out of the
    ledger and the reason becomes a blocker, so a guess never reaches the result.
    """
    if not acc.get("evidence"):
        return None, None, "no evidence reference"
    share, why = client_share(acc, "account")
    if share is None:
        return None, None, why
    if acc.get("gross_interest") is None or acc.get("tfn_withheld") is None:
        return None, None, "gross interest or TFN tax withheld not established"
    gross = D(acc["gross_interest"], "gross_interest")
    withheld = D(acc["tfn_withheld"], "tfn_withheld")
    if gross < 0 or not 0 <= withheld <= gross:
        raise ParamError("gross_interest cannot be negative, and tfn_withheld must be between 0 and gross_interest")
    gross, withheld = gross * share, withheld * share
    prefill = acc.get("prefill_client_amount")
    if prefill is not None and acc.get("prefill_difference_resolved") is not True:
        prefill = D(prefill, "prefill_client_amount")
        if abs(prefill - gross) >= 1:
            return None, None, f"evidence gives {money(gross)} but ATO pre-fill shows {money(prefill)}"
    return gross, withheld, ""


def bank_interest(block, p, blockers):
    """Returns (total interest, TFN credit, formula, rounding, source)."""
    zero = Decimal("0")
    block = block or {}
    if block.get("all_accounts_confirmed") is not True:
        blockers.append("Bank interest: not confirmed that every account, or the absence of any, is accounted for")
    accounts = block.get("accounts") or []
    if not accounts:
        return zero, zero, "no interest accounts supplied", "-", "case evidence"
    rule = p.get("gross_interest_rounding")
    if not rule:
        raise ParamError("Rates file has no gross_interest_rounding block, needed when there is bank interest")
    src = check_source(rule, "gross interest rounding")
    total, credit, parts = zero, zero, []
    for i, acc in enumerate(accounts, 1):
        name = acc.get("description") or f"account {i}"
        gross, withheld, why = share_interest(acc)
        if gross is None:
            blockers.append(f"Bank interest excluded, {name}: {why}")
            continue
        total += gross
        credit += withheld
        parts.append(f"{name} {money(gross)}")
    total = rnd(total, rule.get("method"), "gross interest")
    credit = rnd(credit, "half_up_cent", "TFN tax withheld")
    return total, credit, "client's share: " + (" + ".join(parts) or "none usable"), rule["method"], src["url"]


DIVIDEND_PARTS = ("unfranked", "franked", "franking_credit", "tfn_withheld")


def share_dividend(item, company_rate):
    """Client's share of one dividend. Returns (amounts, reason); amounts is None if unusable."""
    if not item.get("evidence"):
        return None, "no evidence reference"
    if item.get("australian_company") is not True:
        return None, "not established as a dividend from an Australian company (funds, trusts and foreign shares are outside v1)"
    if item.get("paid_in_year") is not True:
        return None, "payment date not established as within the income year"
    share, why = client_share(item, "shareholding")
    if share is None:
        return None, why
    missing = [k for k in DIVIDEND_PARTS if item.get(k) is None]
    if missing:
        return None, f"{', '.join(missing)} not established"
    amounts = {k: D(item[k], k) for k in DIVIDEND_PARTS}
    if min(amounts.values()) < 0 or amounts["tfn_withheld"] > amounts["unfranked"]:
        raise ParamError("Dividend amounts cannot be negative, and tfn_withheld cannot be more than unfranked")
    most = amounts["franked"] * company_rate / (1 - company_rate)
    if amounts["franking_credit"] > most + Decimal("0.01"):
        return None, f"franking credit {money(amounts['franking_credit'])} is more than the franked amount allows ({money(most)})"
    amounts = {k: v * share for k, v in amounts.items()}
    prefill = item.get("prefill_client_total")
    if prefill is not None and item.get("prefill_difference_resolved") is not True:
        prefill = D(prefill, "prefill_client_total")
        total = amounts["unfranked"] + amounts["franked"] + amounts["franking_credit"]
        if abs(prefill - total) >= 1:
            return None, f"evidence gives {money(total)} with franking credits but ATO pre-fill shows {money(prefill)}"
    return amounts, ""


def dividend_income(block, rule, blockers):
    """Returns (totals, formulas, rounding, source). Totals are the client's share, rounded.

    A dividend with a missing fact is left out and named in the blockers. The franking
    credit counts twice on purpose: once as income, once as a credit against the bill.
    """
    totals = dict.fromkeys(DIVIDEND_PARTS, Decimal("0"))
    block = block or {}
    if block.get("all_holdings_confirmed") is not True:
        blockers.append("Dividends: not confirmed that every shareholding, or the absence of any, is accounted for")
    items = block.get("dividends") or []
    if not items:
        return totals, None, "-", "case evidence"
    if not rule:
        raise ParamError("Rates file has no dividends block, needed when there are dividends")
    src = check_source(rule, "dividends")
    company_rate = D(rule.get("company_tax_rate"), "company tax rate")
    limit = D(rule.get("small_shareholder_limit"), "small shareholder limit")
    if not 0 < company_rate < 1 or limit < 0:
        raise ParamError("Dividends company_tax_rate or small_shareholder_limit is not usable")
    parts = {k: [] for k in DIVIDEND_PARTS}
    for i, item in enumerate(items, 1):
        name = item.get("description") or f"dividend {i}"
        amounts, why = share_dividend(item, company_rate)
        if amounts is None:
            blockers.append(f"Dividend excluded, {name}: {why}")
            continue
        for k, v in amounts.items():
            totals[k] += v
            if v:
                parts[k].append(f"{name} {money(v)}")
    if totals["franking_credit"] >= limit and block.get("holding_rules_agent_confirmed") is not True:
        blockers.append(f"Franking credits of {money(totals['franking_credit'])} are not under the small shareholder limit "
                        f"of {money(limit)}: the agent has not confirmed the holding period rule")
    for k in DIVIDEND_PARTS:
        method = "half_up_cent" if k == "tfn_withheld" else rule.get("label_rounding")
        totals[k] = rnd(totals[k], method, f"dividends {k}")
    formulas = {k: "client's share: " + (" + ".join(v) or "nil") for k, v in parts.items()}
    return totals, formulas, rule["label_rounding"], src["url"]


def home_work(block, rule, year, blockers):
    """Fixed-rate working-from-home deduction. Returns (amount, formula, rounding, source).

    An unsettled claim is left out of the deductions and blocks the result.
    """
    def unresolved(why):
        blockers.append(f"Working-from-home claim unresolved, excluded: {why}")
        return Decimal("0"), f"excluded: {why}", "-", "case evidence"

    if block.get("claimed") is False:
        return Decimal("0"), "not claimed", "-", "case evidence"
    if block.get("claimed") is not True:
        return unresolved("not established whether a claim is being made")
    if block.get("method") != "fixed_rate":
        return unresolved("only the fixed-rate method is calculated; refer other methods to the agent")
    if block.get("hours_basis") != "recorded_full_year":
        return unresolved("hours are not from a record of actual hours for the whole period claimed")
    if block.get("hours") is None or not block.get("hours_evidence"):
        return unresolved("hours, or their evidence reference, missing")
    if not block.get("running_cost_evidence"):
        return unresolved("no evidence reference for the running costs")
    if block.get("reimbursed") is not False:
        return unresolved("employer reimbursement present or not ruled out")
    if block.get("agent_approved") is not True:
        return unresolved("not agent-approved")
    if not rule:
        return unresolved(f"the rates file has no working-from-home rate for {year}")
    src = check_source(rule, "working from home")
    rate = D(rule.get("rate_per_hour"), "working-from-home rate")
    hours = D(block["hours"], "working-from-home hours")
    if rate <= 0 or not 0 < hours <= 24 * days_in_income_year(year):
        raise ParamError("Working-from-home rate or hours are not possible for the year")
    amount = rnd(hours * rate, rule.get("result_rounding"), "working-from-home deduction")
    return amount, f"{hours} hours x {rate} ({block['hours_evidence']})", rule["result_rounding"], src["url"]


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
        if "employment" in c:
            if "gross_salary_wages" in c or "payg_withheld" in c:
                raise ParamError("Use either the employment block or gross_salary_wages/payg_withheld, not both")
            totals, formula = employment(c["employment"] or {}, blockers)
            check_reportable_totals(c.get("medicare") or {}, totals)
            gross, payg = totals["gross"], totals["payg_withheld"]
        else:
            gross, payg = D(c.get("gross_salary_wages"), "gross_salary_wages"), D(c.get("payg_withheld"), "payg_withheld")
            formula = "From final income statement"
        lines.append(("Gross taxable salary/wages", formula, gross, "as stated", "case evidence"))

        # 1a. Bank interest (client's share, before any TFN tax withheld)
        interest, tfn_credit, formula, method, src_i = bank_interest(c.get("interest"), p, blockers)
        lines.append(("Gross bank interest", formula, interest, method, src_i))

        # 1b. Dividends (client's share). Franking credits are income here and a credit at the end.
        div, formulas, method, src_d = dividend_income(c.get("dividends"), p.get("dividends"), blockers)
        if formulas is None:
            lines.append(("Dividends", "no dividends supplied", Decimal("0"), method, src_d))
        else:
            for key, label in (("unfranked", "Unfranked dividends"), ("franked", "Franked dividends"),
                               ("franking_credit", "Franking credits (added to income)")):
                lines.append((label, formulas[key], div[key], method, src_d))
        income = gross + interest + div["unfranked"] + div["franked"] + div["franking_credit"]

        # 2. Deductions (agent-approved only)
        deds = c.get("approved_deductions", [])
        if deds is None:
            raise ParamError("approved_deductions is missing: use [] only if the agent confirmed none")
        total_ded = Decimal("0")
        home = c.get("working_from_home")
        fixed_rate = home is not None and home.get("claimed") is True and home.get("method") == "fixed_rate"
        for d in deds:
            if d.get("agent_approved") is not True:
                blockers.append(f"Deduction not agent-approved, excluded: {d.get('description')}")
                continue
            if fixed_rate and d.get("covered_by_fixed_rate") is not False:
                why = "already covered by" if d.get("covered_by_fixed_rate") else "not checked for overlap with"
                blockers.append(f"Deduction {why} the working-from-home fixed rate, excluded: {d.get('description')}")
                continue
            if not d.get("evidence"):
                blockers.append(f"Deduction lacks an evidence reference: {d.get('description')}")
            total_ded += D(d.get("amount"), f"deduction {d.get('description')}")
        lines.append(("Less: approved deductions", f"Sum of {len(deds)} item(s), approved only", total_ded, "none", "agent approval + evidence refs"))
        if home is not None:
            amount, formula, method, src_h = home_work(home, p.get("working_from_home"), p["income_year"], blockers)
            lines.append(("Less: working-from-home deduction", formula, amount, method, src_h))
            total_ded += amount
        if total_ded > income:
            blockers.append("Deductions exceed income: refer to the agent (loss/special rules outside v1)")

        # 3. Taxable income
        tir = p["taxable_income_rounding"]
        src_ti = check_source(tir, "taxable income rounding")
        ti = rnd(income - total_ded, tir.get("method"), "taxable income")
        if ti < 0:
            ti = Decimal("0")
        lines.append(("Taxable income", "salary/wages + interest + dividends + franking credits - deductions", ti, tir["method"], src_ti["url"]))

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

        # 6. Medicare levy (single, with low-income shade-in, or a full-year exemption)
        if "mls_screen" in c:
            raise ParamError("mls_screen has been replaced by the 'medicare' block: see references/medicare.md")
        med = c.get("medicare") or {}
        exemption, why = levy_exemption(med)
        ml = p["medicare_levy"]
        src_m = check_source(ml, "Medicare levy")
        rate = D(ml.get("rate"), "Medicare rate")
        low = D(ml.get("low_income_threshold"), "Medicare low-income threshold")
        shade = D(ml.get("shade_in_rate"), "Medicare shade-in rate")
        if exemption == "full_year":
            levy, formula = Decimal("0"), f"nil: {why} ({med['exemption_evidence']})"
        elif ti <= low:
            levy, formula = Decimal("0"), f"TI <= {money(low)}: nil"
        else:
            full, shaded = ti * rate, (ti - low) * shade
            levy = min(full, shaded)
            formula = f"min({rate}x{money(ti)}, {shade}x({money(ti)}-{money(low)}))"
        if exemption == "unresolved":
            formula += "; before any exemption"
            blockers.append(f"Component unresolved: Medicare levy ({why})")
        levy = rnd(levy, ml.get("result_rounding"), "Medicare levy")
        lines.append(("Medicare levy", formula, levy, ml["result_rounding"], src_m["url"]))

        # 7a. Medicare levy surcharge (single, no dependants)
        sp = p.get("medicare_levy_surcharge")
        if not sp:
            raise ParamError("Rates file has no medicare_levy_surcharge block")
        src_s = check_source(sp, "Medicare levy surcharge")
        state, why, mls = surcharge(med, sp, exemption, ti, low, days_in_income_year(p["income_year"]))
        if state not in RESOLVED_STATES:
            blockers.append(f"Component unresolved: Medicare levy surcharge ({why})")
        lines.append(("Medicare levy surcharge", f"{state}: {why}", mls, sp.get("result_rounding") if mls is not None else "-", src_s["url"]))

        # 7b. Study and training loan repayment
        others = c.get("other_components") or {}
        old_style = [n for n in others if "study" in n.lower()]
        loan = None
        if "study_loan" in c or not old_style:
            if old_style:
                raise ParamError("Use the study_loan block, not other_components, for study loans")
            rule = p.get("study_loan_repayment")
            state, why, loan = study_loan(c.get("study_loan"), rule, med, ti, p["income_year"])
            if state not in RESOLVED_STATES:
                blockers.append(f"Component unresolved: study loan repayment ({why})")
            src = (rule or {}).get("source", {}).get("url") if state != "verified_not_applicable" or loan else None
            lines.append(("Study loan repayment", f"{state}: {why}", loan,
                          rule["result_rounding"] if loan is not None else "-", src or "case evidence"))
        elif any(others[n] == "calculated" for n in old_style):
            raise ParamError("A study loan marked 'calculated' has no amount: use the study_loan block")

        # 7c. Other components
        for name, state in others.items():
            if state not in RESOLVED_STATES:
                blockers.append(f"Component unresolved: {name} ({state})")
            lines.append((f"Other component: {name}", state, None, "-", "agent/evidence"))

    except (ParamError, KeyError) as e:
        print(f"STOPPED: {e}", file=sys.stderr)
        sys.exit(2)

    complete = not blockers
    tfn_credit += div["tfn_withheld"]
    franking = div["franking_credit"]
    credits = payg + tfn_credit + franking
    liability = net_tax + levy + (mls or Decimal("0")) + (loan or Decimal("0"))
    result = {
        "case_reference": c.get("case_reference"),
        "income_year": p["income_year"],
        "rates_basis": rates_label,
        "lines": [
            {"line": l[0], "formula": l[1], "result": None if l[2] is None else str(l[2]), "rounding": l[3], "source": l[4]}
            for l in lines
        ],
        "payg_withheld": str(payg),
        "tfn_withheld_credit": str(tfn_credit),
        "franking_credit": str(franking),
        "blockers": blockers,
        "total_estimated_liability": str(liability) if complete else None,
        "estimated_refund_or_payable": str(credits - liability) if complete else None,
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
    if complete:
        print(f"\nPAYG withheld: {money(payg)}")
        if tfn_credit:
            print(f"TFN tax withheld from interest and dividends (client's share): {money(tfn_credit)}")
        if franking:
            print(f"Franking credits (refundable; also included in income): {money(franking)}")
        diff = credits - liability
        label = "Estimated refund" if diff >= 0 else "Estimated amount payable"
        print(f"Total estimated liability: {money(liability)}")
        print(f"{label}: {money(abs(diff))}")
        print("\n_Estimate before any unverified ATO account adjustments or debt offsets; not a promise of payment._")
    else:
        # No subtotal and no withholding here: side by side they read as a refund.
        print("\n**Final refund/payable withheld. The lines above are interim and incomplete.**")
        print("Tax withheld is left out on purpose. Don't show it beside interim tax.\n\nBlockers:")
        for b in blockers:
            print(f"- {b}")


if __name__ == "__main__":
    main()
