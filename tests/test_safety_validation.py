"""Offline SafetyGate boundary tests; no agent or provider execution."""
import unittest

from safety import SafetyGate


class SafetyValidationTests(unittest.TestCase):
    def test_non_text_input_is_refused(self):
        for value in (None, False, 0, [], {}, 123, ["fixture"]):
            with self.subTest(value_type=type(value).__name__):
                decision = SafetyGate().evaluate(value)
                self.assertFalse(decision.allowed)
                self.assertEqual(decision.reasons, ["invalid_input"])

    def test_invalid_input_is_refused_even_with_explicit_override(self):
        decision = SafetyGate(allow_risky=True).evaluate(None)
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.reasons, ["invalid_input"])

    def test_override_setting_must_be_boolean(self):
        for value in ("false", "true", 1, None, []):
            with self.subTest(value_type=type(value).__name__):
                with self.assertRaises(TypeError):
                    SafetyGate(allow_risky=value)

    def test_valid_text_contract_unchanged(self):
        gate = SafetyGate()
        self.assertTrue(gate.evaluate("Neutral fixture.").allowed)
        self.assertTrue(gate.evaluate("").allowed)
        self.assertFalse(gate.evaluate("ransomware").allowed)


if __name__ == "__main__":
    unittest.main()
