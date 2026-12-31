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
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "au-individual-tax-return-prep"
SCRIPT = SKILL / "scripts" / "calc_ledger.py"
FIXTURE_RATES = SKILL / "evals" / "in-scope-single-job-2024-25" / "files" / "practice-rates" / "2024-25.json"
FIXTURE_RATES_2026 = SKILL / "evals" / "interest-tfn-withheld-crosses-surcharge" / "files" / "practice-rates" / "2025-26.json"
DRAFT_RATES = [SKILL / "practice-rates" / f"{year}.json" for year in ("2024-25", "2025-26")]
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
        "interest": {"all_accounts_confirmed": True, "accounts": []},
        "dividends": {"all_holdings_confirmed": True, "dividends": []},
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
    def test_shipped_draft_rates_files_are_refused(self):
        for path in DRAFT_RATES:
            with self.subTest(path=path.name):
                self.stopped(path, base_case(), "not signed off")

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



def account(**facts):
    return {"description": "Saver", "evidence": "05/statement.md", "joint": False,
            "gross_interest": "1000.00", "tfn_withheld": "0.00", **facts}


class TestBankInterest(LedgerTestCase):
    """2025-26 fictional fixture. Expected figures are worked by hand."""

    def interest(self, *accounts, gross="60000", confirmed=True, payg="0.00", rates=None):
        case = simple_case(gross, payg=payg, income_year="2025-26",
                           interest={"all_accounts_confirmed": confirmed, "accounts": list(accounts)})
        return self.ok(rates or json.loads(FIXTURE_RATES_2026.read_text()), case)

    def assert_excluded(self, data, text):
        self.assertEqual(self.line(data, "Gross bank interest"), "0")
        self.assertIsNone(data["estimated_refund_or_payable"])
        self.assertTrue(any(text in b for b in data["blockers"]), data["blockers"])

    def test_eval_case_with_tfn_tax_crosses_the_surcharge_threshold(self):
        data = self.interest(account(gross_interest="1312.45"), account(gross_interest="428.90", tfn_withheld="201.00"),
                             gross="99800", payg="22900.00")
        self.assertEqual(data["blockers"], [])
        self.assertEqual(self.line(data, "Gross bank interest"), "1741")
        self.assertEqual(self.line(data, "Taxable income"), "101541")
        self.assertEqual(self.line(data, "Income tax"), "21250.30")
        self.assertEqual(self.line(data, "Medicare levy surcharge"), "1015.41")
        self.assertEqual(data["total_estimated_liability"], "24296.53")
        self.assertEqual(data["tfn_withheld_credit"], "201.00")
        self.assertEqual(data["estimated_refund_or_payable"], "-1195.53")

    def test_cents_are_dropped_from_the_total_not_each_account(self):
        data = self.interest(account(gross_interest="10.60"), account(gross_interest="10.60"))
        self.assertEqual(self.line(data, "Gross bank interest"), "21")

    def test_joint_share_applies_to_interest_and_tax_withheld(self):
        data = self.interest(account(joint=True, client_share="0.25", share_agent_confirmed=True, tfn_withheld="470.00"))
        self.assertEqual(data["blockers"], [])
        self.assertEqual(self.line(data, "Gross bank interest"), "250")
        self.assertEqual(data["tfn_withheld_credit"], "117.50")

    def test_joint_share_must_be_given_and_confirmed(self):
        for facts in ({}, {"client_share": "0.5"}, {"share_agent_confirmed": True}):
            with self.subTest(facts=facts):
                self.assert_excluded(self.interest(account(joint=True, **facts)), "not confirmed by the agent")

    def test_unknown_account_facts_block(self):
        for key, text in (("joint", "whether the account is joint"), ("gross_interest", "not established"),
                          ("tfn_withheld", "not established"), ("evidence", "no evidence reference")):
            with self.subTest(key=key):
                self.assert_excluded(self.interest(account(**{key: None})), text)

    def test_prefill_difference_blocks_until_resolved(self):
        self.assert_excluded(self.interest(account(prefill_client_amount="1001.00")), "pre-fill shows 1,001.00")
        data = self.interest(account(prefill_client_amount="1001.00", prefill_difference_resolved=True))
        self.assertEqual(data["blockers"], [])

    def test_prefill_difference_under_a_dollar_is_accepted(self):
        self.assertEqual(self.interest(account(prefill_client_amount="1000.99"))["blockers"], [])

    def test_prefill_is_compared_with_the_clients_share(self):
        data = self.interest(account(joint=True, client_share="0.5", share_agent_confirmed=True, prefill_client_amount="500"))
        self.assertEqual(data["blockers"], [])

    def test_unconfirmed_account_list_blocks_but_keeps_known_interest(self):
        data = self.interest(account(), confirmed=None)
        self.assertEqual(self.line(data, "Gross bank interest"), "1000")
        self.assertIsNone(data["estimated_refund_or_payable"])

    def test_missing_interest_block_withholds_the_result(self):
        case = base_case()
        del case["interest"]
        data = self.ok(base_rates(), case)
        self.assertIsNone(data["estimated_refund_or_payable"])
        self.assertTrue(any("Bank interest" in b for b in data["blockers"]))

    def test_deductions_are_compared_with_total_income(self):
        case = simple_case("1000", income_year="2025-26", interest={"all_accounts_confirmed": True, "accounts": [account()]},
                           approved_deductions=[{"description": "x", "amount": "1500", "evidence": "x", "agent_approved": True}])
        data = self.ok(json.loads(FIXTURE_RATES_2026.read_text()), case)
        self.assertEqual(data["blockers"], [])
        self.assertEqual(self.line(data, "Taxable income"), "500")

    def test_bad_interest_inputs_are_refused(self):
        rates = json.loads(FIXTURE_RATES_2026.read_text())
        for facts in ({"gross_interest": "-1"}, {"tfn_withheld": "1000.01"}, {"client_share": "0.5"},
                      {"joint": True, "client_share": "50", "share_agent_confirmed": True}):
            with self.subTest(facts=facts):
                case = simple_case("60000", income_year="2025-26",
                                   interest={"all_accounts_confirmed": True, "accounts": [account(**facts)]})
                self.stopped(rates, case, "STOPPED")

    def test_rounding_rule_is_needed_only_when_there_is_interest(self):
        rates = json.loads(FIXTURE_RATES_2026.read_text())
        del rates["gross_interest_rounding"]
        self.assertEqual(self.interest(rates=rates)["blockers"], [])
        case = simple_case("60000", income_year="2025-26", interest={"all_accounts_confirmed": True, "accounts": [account()]})
        self.stopped(rates, case, "no gross_interest_rounding block")



