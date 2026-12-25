"""Run with: python -m unittest discover -s tests   (no third-party packages needed)."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from ccw import AgentTask, Case, Glossary, Methodology, Readiness, assess, evaluate_ai, evaluate_balance, load_profiles  # noqa: E402
from ccw.importers import load_diplomatic  # noqa: E402
from ccw.aiaudit import AIAudit  # noqa: E402

WINDOW4_TERMS = ["Learning Webs", "Vernacular Domain", "Shadow Work", "Disabling Professions",
                 "Manipulative vs. Convivial Institutions", "Pre-Stack Readiness", "Crisis-Window Capture",
                 "Shock-Doctrine Symmetry", "Consent Fatigue / Participatory Burnout", "Shadow-Profile Leakage",
                 "Cryptographic Separation of Powers", "Offline Resilience Parity", "Watershed Rent",
                 "Diagnostic Attack Surface", "Maintenance Commons", "Digital Serf-Exit Protocol"]


class TestDataIntegrity(unittest.TestCase):
    def test_window4_terms_present(self):
        g = Glossary.load()
        for name in WINDOW4_TERMS:
            self.assertIsNotNone(g.find(name), name)

    def test_suite_glossary_is_in_sdk(self):
        import re
        path = os.path.join(ROOT, "suite", "whiteboard-suite.html")
        block = open(path, encoding="utf-8").read().split("const glossaryData = [", 1)[1].split("];", 1)[0]
        g = Glossary.load()
        for term in re.findall(r'term: "(.*?)"', block):
            self.assertIsNotNone(g.find(term), f"site term missing from ccw/data/glossary.json: {term}")

    def test_methodology_references_resolve(self):
        self.assertEqual(Methodology.load().validate(Glossary.load()), [])

    def test_every_window4_term_used_by_a_stage(self):
        m, g = Methodology.load(), Glossary.load()
        used = {t for s in m.stages for t in s.glossary}
        for name in WINDOW4_TERMS:
            self.assertIn(g.get(name).id, used, name)

    def test_readiness_glossary_links_resolve(self):
        g = Glossary.load()
        for ind in Readiness.load().indicators:
            for t in ind.glossary:
                self.assertIn(t, g, f"{ind.id} -> {t}")

    def test_profiles_adapt_cleanly(self):
        m = Methodology.load()
        for pid in load_profiles():
            plan = m.adapt(pid)
            self.assertTrue(plan.stages)
            self.assertIn("S3", [s.id for s in plan.stages])
            self.assertIn("# Plan:", plan.to_markdown(Glossary.load()))


class TestAgenticPolicy(unittest.TestCase):
    def ceiling(self, profile="domestic_national", **kw):
        kw.setdefault("stage", "S2")
        kw.setdefault("purpose", "test")
        return assess(AgentTask(**kw), profile=profile).max_tier

    def test_classified_is_never_agentic(self):
        self.assertEqual(self.ceiling(data_classification="classified", hosting="sovereign-cloud"), "A0")

    def test_no_new_tools_mid_crisis(self):
        self.assertEqual(self.ceiling(stage="S6", crisis_active=True), "A1")

    def test_drilled_tool_can_act_with_approval(self):
        self.assertEqual(self.ceiling(stage="S6", crisis_active=True, pre_approved_in_drill=True), "A3")

    def test_ministry_caps_window_activation(self):
        self.assertEqual(self.ceiling("foreign_ministry", stage="S6", crisis_active=True, pre_approved_in_drill=True), "A1")

    def test_sandbox_reaches_a4_only_with_public_or_synthetic_data(self):
        self.assertEqual(self.ceiling(stage="S4", sandbox=True, data_classification="synthetic"), "A4")
        self.assertNotEqual(self.ceiling("academic_course", stage="S3", data_classification="internal", hosting="sovereign-cloud"), "A4")

    def test_rights_without_human_path_is_blocked(self):
        self.assertEqual(self.ceiling(stage="S7", affects_rights=True, human_path_exists=False), "A0")

    def test_personal_data_never_on_foreign_cloud(self):
        self.assertEqual(self.ceiling(data_classification="personal", hosting="foreign-commercial-cloud"), "A0")

    def test_irreversible_external_effect_needs_a_person(self):
        self.assertEqual(self.ceiling(stage="S7", external_effect=True, reversible=False), "A2")

    def test_cross_border_without_agreement(self):
        self.assertEqual(self.ceiling(cross_border_data=True), "A0")

    def test_ai_governance_disclosure(self):
        d = assess(AgentTask(stage="S2", purpose="x", analyses_ai_governance=True))
        self.assertTrue(d.disclosures)


class TestReadiness(unittest.TestCase):
    def test_all_critical_at_two_is_window_ready(self):
        r = Readiness.load()
        entries = {i.id: 2 for i in r.indicators}
        self.assertTrue(r.score(entries).window_ready)

    def test_critical_gap_blocks(self):
        r = Readiness.load()
        entries = {i.id: 2 for i in r.indicators}
        entries["offline-parity"] = 1
        rep = r.score(entries)
        self.assertFalse(rep.window_ready)
        self.assertEqual([s.indicator.id for s in rep.critical_gaps], ["offline-parity"])

    def test_level_three_needs_evidence(self):
        r = Readiness.load()
        rep = r.score({"drills": 3})
        self.assertTrue(any("level 3" in p for p in rep.problems))


class TestIllich(unittest.TestCase):
    def test_one_failure_makes_it_manipulative(self):
        answers = {rid: True for rid in ["anyone-can-use", "user-sets-purpose", "stays-optional", "human-path",
                                         "builds-competence", "held-in-common", "inspectable", "amplifies-no-one"]}
        self.assertTrue(evaluate_ai(answers).verdict.startswith("Convivial"))
        answers["human-path"] = False
        self.assertIn("human path", evaluate_ai(answers).verdict)

    def test_balance_frustration(self):
        res = evaluate_balance({"radical-monopoly": True, "polarization": True})
        self.assertTrue(any("Frustration" in f for f in res.failures))


class TestCases(unittest.TestCase):
    def test_diplomatic_boards_import_and_validate(self):
        cases = load_diplomatic(os.path.join(ROOT, "scripts", "dip_content.py"))
        self.assertEqual(len(cases), 4)
        for c in cases:
            self.assertEqual(c.validate(), [], c.id)

    def test_unsourced_fact_is_flagged(self):
        c = Case.from_dict({"id": "x", "title": "x", "jurisdiction": "x", "template": "crisis-windows", "as_of": "2026-12",
                            "rows": [{"label": "r", "cells": [{"text": "a", "status": "fact"}, {"text": "b", "status": "fact"},
                                                              {"text": "c", "status": "held"}]}]})
        self.assertEqual(len(c.validate()), 3)


class TestAIAudit(unittest.TestCase):
    def setUp(self):
        self.audit = AIAudit.load()

    def test_nine_categories_every_step_answers_the_role_question(self):
        self.assertEqual(list(self.audit.categories), [f"CAT-0{i}" for i in range(1, 10)])
        self.assertEqual(len(self.audit.questions), 9)
        for c in self.audit.categories.values():
            self.assertTrue(c["steps"], c["id"])
            for st in c["steps"]:
                self.assertTrue(st["role"].strip(), f"{c['id']} {st['step']}")
                if st["verdict"] in ("keep_human", "dont_build"):
                    self.assertEqual(st["ceiling"], "A0", f"{c['id']} {st['step']}")

    def test_every_category_keeps_a_step_human_and_creates_a_role(self):
        for c in self.audit.categories.values():
            if c["id"] == "CAT-09":
                continue
            self.assertTrue(any(st["verdict"] == "keep_human" for st in c["steps"]), c["id"])
            self.assertTrue(any(st["role_created"] for st in c["steps"]), c["id"])

    def test_default_worksheets_pass_except_unanswered_open_scope(self):
        for cid in self.audit.categories:
            res = self.audit.check(self.audit.worksheet(cid))
            if cid == "CAT-09":
                self.assertFalse(res.ok)
                ws = self.audit.worksheet(cid)
                ws["open_scope_answers"] = {q: "answered" for q in ws["open_scope_answers"]}
                self.assertTrue(self.audit.check(ws).ok)
            else:
                self.assertTrue(res.ok, f"{cid}: {res.errors}")

    def test_decision_about_a_person_cannot_be_automated(self):
        ws = self.audit.worksheet("CAT-07")
        ws["steps"][2].update(verdict="automate", ceiling="A2")  # deciding fraud and penalties
        errors = " ".join(self.audit.check(ws).errors)
        self.assertIn("never automate", errors)
        self.assertIn("named person", errors)

    def test_ceiling_above_policy_is_an_error(self):
        ws = self.audit.worksheet("CAT-01")
        ws["steps"][1]["ceiling"] = "A3"  # rights questions, personal data
        self.assertTrue(any("agentic policy allows" in e for e in self.audit.check(ws).errors))

    def test_act_with_approval_needs_a_drill(self):
        ws = self.audit.worksheet("CAT-04")
        res = self.audit.check(ws)
        self.assertTrue(res.ok)
        self.assertTrue(any("drilled" in c for c in res.conditions))
        ws["drilled"] = True
        self.assertFalse(any("drilled" in c for c in self.audit.check(ws).conditions))

    def test_keep_human_with_ai_ceiling_is_an_error(self):
        ws = self.audit.worksheet("CAT-08")
        ws["steps"][4]["ceiling"] = "A2"  # approval or denial
        self.assertTrue(any("must be A0" in e for e in self.audit.check(ws).errors))


class TestCLI(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-m", "ccw", *args], cwd=ROOT, capture_output=True, text=True)

    def test_init_and_assess(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.run_cli("init", d, "--profile", "domestic_municipal")
            self.assertEqual(r.returncode, 0, r.stderr)
            for f in ("plan.md", "readiness.json", "case.json", "agent_tasks.json"):
                self.assertTrue(os.path.exists(os.path.join(d, f)), f)
            r = self.run_cli("assess", os.path.join(d, "readiness.json"))
            self.assertEqual(r.returncode, 2)  # blank scorecard is not window-ready
            with open(os.path.join(d, "agent_tasks.json")) as f:
                self.assertEqual(json.load(f)["profile"], "domestic_municipal")
            r = self.run_cli("agent-check", os.path.join(d, "agent_tasks.json"))
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_ai_audit_init_and_check(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "permits.json")
            r = self.run_cli("ai-audit", "init", "CAT-08", "--system", "Permits", "--out", path)
            self.assertEqual(r.returncode, 0, r.stderr)
            r = self.run_cli("ai-audit", "check", path)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("Role plan", r.stdout)

    def test_plan_json(self):
        r = self.run_cli("plan", "--profile", "foreign_ministry", "--json")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["profile"], "foreign_ministry")


if __name__ == "__main__":
    unittest.main()
