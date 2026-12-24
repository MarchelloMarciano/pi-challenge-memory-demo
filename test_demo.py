#!/usr/bin/env python3
"""Tests for the P.I. Challenge Memory Agent A/B demo."""

import contextlib
import io
import re
import unittest

import demo


class AgentRuleTests(unittest.TestCase):
    def test_sample_job_rule(self):
        self.assertEqual(
            demo.filter_vowel_end_words("Vendfilter apple cat egg dog", demo.LESSON),
            "apple",
        )

    def test_challenge_input(self):
        self.assertEqual(
            demo.filter_vowel_end_words(demo.CHALLENGE, demo.LESSON),
            "infinite,mode",
        )

    def test_agent_b_new_input(self):
        self.assertEqual(
            demo.filter_vowel_end_words(demo.NEW_INPUT, demo.LESSON),
            "phone,mode",
        )

    def test_agent_a_needs_teaching(self):
        result = demo.agent_a_first_attempt(demo.CHALLENGE)
        self.assertIsNone(result.output)
        self.assertEqual(result.result, "NEEDS TEACHING")
        self.assertEqual(result.reason, "rule not known yet")

    def test_agent_b_passes_with_lesson(self):
        result = demo.agent_b_with_lesson(demo.NEW_INPUT, demo.LESSON)
        self.assertEqual(result.output, "phone,mode")
        self.assertEqual(result.result, "PASS")

    def test_agent_b_without_lesson_needs_teaching(self):
        result = demo.agent_b_with_lesson(demo.NEW_INPUT, None)
        self.assertIsNone(result.output)
        self.assertEqual(result.result, "NEEDS TEACHING")

    def test_invalid_job_is_rejected(self):
        with self.assertRaises(ValueError):
            demo.split_job("NotAFilter apple cat")


class DemoOutputTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            cls.exit_code = demo.main()
        cls.output = output.getvalue()

    def test_exit_code_is_zero(self):
        self.assertEqual(self.exit_code, 0)

    def test_required_step_lines_are_present(self):
        required_lines = [
            "Challenge: Vendfilter pixel infinite family mode",
            "Agent A first attempt: NEEDS TEACHING because rule not known yet.",
            "Lesson: keep words ending a e i o u, keep order, join commas no spaces.",
            "New input: Vendfilter emerald phone mode gold",
            "Agent B output: phone,mode",
            "Agent B result: PASS",
            "New input result: Vendfilter emerald phone mode gold -> phone,mode (PASS)",
        ]
        for line in required_lines:
            self.assertIn(line, self.output)

    def test_steps_show_times_in_milliseconds(self):
        step_pattern = re.compile(r"(?m)^\s*\d+\.\d{3} ms \| .+$")
        self.assertRegex(self.output, step_pattern)
        self.assertIn("Agent B result: PASS", self.output)

    def test_decision_trace_fields_are_printed_in_order(self):
        trace_start = self.output.index("Decision trace")
        trace = self.output[trace_start:]
        fields = [
            "Challenge:",
            "First attempt:",
            "Result:",
            "Lesson learned:",
            "Next agent must read this lesson before trying.",
            "New input result:",
            "Time saved:",
        ]
        positions = [trace.index(field) for field in fields]
        self.assertEqual(positions, sorted(positions))

    def test_decision_trace_values(self):
        trace = self.output.split("Decision trace", 1)[1]
        self.assertIn(
            "First attempt: Vendfilter pixel infinite family mode -> NEEDS TEACHING (rule not known yet)",
            trace,
        )
        self.assertIn("Result: NEEDS TEACHING", trace)
        self.assertIn(
            "Lesson learned: keep words ending a e i o u, keep order, join commas no spaces",
            trace,
        )
        self.assertIn("Next agent must read this lesson before trying.", trace)
        self.assertIn(
            "New input result: Vendfilter emerald phone mode gold -> phone,mode (PASS)",
            trace,
        )
        self.assertRegex(trace, r"Time saved: 1 failed retry avoided \(Agent B pass took \d+\.\d{3} ms\)")


if __name__ == "__main__":
    unittest.main(verbosity=2)
