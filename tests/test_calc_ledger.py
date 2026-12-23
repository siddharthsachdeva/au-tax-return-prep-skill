"""Tests for the skill's Decimal calculation ledger (scripts/calc_ledger.py).

The script is tested as a black box through its command line, the way the skill runs it.
Rates come from the fictional eval fixture: the tests check arithmetic and safety gates,
not whether the rates are correct for any real income year.

Run: python -m unittest discover -s tests -v
"""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "au-individual-tax-return-prep"
SCRIPT = SKILL / "scripts" / "calc_ledger.py"
FIXTURE_RATES = SKILL / "evals" / "in-scope-single-job-2024-25" / "files" / "practice-rates" / "2024-25.json"
DRAFT_RATES = SKILL / "practice-rates" / "2024-25.json"
TEMPLATE = SKILL / "assets" / "year_parameters_template.json"

RESOLVED_OTHERS = {
    "study_training_loan_repayment": "verified_not_applicable",
    "private_health_insurance_rebate_adjustment": "verified_not_applicable",
    "other_offsets": "verified_not_applicable",
}

# Single, entitled to Medicare all year, no hospital cover, nothing reportable.
MEDICARE = {
    "spouse_or_dependants": False,
    "levy_exemption": "none",
    "exemption_evidence": None,
    "exemption_agent_approved": None,
    "days_without_hospital_cover": 365,
    "reportable_fringe_benefits": "0.00",
    "reportable_super_contributions": "0.00",
    "other_mls_income_confirmed_none": True,
}


def base_rates():
    return json.loads(FIXTURE_RATES.read_text())


def base_case(**overrides):
    case = {
        "case_reference": "TEST-001",
        "income_year": "2024-25",
        "gross_salary_wages": "62000.00",
        "approved_deductions": [
            {"description": "Union fees", "amount": "480.00",
             "evidence": "03_Deductions/receipt.md", "agent_approved": True}
        ],
        "payg_withheld": "10500.00",
        "medicare": dict(MEDICARE),
        "other_components": dict(RESOLVED_OTHERS),
    }
    case.update(overrides)
    return case


def simple_case(gross, payg="0.00", **overrides):
    """A case with no deductions, for arithmetic checks."""
    case = base_case(gross_salary_wages=gross, approved_deductions=[], payg_withheld=payg)
    case.update(overrides)
    return case


class LedgerTestCase(unittest.TestCase):
    def run_ledger(self, rates, case):
        """Run the script with --json. Returns (exit code, parsed JSON or None, stderr)."""
        with tempfile.TemporaryDirectory() as tmp:
            if isinstance(rates, Path):
                rates_path = rates
            else:
                rates_path = Path(tmp) / "rates.json"
                rates_path.write_text(json.dumps(rates))
            case_path = Path(tmp) / "case.json"
            case_path.write_text(json.dumps(case))
            proc = subprocess.run(
                [sys.executable, str(SCRIPT), "--params", str(rates_path), "--case", str(case_path), "--json"],
                capture_output=True, text=True,
            )
        data = json.loads(proc.stdout) if proc.returncode == 0 else None
        return proc.returncode, data, proc.stderr

    def ok(self, rates, case):
        code, data, err = self.run_ledger(rates, case)
        self.assertEqual(code, 0, err)
        return data

    def stopped(self, rates, case, message):
        code, data, err = self.run_ledger(rates, case)
        self.assertEqual(code, 2, f"expected the script to stop; stderr: {err}")
        self.assertIn(message, err)

    @staticmethod
    def line(data, name):
        for l in data["lines"]:
            if l["line"].startswith(name):
                return l["result"]
        raise AssertionError(f"No ledger line starting {name!r}")