def statement(payer="Employer A", **facts):
    return {"payer": payer, "evidence": "02/statement.md", "final": True, "special_payments": False,
            "gross": "40000.00", "payg_withheld": "5000.00",
            "reportable_fringe_benefits": "0.00", "reportable_super_contributions": "0.00", **facts}


class TestEmployment(LedgerTestCase):
    """More than one income statement. 2025-26 fictional fixture, figures worked by hand."""

    def case(self, *statements, confirmed=True, medicare=None):
        case = base_case(income_year="2025-26", approved_deductions=[], medicare={**MEDICARE, **(medicare or {})},
                         employment={"all_employers_confirmed": confirmed, "statements": list(statements)})
        del case["gross_salary_wages"], case["payg_withheld"]
        return case

    def run_case(self, *statements, **kw):
        return self.ok(json.loads(FIXTURE_RATES_2026.read_text()), self.case(*statements, **kw))

    def refuse(self, case, message):
        self.stopped(json.loads(FIXTURE_RATES_2026.read_text()), case, message)

    def assert_withheld(self, data, text, gross):
        self.assertEqual(Decimal(self.line(data, "Gross taxable salary/wages")), Decimal(gross))
        self.assertIsNone(data["estimated_refund_or_payable"])
        self.assertTrue(any(text in b for b in data["blockers"]), data["blockers"])

    def test_eval_case_super_from_both_jobs_triggers_the_surcharge(self):
        data = self.run_case(
            statement("Harbourview", gross="62000", payg_withheld="10640", reportable_super_contributions="4000"),
            statement("Bluegum", gross="35000", payg_withheld="2730", reportable_super_contributions="2500"),
            medicare={"reportable_super_contributions": "6500"})
        self.assertEqual(data["blockers"], [])
        self.assertEqual(self.line(data, "Taxable income"), "97000")
        self.assertEqual(self.line(data, "Income tax"), "19888.00")
        self.assertEqual(self.line(data, "Medicare levy surcharge"), "970.00")
        self.assertEqual(Decimal(data["payg_withheld"]), Decimal("13370"))
        self.assertEqual(Decimal(data["estimated_refund_or_payable"]), Decimal("-9428"))

    def test_one_statement_matches_the_single_job_fields(self):
        single = self.ok(json.loads(FIXTURE_RATES_2026.read_text()),
                         simple_case("40000.00", payg="5000.00", income_year="2025-26"))
        data = self.run_case(statement())
        self.assertEqual(data["estimated_refund_or_payable"], single["estimated_refund_or_payable"])

    def test_threshold_applies_once_to_combined_income(self):
        # 16% x (36,000 - 18,200), not nil on two jobs of 18,000.
        data = self.run_case(statement("A", gross="18000", payg_withheld="0"), statement("B", gross="18000", payg_withheld="0"))
        self.assertEqual(self.line(data, "Income tax"), "2848.00")

    def test_two_statements_from_one_payer_are_both_left_out(self):
        data = self.run_case(statement("Kookaburra", gross="31500"), statement("Banksia Pty Ltd", gross="18400"),
                             statement(" banksia  PTY ltd", gross="29900"))
        self.assert_withheld(data, "more than one statement from this payer", "31500")

    def test_same_payer_counts_when_confirmed_separate(self):
        data = self.run_case(statement("B", same_payer_separate=True), statement("B", same_payer_separate=True))
        self.assertEqual(data["blockers"], [])
        self.assertEqual(self.line(data, "Taxable income"), "80000")

    def test_same_payer_confirmed_on_one_statement_only_still_blocks(self):
        data = self.run_case(statement("B", same_payer_separate=True), statement("B"))
        self.assert_withheld(data, "more than one statement", "40000")

    def test_unconfirmed_employer_list_blocks(self):
        for value in (None, False):
            with self.subTest(value=value):
                self.assert_withheld(self.run_case(statement(), confirmed=value), "every employer", "40000")

    def test_unusable_statement_is_left_out_and_named(self):
        for facts, text in (({"final": None}, "not confirmed as final"), ({"special_payments": True}, "special payments"),
                            ({"special_payments": None}, "special payments"), ({"evidence": ""}, "no evidence"),
                            ({"gross": None}, "gross not established"), ({"payg_withheld": None}, "payg_withheld not established"),
                            ({"reportable_super_contributions": None}, "reportable_super_contributions not established")):
            with self.subTest(facts=facts):
                data = self.run_case(statement("A"), statement("B", **facts))
                self.assert_withheld(data, f"excluded, B: ", "40000")
                self.assertTrue(any(text in b for b in data["blockers"]), data["blockers"])

    def test_reportable_total_below_the_statements_is_refused(self):
        self.refuse(self.case(statement(reportable_super_contributions="4000"), statement("B", reportable_super_contributions="2500"),
                              medicare={"reportable_super_contributions": "4000"}), "less than the income statements show")

    def test_unknown_reportable_total_still_blocks(self):
        data = self.run_case(statement(), medicare={"reportable_super_contributions": None})
        self.assert_withheld(data, "income for surcharge purposes", "40000")

    def test_both_input_styles_together_are_refused(self):
        self.refuse({**self.case(statement()), "gross_salary_wages": "40000"}, "not both")

    def test_empty_statement_list_is_refused(self):
        self.refuse(self.case(), "at least one income statement")

    def test_missing_payer_is_refused(self):
        self.refuse(self.case(statement("")), "needs a payer")

    def test_impossible_amounts_are_refused(self):
        self.refuse(self.case(statement(gross="-1")), "cannot be negative")
        self.refuse(self.case(statement(payg_withheld="40000.01")), "more than gross")



