# P.I. Challenge Memory

ContextCon public demo presentation - 7 slides, plain English, public sample data only.

## Slide 1 - Title: P.I. Challenge Memory

- ContextCon public demo
- Every challenge teaches the next agent
- Sample jobs only. No private family data.

Say: "This is P.I. Challenge Memory. A failed challenge becomes a lesson that helps the next agent pass."

## Slide 2 - Problem and Idea

Problem: Agents repeat the same failures because the lesson is not saved.

Idea: Every challenge teaches the next agent.

- Agent A tries, fails, and records the lesson.
- Meko keeps the lesson and decision trace.
- Agent B reads Meko first, then tries a new input.

Say: "Today, the next agent often starts from zero. Our idea is simple: save what Agent A learned so Agent B does not repeat the same fail."

## Slide 3 - Agent A: NEEDS TEACHING

- Challenge: `Vendfilter pixel infinite family mode`
- Agent A tries without a lesson.
- Result: `NEEDS TEACHING`
- Reason: the rule is not known yet.

Say: "Agent A gets the sample job without the lesson. It does not know the filter rule yet, so the honest result is NEEDS TEACHING."

## Slide 4 - Meko Stores the Lesson and Decision Trace

Datapack: `pi-challenge-memory`

Lesson learned: keep words ending `a e i o u`, keep order, join commas with no spaces.

Decision trace fields:

- Challenge
- First attempt
- Result
- Lesson learned
- Next agent must read this lesson before trying
- New input result
- Time saved

Say: "Agent A's lesson and decision trace are stored in Meko. The trace keeps the challenge, the fail, the lesson, and the result for the next agent."

## Slide 5 - Agent B Reads Meko First and Passes

- Agent B reads the Meko lesson before trying.
- New input: `Vendfilter emerald phone mode gold`
- Output: `phone,mode`
- Result: `PASS`
- Time saved: 1 failed retry avoided

Say: "Agent B reads the lesson first. The words ending in a vowel are phone and mode, in that order. So the output is phone,mode and the result is PASS."

## Slide 6 - Proof and Safety

Proof:

- `python3 test_demo.py` ran 12 tests: `OK`
- Meko knowledge search found 5 matching chunks from the imported file
- The stored decision trace was read back from Meko with the same memory ID

Safety:

- Public sample jobs only
- No API keys, passwords, private family data, camera data, addresses, account numbers, or private code in the repo or Meko

Say: "We verified the demo with 12 passing tests and read the stored trace back from Meko. This is a public sample demo only, with no private data."

## Slide 7 - Next Steps

- Jerome runs the live demo using `DEMO_SCRIPT.md` in under 5 minutes.
- Record the demo video in under 5 minutes.
- Review the clean public GitHub repo and setup instructions.
- Get Jerome's exact approval before any commit, push, publish, or submission.
- Submit the P.I. Challenge Memory demo for ContextCon.

Say: "Next, Jerome runs the live version, records a short video, reviews the clean repo, and gives exact approval before we push or submit."