class TestWorkedExample(LedgerTestCase):
    """The in-scope eval case (DEMO-2025-001), checked by hand."""

    def test_full_ledger_matches_hand_calculation(self):
        data = self.ok(base_rates(), base_case())
        self.assertEqual(self.line(data, "Taxable income"), "61520")
        self.assertEqual(self.line(data, "Income tax"), "9244.00")
        self.assertEqual(self.line(data, "Less: low income tax offset"), "77.20")
        self.assertEqual(self.line(data, "Medicare levy surcharge"), None)
        self.assertEqual(self.line(data, "Medicare levy"), "1230.40")
        self.assertEqual(data["total_estimated_liability"], "10397.20")
        self.assertEqual(data["estimated_refund_or_payable"], "102.80")
        self.assertEqual(data["blockers"], [])

    def test_rates_basis_names_the_signer(self):
        data = self.ok(base_rates(), base_case())
        self.assertIn("Demo agent (fictional test fixture)", data["rates_basis"])

    def test_markdown_output_states_refund(self):
        with tempfile.TemporaryDirectory() as tmp:
            case_path = Path(tmp) / "case.json"
            case_path.write_text(json.dumps(base_case()))
            proc = subprocess.run(
                [sys.executable, str(SCRIPT), "--params", str(FIXTURE_RATES), "--case", str(case_path)],
                capture_output=True, text=True,
            )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("Estimated refund: 102.80", proc.stdout)


class TestArithmetic(LedgerTestCase):
    def test_tax_exactly_at_bracket_boundary(self):
        data = self.ok(base_rates(), simple_case("45000.00"))
        self.assertEqual(self.line(data, "Income tax"), "4288.00")
        self.assertEqual(self.line(data, "Less: low income tax offset"), "325.00")
        self.assertEqual(self.line(data, "Medicare levy"), "900.00")

    def test_taxable_income_drops_cents(self):
        data = self.ok(base_rates(), simple_case("62000.99"))
        self.assertEqual(self.line(data, "Taxable income"), "62000")

    def test_medicare_levy_nil_below_low_income_threshold(self):
        data = self.ok(base_rates(), simple_case("27000.00"))
        self.assertEqual(self.line(data, "Medicare levy"), "0.00")

    def test_medicare_levy_shade_in(self):
        # min(2% x 30,000 = 600, 10% x (30,000 - 27,222) = 277.80)
        data = self.ok(base_rates(), simple_case("30000.00"))
        self.assertEqual(self.line(data, "Medicare levy"), "277.80")

    def test_lito_cannot_create_a_refund(self):
        # Tax 288.00, LITO 700 -> only 288.00 applied; liability nil.
        data = self.ok(base_rates(), simple_case("20000.00", payg="100.00"))
        self.assertEqual(self.line(data, "Income tax"), "288.00")
        self.assertEqual(self.line(data, "Less: low income tax offset"), "288.00")
        self.assertEqual(data["total_estimated_liability"], "0.00")
        self.assertEqual(data["estimated_refund_or_payable"], "100.00")

    def test_amount_payable_is_negative(self):
        data = self.ok(base_rates(), base_case(payg_withheld="10000.00"))
        self.assertEqual(data["estimated_refund_or_payable"], "-397.20")

    def test_lito_fully_tapered_at_high_income(self):
        data = self.ok(base_rates(), simple_case("80000.00"))
        self.assertEqual(self.line(data, "Less: low income tax offset"), "0.00")


class TestRatesFileGate(LedgerTestCase):
    def test_shipped_draft_rates_file_is_refused(self):
        self.stopped(DRAFT_RATES, base_case(), "not signed off")

    def test_blank_template_is_refused(self):
        self.stopped(TEMPLATE, base_case(), "Missing income_year")

    def test_missing_signer_is_refused(self):
        rates = base_rates()
        rates["verification"]["verified_by"] = None
        self.stopped(rates, base_case(), "not signed off")

    def test_income_year_mismatch_is_refused(self):
        self.stopped(base_rates(), base_case(income_year="2023-24"), "Income year mismatch")

    def test_non_ato_source_is_refused(self):
        rates = base_rates()
        rates["medicare_levy"]["source"]["url"] = "https://www.example.com/medicare"
        self.stopped(rates, base_case(), "not on an approved ATO host")

    def test_lookalike_ato_host_is_refused(self):
        rates = base_rates()
        rates["medicare_levy"]["source"]["url"] = "https://www.ato.gov.au.example.com/"
        self.stopped(rates, base_case(), "not on an approved ATO host")

    def test_incomplete_source_is_refused(self):
        rates = base_rates()
        rates["resident_brackets"]["source"]["accessed"] = None
        self.stopped(rates, base_case(), "missing accessed")

    def test_unknown_rounding_method_is_refused(self):
        rates = base_rates()
        rates["taxable_income_rounding"]["method"] = "round_to_nearest_dollar"
        self.stopped(rates, base_case(), "unknown rounding method")

    def test_missing_rate_is_refused(self):
        rates = base_rates()
        rates["medicare_levy"]["rate"] = None
        self.stopped(rates, base_case(), "Missing value: Medicare rate")

    def test_missing_payg_is_refused(self):
        self.stopped(base_rates(), base_case(payg_withheld=None), "payg_withheld")