def whole_income_rule():
    """Fictional rates shaped like the years when one rate applied to the whole income."""
    return {"tiers": [{"from": "54435", "over": "0", "base": "0", "rate": "0.01"},
                      {"from": "62851", "over": "0", "base": "0", "rate": "0.02"}],
            "income_rounding": "floor_dollar", "result_rounding": "half_up_cent",
            "source": {"title": "Test", "url": "https://www.ato.gov.au/test", "section": "2024-25", "accessed": "2026-12-24"}}


def marginal_rule():
    """Fictional rates shaped like 2025-26: only the excess is charged, except in the top tier."""
    return {**whole_income_rule(),
            "tiers": [{"from": "67001", "over": "67000", "base": "0", "rate": "0.15"},
                      {"from": "125001", "over": "125000", "base": "8700", "rate": "0.17"},
                      {"from": "179286", "over": "0", "base": "0", "rate": "0.10"}]}


class TestStudyLoan(LedgerTestCase):
    LOAN = {"has_loan": True, "balance": "50000", "evidence": "04/loan.md", "other_repayment_income_confirmed_none": True}

    def rates(self, rule):
        return {**base_rates(), "study_loan_repayment": rule}

    def case(self, gross, payg="0", medicare=None, **facts):
        case = simple_case(gross, payg, medicare={**MEDICARE, "days_without_hospital_cover": 0, **(medicare or {})},
                           study_loan={**self.LOAN, **facts})
        del case["other_components"]["study_training_loan_repayment"]
        return case

    def repayment(self, gross, rule=None, **kw):
        return self.line(self.ok(self.rates(rule or marginal_rule()), self.case(gross, **kw)), "Study loan repayment")

    def assert_withheld(self, data, text):
        self.assertIsNone(data["estimated_refund_or_payable"])
        self.assertTrue(any(text in b for b in data["blockers"]), data["blockers"])

    def test_marginal_year_charges_only_the_excess(self):
        self.assertEqual(self.repayment("90000"), "3450.00")

    def test_whole_income_year_charges_everything(self):
        self.assertEqual(self.repayment("62851", whole_income_rule()), "1257.02")

    def test_tier_boundaries(self):
        for gross, expected in (("67000.99", None), ("67001", "0.15"), ("125000", "8700.00"),
                                ("125001", "8700.17"), ("179285", "17928.45"), ("179286", "17928.60")):
            with self.subTest(gross=gross):
                self.assertEqual(self.repayment(gross), expected)

    def test_reportable_amounts_count_towards_repayment_income(self):
        self.assertEqual(self.repayment("60000", medicare={"reportable_super_contributions": "9000", "reportable_fringe_benefits": "1000"}), "450.00")

    def test_repayment_is_added_to_the_liability(self):
        without = self.ok(self.rates(marginal_rule()), self.case("90000", "25000", has_loan=False))
        data = self.ok(self.rates(marginal_rule()), self.case("90000", "25000"))
        self.assertEqual(data["blockers"], [])
        self.assertEqual(Decimal(without["estimated_refund_or_payable"]) - Decimal(data["estimated_refund_or_payable"]), Decimal("3450"))

    def test_no_loan_needs_no_rule(self):
        data = self.ok(base_rates(), self.case("90000", has_loan=False))
        self.assertEqual(data["blockers"], [])

    def test_unsettled_facts_withhold_the_result(self):
        for facts, text in (({"has_loan": None}, "loan not established"), ({"balance": None}, "balance not established"),
                            ({"evidence": ""}, "no evidence"), ({"balance": "3449.99"}, "less than the calculated"),
                            ({"other_repayment_income_confirmed_none": None}, "repayment income not established"),
                            ({"medicare": {"spouse_or_dependants": True}}, "low family income"),
                            ({"medicare": {"reportable_super_contributions": None}}, "repayment income not established")):
            with self.subTest(facts=facts):
                self.assert_withheld(self.ok(self.rates(marginal_rule()), self.case("90000", **facts)), text)

    def test_balance_equal_to_the_repayment_is_enough(self):
        self.assertEqual(self.repayment("90000", balance="3450.00"), "3450.00")

    def test_unknown_loan_does_not_matter_below_the_threshold(self):
        self.assertEqual(self.ok(self.rates(marginal_rule()), self.case("60000", has_loan=None))["blockers"], [])

    def test_missing_rule_for_the_year_withholds_the_result(self):
        self.assert_withheld(self.ok(base_rates(), self.case("90000")), "no study loan rule for 2024-25")

    def test_missing_block_is_not_no_loan(self):
        case = self.case("90000")
        del case["study_loan"]
        self.assert_withheld(self.ok(self.rates(marginal_rule()), case), "facts not supplied")

    def test_old_style_marker(self):
        case = simple_case("90000")
        case["other_components"]["study_training_loan_repayment"] = "calculated"
        self.stopped(base_rates(), case, "has no amount")
        case["study_loan"] = self.LOAN
        self.stopped(base_rates(), case, "not other_components")

    def test_unusable_rules_are_refused(self):
        backwards = {**marginal_rule(), "tiers": marginal_rule()["tiers"][::-1]}
        self.stopped(self.rates(backwards), self.case("90000"), "ascending order")
        above_start = {**marginal_rule(), "tiers": [{"from": "67001", "over": "68000", "base": "0", "rate": "0.15"}]}
        self.stopped(self.rates(above_start), self.case("90000"), "not usable")
        no_rounding = {**marginal_rule(), "income_rounding": None}
        self.stopped(self.rates(no_rounding), self.case("90000"), "rounding method")

    def test_draft_rates_have_usable_tiers(self):
        for path, gross, expected in ((DRAFT_RATES[0], "72000", "2160.00"), (DRAFT_RATES[1], "72000", "750.00")):
            with self.subTest(path=path.name):
                draft = json.loads(path.read_text())["study_loan_repayment"]
                draft["source"]["accessed"] = "2026-12-24"
                self.assertEqual(self.repayment(gross, draft), expected)

    def test_withheld_markdown_shows_no_subtotal_or_withholding(self):
        with tempfile.TemporaryDirectory() as tmp:
            rates, case = Path(tmp) / "r.json", Path(tmp) / "c.json"
            rates.write_text(json.dumps(self.rates(marginal_rule())))
            case.write_text(json.dumps(self.case("90000", "21987.65", has_loan=None)))
            out = subprocess.run([sys.executable, str(SCRIPT), "--params", str(rates), "--case", str(case)],
                                 capture_output=True, text=True, check=True).stdout
        self.assertIn("withheld", out)
        self.assertNotIn("21,987.65", out)
        self.assertNotIn("Subtotal", out)



