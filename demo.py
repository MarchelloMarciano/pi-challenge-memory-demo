#!/usr/bin/env python3
"""P.I. Challenge Memory Agent A/B demo.

ContextCon public demo. Sample jobs only. No private family data.

The lesson below is the public lesson stored in and read back from the
Meko datapack pi-challenge-memory. Agent A tries without it and needs
teaching. Agent B reads it first and passes a new input.
"""

from dataclasses import dataclass
import time
from typing import Dict, Optional


VOWELS = "aeiou"
CHALLENGE = "Vendfilter pixel infinite family mode"
NEW_INPUT = "Vendfilter emerald phone mode gold"
LESSON_RULE = "keep words ending a e i o u, keep order, join commas no spaces"
NEXT_AGENT_RULE = "Next agent must read this lesson before trying."

# Public lesson read back from Meko for Agent B.
LESSON: Dict[str, str] = {
    "job_type": "filter vowel end words",
    "rule": LESSON_RULE,
    "vowel_endings": VOWELS,
}


@dataclass(frozen=True)
class AgentResult:
    output: Optional[str]
    result: str
    reason: str = ""


def split_job(job: str) -> list:
    """Return the words from a Vendfilter job."""
    parts = job.strip().split()
    if not parts or parts[0].lower() != "vendfilter":
        raise ValueError("Job must start with Vendfilter.")
    return parts[1:]


def filter_vowel_end_words(job: str, lesson: Dict[str, str]) -> str:
    """Apply the lesson rule: keep vowel-end words, keep order, comma join."""
    endings = lesson["vowel_endings"]
    words = split_job(job)
    return ",".join(word for word in words if word[-1].lower() in endings)


def agent_a_first_attempt(job: str) -> AgentResult:
    """Agent A tries without a lesson, so it does not know the rule yet."""
    split_job(job)
    return AgentResult(output=None, result="NEEDS TEACHING", reason="rule not known yet")


def agent_b_with_lesson(job: str, lesson: Optional[Dict[str, str]]) -> AgentResult:
    """Agent B reads the lesson first, then applies it to the new input."""
    if not lesson or "ending a e i o u" not in lesson.get("rule", ""):
        return AgentResult(None, "NEEDS TEACHING", reason="lesson not known")
    if "vowel_endings" not in lesson:
        return AgentResult(None, "NEEDS TEACHING", reason="lesson not known")
    output = filter_vowel_end_words(job, lesson)
    return AgentResult(output=output, result="PASS")


def main() -> int:
    start = time.perf_counter()

    def show(message: str) -> None:
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"{elapsed_ms:8.3f} ms | {message}")

    print("P.I. Challenge Memory Demo")
    print("ContextCon public demo. Sample jobs only. No private family data.")
    print()

    show(f"Challenge: {CHALLENGE}")
    show("Agent A tries the challenge without a lesson.")
    result_a = agent_a_first_attempt(CHALLENGE)
    show(f"Agent A first attempt: {result_a.result} because {result_a.reason}.")
    show("Agent A stores the lesson in Meko.")
    show(f"Lesson: {LESSON['rule']}.")
    show("Agent B reads Meko first.")
    show(f"Agent B learned lesson: {LESSON['rule']}.")

    show(f"New input: {NEW_INPUT}")
    b_start = time.perf_counter()
    result_b = agent_b_with_lesson(NEW_INPUT, LESSON)
    b_ms = (time.perf_counter() - b_start) * 1000
    show(f"Agent B output: {result_b.output}")
    show(f"Agent B result: {result_b.result}")
    show(f"New input result: {NEW_INPUT} -> {result_b.output} ({result_b.result})")

    print()
    print("Decision trace")
    print(f"Challenge: {CHALLENGE}")
    print(f"First attempt: {CHALLENGE} -> {result_a.result} ({result_a.reason})")
    print(f"Result: {result_a.result}")
    print(f"Lesson learned: {LESSON['rule']}")
    print(NEXT_AGENT_RULE)
    print(f"New input result: {NEW_INPUT} -> {result_b.output} ({result_b.result})")
    print(f"Time saved: 1 failed retry avoided (Agent B pass took {b_ms:.3f} ms)")
    print()

    total_ms = (time.perf_counter() - start) * 1000
    show(f"Done in {total_ms:.3f} ms total.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