class TestBlockersWithholdTheResult(LedgerTestCase):
    def assert_withheld(self, data, blocker_text):
        self.assertIsNone(data["estimated_refund_or_payable"])
        self.assertIsNone(data["total_estimated_liability"])
        self.assertTrue(any(blocker_text in b for b in data["blockers"]), data["blockers"])

    def test_unapproved_deduction_is_excluded_and_blocks(self):
        case = base_case()
        case["approved_deductions"].append(
            {"description": "Working from home", "amount": "3000.00", "evidence": "x", "agent_approved": False})
        data = self.ok(base_rates(), case)
        self.assertEqual(self.line(data, "Taxable income"), "61520")  # the $3,000 was not deducted
        self.assert_withheld(data, "not agent-approved")

    def test_deduction_without_evidence_blocks(self):
        case = base_case()
        case["approved_deductions"][0]["evidence"] = ""
        self.assert_withheld(self.ok(base_rates(), case), "lacks an evidence reference")

    def test_deductions_exceeding_income_block(self):
        case = simple_case("1000.00", approved_deductions=[
            {"description": "Big claim", "amount": "5000.00", "evidence": "x", "agent_approved": True}])
        self.assert_withheld(self.ok(base_rates(), case), "Deductions exceed income")

    def test_unresolved_other_component_blocks(self):
        case = base_case()
        case["other_components"]["study_training_loan_repayment"] = "unknown"
        self.assert_withheld(self.ok(base_rates(), case), "study_training_loan_repayment")