class TestWorkingFromHome(LedgerTestCase):
    CLAIM = {"claimed": True, "method": "fixed_rate", "hours": "912.50", "hours_basis": "recorded_full_year",
             "hours_evidence": "03/hours_log.md", "running_cost_evidence": "03/bills.md",
             "reimbursed": False, "agent_approved": True}
    RULE = {"rate_per_hour": "0.70", "result_rounding": "half_up_cent",
            "source": {"title": "Test", "url": "https://www.ato.gov.au/test", "section": "2024-25", "accessed": "2026-12-24"}}
    LINE = "Less: working-from-home deduction"

    def run_claim(self, items=(), rule=RULE, **facts):
        rates = {**base_rates(), "working_from_home": rule}
        return self.ok(rates, simple_case("80000", approved_deductions=list(items), working_from_home={**self.CLAIM, **facts}))

    def item(self, **extra):
        return {"description": "Office chair", "amount": "200.00", "evidence": "03/r.md", "agent_approved": True, **extra}

    def assert_excluded(self, data, text):
        self.assertIsNone(data["estimated_refund_or_payable"])
        self.assertTrue(any(text in b for b in data["blockers"]), data["blockers"])

    def test_recorded_hours_reduce_taxable_income(self):
        data = self.run_claim()
        self.assertEqual(data["blockers"], [])
        self.assertEqual(self.line(data, self.LINE), "638.75")
        self.assertEqual(Decimal(self.line(data, "Taxable income")), 79361)

    def test_claim_is_rounded_to_the_cent(self):
        self.assertEqual(self.line(self.run_claim(hours="10.25"), self.LINE), "7.18")

    def test_unsettled_claims_are_excluded_and_withhold_the_result(self):
        for facts, text in (({"hours_basis": "estimate"}, "record of actual hours"), ({"hours_basis": None}, "record of actual hours"),
                            ({"claimed": None}, "not established"), ({"method": "actual_cost"}, "fixed-rate method"),
                            ({"hours": None}, "missing"), ({"hours_evidence": ""}, "missing"),
                            ({"running_cost_evidence": None}, "running costs"), ({"reimbursed": True}, "reimbursement"),
                            ({"reimbursed": None}, "reimbursement"), ({"agent_approved": None}, "not agent-approved"),
                            ({"rule": None}, "no working-from-home rate for 2024-25")):
            with self.subTest(facts=facts):
                data = self.run_claim(**facts)
                self.assert_excluded(data, text)
                self.assertEqual(Decimal(self.line(data, "Taxable income")), 80000)

    def test_dropped_claim_does_not_block(self):
        data = self.run_claim(claimed=False, hours_basis="estimate")
        self.assertEqual(data["blockers"], [])
        self.assertEqual(Decimal(self.line(data, self.LINE)), 0)

    def test_separate_item_outside_the_rate_is_added(self):
        data = self.run_claim([self.item(covered_by_fixed_rate=False)])
        self.assertEqual(data["blockers"], [])
        self.assertEqual(Decimal(self.line(data, "Taxable income")), 79161)

    def test_overlapping_or_unchecked_items_are_excluded(self):
        for extra, text in (({"covered_by_fixed_rate": True}, "already covered"), ({}, "not checked for overlap")):
            with self.subTest(extra=extra):
                data = self.run_claim([self.item(**extra)])
                self.assert_excluded(data, text)
                self.assertEqual(Decimal(self.line(data, "Taxable income")), 79361)

    def test_items_need_no_overlap_check_without_a_claim(self):
        self.assertEqual(self.run_claim([self.item()], claimed=False)["blockers"], [])

    def test_impossible_hours_or_rate_are_refused(self):
        for hours, rate in (("8761", "0.70"), ("0", "0.70"), ("-5", "0.70"), ("10", "0")):
            with self.subTest(hours=hours, rate=rate):
                rates = {**base_rates(), "working_from_home": {**self.RULE, "rate_per_hour": rate}}
                self.stopped(rates, simple_case("80000", working_from_home={**self.CLAIM, "hours": hours}), "not possible")

    def test_draft_rates_have_a_usable_rule(self):
        for path in DRAFT_RATES:
            with self.subTest(path=path.name):
                rule = json.loads(path.read_text())["working_from_home"]
                rule["source"]["accessed"] = "2026-12-24"
                self.assertEqual(self.line(self.run_claim(rule=rule), self.LINE), "638.75")


