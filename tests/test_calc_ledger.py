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
    "medicare_levy_exemption": "verified_not_applicable",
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
        "mls_screen": {"hospital_cover_full_year": False, "spouse_or_dependants": False,
                       "income_for_mls_purposes": "61520.00"},
        "other_components": dict(RESOLVED_OTHERS),
    }
    case.update(overrides)
    return case


def simple_case(gross, payg="0.00", **overrides):
    """A case with no deductions and no surcharge screen, for arithmetic checks."""
    case = base_case(gross_salary_wages=gross, approved_deductions=[], payg_withheld=payg)
    case.pop("mls_screen")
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

    def test_surcharge_screen_above_threshold_without_cover_blocks(self):
        case = base_case(mls_screen={"hospital_cover_full_year": False, "spouse_or_dependants": False,
                                     "income_for_mls_purposes": "120000.00"})
        self.assert_withheld(self.ok(base_rates(), case), "Medicare levy surcharge")

    def test_surcharge_screen_unknown_family_status_blocks(self):
        case = base_case(mls_screen={"hospital_cover_full_year": False, "spouse_or_dependants": None,
                                     "income_for_mls_purposes": "61520.00"})
        self.assert_withheld(self.ok(base_rates(), case), "Medicare levy surcharge")

    def test_surcharge_screen_cleared_by_full_year_cover(self):
        case = base_case(mls_screen={"hospital_cover_full_year": True, "spouse_or_dependants": False,
                                     "income_for_mls_purposes": "120000.00"})
        data = self.ok(base_rates(), case)
        self.assertEqual(data["blockers"], [])

    def test_surcharge_screen_without_rates_block_blocks(self):
        rates = base_rates()
        del rates["medicare_levy_surcharge_screen"]
        self.assert_withheld(self.ok(rates, base_case()), "no medicare_levy_surcharge_screen block")


if __name__ == "__main__":
    unittest.main()