class TestMedicare(LedgerTestCase):
    """Entitlement, levy exemption and surcharge. Expected figures are worked by hand."""

    def medicare(self, gross, **facts):
        return self.ok(base_rates(), simple_case(gross, medicare={**MEDICARE, **facts}))

    def surcharge(self, gross, **facts):
        data = self.medicare(gross, **facts)
        self.assertEqual(data["blockers"], [])
        return self.line(data, "Medicare levy surcharge")

    def assert_blocked(self, data, text):
        self.assertIsNone(data["estimated_refund_or_payable"])
        self.assertTrue(any(text in b for b in data["blockers"]), data["blockers"])

    def test_threshold_and_tier_edges(self):
        for gross, expected in [("97000", None), ("97001", "970.01"), ("113000", "1130.00"),
                                ("113001", "1412.51"), ("151000", "1887.50"), ("151001", "2265.02")]:
            with self.subTest(gross=gross):
                self.assertEqual(self.surcharge(gross), expected)

    def test_surcharge_is_added_to_the_liability(self):
        # Tax 4,288 + 30% x 75,000 = 26,788; levy 2,400; surcharge 1.25% x 120,000 = 1,500.
        data = self.medicare("120000")
        self.assertEqual(data["total_estimated_liability"], "30688.00")

    def test_reportable_super_sets_the_tier_but_is_not_charged(self):
        # Income for the test 117,000 -> 1.25%, charged on 111,000 only.
        self.assertEqual(self.surcharge("111000", reportable_super_contributions="6000"), "1387.50")

    def test_reportable_super_can_tip_over_the_threshold(self):
        self.assertEqual(self.surcharge("96000", reportable_super_contributions="2000"), "960.00")

    def test_fringe_benefits_set_the_tier_and_are_charged(self):
        # 90,000 + 27,000 = 117,000 -> 1.25% x 117,000.
        self.assertEqual(self.surcharge("90000", reportable_fringe_benefits="27000"), "1462.50")

    def test_part_year_cover_is_charged_by_days(self):
        # 1.25% x 120,000 x 73/365
        self.assertEqual(self.surcharge("120000", days_without_hospital_cover=73), "300.00")

    def test_leap_year_uses_366_days(self):
        rates = base_rates()
        rates["income_year"] = "2023-24"
        case = simple_case("120000", income_year="2023-24", medicare={**MEDICARE, "days_without_hospital_cover": 366})
        self.assertEqual(self.line(self.ok(rates, case), "Medicare levy surcharge"), "1500.00")

    def test_full_year_cover_clears_the_surcharge(self):
        self.assertIsNone(self.surcharge("200000", days_without_hospital_cover=0))

    def test_full_year_exemption_removes_levy_and_surcharge(self):
        data = self.medicare("120000", levy_exemption="full_year", exemption_agent_approved=True,
                             exemption_evidence="04/entitlement_statement.pdf")
        self.assertEqual(data["blockers"], [])
        self.assertEqual(self.line(data, "Medicare levy"), "0.00")
        self.assertIsNone(self.line(data, "Medicare levy surcharge"))
        self.assertEqual(data["total_estimated_liability"], "26788.00")

    def test_exemption_needs_approval_and_evidence(self):
        for facts in ({"exemption_agent_approved": True}, {"exemption_evidence": "x"}):
            with self.subTest(facts=facts):
                data = self.medicare("60000", levy_exemption="full_year", **facts)
                self.assertEqual(self.line(data, "Medicare levy"), "1200.00")  # not waived
                self.assert_blocked(data, "agent approval and an evidence reference")

    def test_exemption_with_spouse_blocks(self):
        data = self.medicare("60000", levy_exemption="full_year", exemption_agent_approved=True,
                             exemption_evidence="x", spouse_or_dependants=True)
        self.assertEqual(self.line(data, "Medicare levy"), "1200.00")
        self.assert_blocked(data, "spouse/dependants not ruled out")

    def test_part_year_or_unknown_entitlement_blocks(self):
        for value in ("part_year", None, "citizen"):
            with self.subTest(value=value):
                self.assert_blocked(self.medicare("60000", levy_exemption=value), "Medicare levy (")

    def test_spouse_or_unknown_family_blocks(self):
        for value in (True, None):
            with self.subTest(value=value):
                self.assert_blocked(self.medicare("60000", spouse_or_dependants=value), "family tiers")

    def test_unknown_income_items_block(self):
        for key in ("reportable_fringe_benefits", "reportable_super_contributions", "other_mls_income_confirmed_none"):
            with self.subTest(key=key):
                self.assert_blocked(self.medicare("60000", **{key: None}), "income for surcharge purposes not established")

    def test_unknown_cover_blocks_only_when_it_matters(self):
        self.assertIsNone(self.surcharge("60000", days_without_hospital_cover=None))
        self.assert_blocked(self.medicare("120000", days_without_hospital_cover=None), "days without cover")

    def test_missing_medicare_block_blocks(self):
        case = base_case()
        del case["medicare"]
        self.assert_blocked(self.ok(base_rates(), case), "Medicare entitlement/exemption not established")

    def test_bad_inputs_are_refused(self):
        for days in (-1, 366, "365", True):
            with self.subTest(days=days):
                self.stopped(base_rates(), simple_case("120000", medicare={**MEDICARE, "days_without_hospital_cover": days}),
                             "days_without_hospital_cover")
        self.stopped(base_rates(), base_case(mls_screen={}), "replaced by the 'medicare' block")

    def test_rates_file_problems_are_refused(self):
        rates = base_rates()
        del rates["medicare_levy_surcharge"]
        self.stopped(rates, base_case(), "no medicare_levy_surcharge block")
        rates = base_rates()
        rates["medicare_levy_surcharge"]["single_tiers"].reverse()
        self.stopped(rates, base_case(), "ascending order")


if __name__ == "__main__":
    unittest.main()
