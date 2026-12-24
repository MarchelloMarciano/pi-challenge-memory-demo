# P.I. Challenge Memory Demo

ContextCon public demo. Sample jobs only. No private family data.

Every challenge teaches the next agent. Agent A tries a sample job without
the lesson and gets `NEEDS TEACHING`. The lesson and decision trace are stored
in the Meko datapack `pi-challenge-memory`. Agent B reads Meko first, learns
from Agent A's fail, and passes the same job type on a new input.

## Sample job

- Job type: filter vowel end words.
- Rule: keep words ending in `a`, `e`, `i`, `o`, or `u`. Keep order. Join with commas, no spaces.
- Example: `Vendfilter apple cat egg dog -> apple`
- Challenge input: `Vendfilter pixel infinite family mode -> infinite,mode`

## Demo flow

1. Challenge: `Vendfilter pixel infinite family mode`
2. Agent A tries without a lesson: `NEEDS TEACHING` because the rule is not known yet.
3. Lesson: keep words ending `a e i o u`, keep order, join commas with no spaces.
4. The lesson and decision trace are stored in Meko datapack `pi-challenge-memory`.
5. Agent B reads Meko first.
6. New input: `Vendfilter emerald phone mode gold`
7. Agent B output: `phone,mode`
8. Agent B result: `PASS`

The local `demo.py` is a no-dependency Python demo. It prints the story and
timings, and uses a local copy of the public Meko lesson for Agent B. The real
Meko MCP store and search read-back are run by OpenCode with Meko MCP tools.

## Decision trace

```text
Challenge: Vendfilter pixel infinite family mode
First attempt: Vendfilter pixel infinite family mode -> NEEDS TEACHING (rule not known yet)
Result: NEEDS TEACHING
Lesson learned: keep words ending a e i o u, keep order, join commas no spaces
Next agent must read this lesson before trying.
New input result: Vendfilter emerald phone mode gold -> phone,mode (PASS)
Time saved: 1 failed retry avoided (Agent B pass took <measured> ms)
```

`demo.py` prints elapsed step times in milliseconds. `Time saved` reports one
failed retry avoided and the measured Agent B pass time.

## Files

- `demo.py` - plain Agent A / Agent B demo with timings and decision trace.
- `test_demo.py` - standard-library `unittest` tests with agent checks and output checks.
- `PRESENTATION.md` - 7 plain slides for the ContextCon presentation.
- `DEMO_SCRIPT.md` - timed live demo script under 5 minutes with exact commands and prompts.
- `SUBMISSION_CHECKLIST.md` - safety, repo, setup, and approval checklist.
- `README.md` - this guide.
- `.gitignore` - covers `opencode.json`, `opencode.json.bak`, `.env`, and Python cache files.

## Run

```bash
python3 demo.py
python3 test_demo.py
```

If pytest is installed, the same tests also run with:

```bash
python3 -m pytest test_demo.py
```

## Safety

Public sample jobs only. Never store passwords, API keys, family data, camera
data, private code, addresses, or account numbers in Meko. Do not commit, push,
publish, or submit this demo until Jerome gives exact approval.
