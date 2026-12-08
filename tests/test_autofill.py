"""Exercise both application autofill command-line entry points."""

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
MAP = SKILLS / "application-field-map" / "scripts" / "map_fields.py"
REVIEW = SKILLS / "application-field-review" / "scripts" / "review_fields.py"
FIXTURE = ROOT / "examples" / "application.json"


class ApplicationAutofillTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def run_input(self, content, script=MAP):
        with tempfile.TemporaryDirectory() as folder:
            filename = Path(folder) / "input.json"
            if isinstance(content, bytes):
                filename.write_bytes(content)
            else:
                filename.write_text(json.dumps(content), encoding="utf-8")
            return subprocess.run(
                [sys.executable, "-B", str(script), str(filename)],
                text=True, capture_output=True, check=False,
            )

    def assert_invalid(self, content, fragment):
        for script in (MAP, REVIEW):
            with self.subTest(script=script.name):
                result = self.run_input(content, script)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
                self.assertIn(fragment, result.stderr)
                self.assertNotIn("DO-NOT-PRINT", result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_examples_are_exact(self):
        for script, expected in ((MAP, "field-map.md"), (REVIEW, "field-review.md")):
            with self.subTest(script=script.name):
                result = self.run_input(self.data, script)
                self.assertEqual(result.returncode, 0)
                self.assertEqual(result.stdout, (ROOT / "examples" / expected).read_text(encoding="utf-8"))
                self.assertFalse(result.stderr)

    def test_fact_is_scoped_to_form_and_field(self):
        fact = self.data["facts"][0]
        fact["approved_for"] = [
            {"form_id": "DEMO-18", "field_id": "public-name"},
            {"form_id": "DEMO-17", "field_id": "Public-Name"},
        ]
        for script in (MAP, REVIEW):
            result = self.run_input(self.data, script)
            self.assertEqual(result.returncode, 0)
            self.assertIn("Approval needed", result.stdout)
            self.assertNotIn(fact["value"], result.stdout)
            self.assertNotIn(fact["source_id"], result.stdout)

    def test_sensitive_fact_withholds_otherwise_mapped_field(self):
        self.data["mappings"][0]["fact_ids"].append("F4")
        self.data["fields"][0]["label"] = "DO-NOT-PRINT"
        for script in (MAP, REVIEW):
            result = self.run_input(self.data, script)
            self.assertEqual(result.returncode, 0)
            self.assertRegex(result.stdout, r"`public-name` \| — \| (?:Yes \| )?Withheld")
            for masked in ("SYNTHETIC-WITHHELD", "PRIVATE-04", "Avery Example", "DO-NOT-PRINT"):
                self.assertNotIn(masked, result.stdout + result.stderr)

    def test_sensitive_field_without_candidates_stays_withheld(self):
        self.data["mappings"] = []
        result = self.run_input(self.data, REVIEW)
        self.assertIn("`manual-identity` | — | Yes | Withheld", result.stdout)

    def test_ambiguity_even_when_values_match(self):
        self.data["facts"][2]["value"] = self.data["facts"][1]["value"]
        result = self.run_input(self.data)
        self.assertIn("`location-choice` | Office preference | Ambiguous | — | —", result.stdout)
        self.assertNotIn("Central office", result.stdout)

    def test_no_type_coercion_for_approved_facts(self):
        self.data["facts"][4]["kind"] = "boolean"
        self.data["facts"][4]["value"] = True
        result = self.run_input(self.data, REVIEW)
        self.assertIn("`experience` | Whole years of project work | No | Type mismatch", result.stdout)

    def test_false_boolean_is_a_value(self):
        self.data["facts"][4]["kind"] = self.data["fields"][4]["kind"] = "boolean"
        self.data["facts"][4]["value"] = False
        result = self.run_input(self.data)
        self.assertIn("Mapped | false | `PROFILE-05`", result.stdout)

    def test_wrong_boolean_flag_type_fails(self):
        self.data["fields"][3]["sensitive"] = "DO-NOT-PRINT"
        self.assert_invalid(self.data, "field 4 sensitive must be a JSON boolean")

    def test_wrong_declared_type_fails_without_value(self):
        self.data["facts"][4]["value"] = "DO-NOT-PRINT"
        self.assert_invalid(self.data, "fact 5 value must match its declared kind")

    def test_errors_show_locations_not_ids_or_values(self):
        variations = (
            ("fields", 0, "id", "DO-NOT-PRINT\n", "field 1 id"),
            ("fields", 1, "id", "public-name", "field 2 repeats"),
            ("mappings", 0, "fact_ids", ["DO-NOT-PRINT"], "mapping 1 references an unknown fact"),
            ("facts", 0, "source_id", "DO-NOT-PRINT@example.invalid", "fact 1 source_id"),
        )
        for collection, index, key, value, message in variations:
            with self.subTest(message=message):
                data = copy.deepcopy(self.data)
                data[collection][index][key] = value
                self.assert_invalid(data, message)

    def test_invalid_json_diagnostics_do_not_echo_content(self):
        self.assert_invalid(b'{"DO-NOT-PRINT":}', "invalid JSON at line")
        self.assert_invalid(b'{"DO-NOT-PRINT":0,"DO-NOT-PRINT":1}', "duplicate JSON key")
        self.assert_invalid(b'{"DO-NOT-PRINT":NaN}', "nonstandard JSON constant")
        self.assert_invalid(b'DO-NOT-PRINT\xff', "readable UTF-8")

    def test_markdown_values_are_literal(self):
        self.data["fields"][0]["label"] = "A | B <C>"
        self.data["facts"][0]["value"] = "[example](https://example.invalid)"
        result = self.run_input(self.data)
        self.assertIn(r"A \| B &lt;C&gt;", result.stdout)
        self.assertIn(r"\[example\]\(https://example\.invalid\)", result.stdout)

    def test_shared_parser_stays_identical(self):
        self.assertEqual(
            MAP.with_name("autofill.py").read_bytes(),
            REVIEW.with_name("autofill.py").read_bytes(),
        )


if __name__ == "__main__":
    unittest.main()