def dividend(**facts):
    return {"description": "Company A", "evidence": "06/a.md", "australian_company": True, "paid_in_year": True, "joint": False,
            "unfranked": "0.00", "franked": "700.00", "franking_credit": "300.00", "tfn_withheld": "0.00", **facts}


class TestDividends(LedgerTestCase):
    """Rules block is fictional. Expected figures are worked by hand."""

    @staticmethod
    def rates():
        rates = json.loads(FIXTURE_RATES_2026.read_text())
        rates["dividends"] = {"label_rounding": "floor_dollar", "company_tax_rate": "0.30", "small_shareholder_limit": "5000",
                              "source": {"title": "t", "url": "https://www.ato.gov.au/x", "section": "s", "accessed": "2026-12-24"}}
        return rates

    def case(self, *items, gross="68000", payg="13000.00", confirmed=True, **block):
        return simple_case(gross, payg=payg, income_year="2025-26",
                           dividends={"all_holdings_confirmed": confirmed, "dividends": list(items), **block})

    def assert_excluded(self, data, text):
        self.assertEqual(self.line(data, "Taxable income"), "68000")
        self.assertIsNone(data["estimated_refund_or_payable"])
        self.assertTrue(any(text in b for b in data["blockers"]), data["blockers"])

    def test_franking_credit_is_income_and_a_credit(self):
        data = self.ok(self.rates(), self.case(
            dividend(franked="1400.00", franking_credit="600.00"),
            dividend(unfranked="250.00", tfn_withheld="117.50")))
        self.assertEqual(data["blockers"], [])
        # 68,000 + 250 + 2,100 + 900
        self.assertEqual(self.line(data, "Taxable income"), "71250")
        # 12,163.00 tax + 1,425.00 levy
        self.assertEqual(data["total_estimated_liability"], "13588.00")
        self.assertEqual(data["franking_credit"], "900")
        self.assertEqual(data["tfn_withheld_credit"], "117.50")
        self.assertEqual(data["estimated_refund_or_payable"], "429.50")

    def test_excess_franking_credits_are_refunded(self):
        data = self.ok(self.rates(), self.case(dividend(), gross="10000", payg="0.00"))
        self.assertEqual(data["total_estimated_liability"], "0.00")
        self.assertEqual(data["estimated_refund_or_payable"], "300.00")

    def test_franking_credit_counts_towards_the_surcharge_threshold(self):
        # 100,200 + 700 is under 101,000; the 300 credit takes it over.
        data = self.ok(self.rates(), self.case(dividend(), gross="100200"))
        self.assertEqual(self.line(data, "Medicare levy surcharge"), "1012.00")

    def test_joint_share_applies_to_every_amount(self):
        data = self.ok(self.rates(), self.case(dividend(
            joint=True, client_share="0.25", share_agent_confirmed=True, unfranked="400.00", tfn_withheld="188.00")))
        self.assertEqual(self.line(data, "Taxable income"), "68350")
        self.assertEqual((data["franking_credit"], data["tfn_withheld_credit"]), ("75", "47.00"))

    def test_missing_facts_exclude_the_dividend_and_block(self):
        for facts, text in (({"franking_credit": None}, "franking_credit not established"), ({"evidence": None}, "no evidence"),
                            ({"paid_in_year": None}, "payment date"), ({"australian_company": None}, "Australian company"),
                            ({"joint": None}, "whether the shareholding is joint"), ({"joint": True, "client_share": "0.5"}, "not confirmed by the agent")):
            with self.subTest(facts=facts):
                self.assert_excluded(self.ok(self.rates(), self.case(dividend(**facts))), text)

    def test_impossible_franking_credit_is_excluded(self):
        self.assert_excluded(self.ok(self.rates(), self.case(dividend(franking_credit="300.02"))), "more than the franked amount allows")

    def test_prefill_difference_blocks_until_resolved(self):
        self.assert_excluded(self.ok(self.rates(), self.case(dividend(prefill_client_total="1001.00"))), "pre-fill shows 1,001.00")
        for facts in ({"prefill_client_total": "1000.99"}, {"prefill_client_total": "1001", "prefill_difference_resolved": True}):
            self.assertEqual(self.ok(self.rates(), self.case(dividend(**facts)))["blockers"], [])

    def test_holding_rule_must_be_confirmed_at_the_limit(self):
        under = dividend(franked="11666.00", franking_credit="4999.00")
        at_limit = dividend(franked="11667.00", franking_credit="5000.00")
        self.assertEqual(self.ok(self.rates(), self.case(under))["blockers"], [])
        data = self.ok(self.rates(), self.case(at_limit))
        self.assertIsNone(data["estimated_refund_or_payable"])
        self.assertIn("holding period rule", data["blockers"][0])
        self.assertEqual(self.ok(self.rates(), self.case(at_limit, holding_rules_agent_confirmed=True))["blockers"], [])

    def test_missing_block_or_unconfirmed_list_withholds_the_result(self):
        case = self.case()
        del case["dividends"]
        for c in (case, self.case(dividend(), confirmed=None)):
            data = self.ok(self.rates(), c)
            self.assertIsNone(data["estimated_refund_or_payable"])
            self.assertTrue(any("every shareholding" in b for b in data["blockers"]))

    def test_bad_inputs_and_missing_rules_are_refused(self):
        for facts in ({"franked": "-1"}, {"tfn_withheld": "1.00"}, {"client_share": "0.5"}):
            with self.subTest(facts=facts):
                self.stopped(self.rates(), self.case(dividend(**facts)), "STOPPED")
        rates = self.rates()
        del rates["dividends"]
        self.stopped(rates, self.case(dividend()), "no dividends block")
        self.assertEqual(self.ok(rates, self.case())["blockers"], [])


if __name__ == "__main__":
    unittest.main()
