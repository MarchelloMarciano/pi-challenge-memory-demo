# P.I. Challenge Memory - Live Demo Script

Target time: 4 minutes 20 seconds. Hard stop: 5 minutes.
Public sample jobs only. No private family data. Do not open or show `opencode.json`, `opencode.json.bak`, `.env`, or any API key.

## Before the timer starts

1. Open Terminal.
2. Type this command and press Enter:

```bash
cd ~/pi-challenge-memory-demo
```

3. Clear the screen:

```bash
clear
```

4. Open the OpenCode window already working in `~/pi-challenge-memory-demo`.
5. Close any window that shows settings, config, keys, email, calendar, or private files.
6. Check that the title on your first slide is `P.I. Challenge Memory`.

## 0:00 - 0:20 | Open and introduce

Say: "This is P.I. Challenge Memory. Every challenge teaches the next agent. We will see Agent A fail, save the lesson in Meko, and Agent B read that lesson first and pass. This is a public sample with no private family data."

## 0:20 - 1:10 | Run the local demo

Click the Terminal window. Type this command and press Enter:

```bash
python3 demo.py
```

Point at these lines as they appear:

- `Challenge: Vendfilter pixel infinite family mode`
- `Agent A first attempt: NEEDS TEACHING because rule not known yet.`
- `Lesson: keep words ending a e i o u, keep order, join commas no spaces.`
- `New input: Vendfilter emerald phone mode gold`
- `Agent B output: phone,mode`
- `Agent B result: PASS`
- `Time saved: 1 failed retry avoided`

Say: "Agent A tries without a lesson and gets NEEDS TEACHING. The lesson is saved for Agent B. Agent B reads it first, keeps phone and mode, and outputs phone,mode. That is a PASS and avoids one failed retry."

## 1:10 - 2:25 | Store the decision trace in Meko

Click the OpenCode window. Paste this prompt and press Enter:

```text
Use only Meko MCP tools in datapack pi-challenge-memory. Do not read or edit files. Do not show any key. Create a conversation in that datapack, then call memory_add with agent_id opencode:pi-challenge-memory-demo and store this public sample decision trace as a memory:

P.I. Challenge Memory Demo - Agent A/B decision trace. ContextCon public demo. Sample jobs only. No private family data. Job type: filter vowel end words. Challenge: Vendfilter pixel infinite family mode. First attempt: Vendfilter pixel infinite family mode -> NEEDS TEACHING (rule not known yet). Result: NEEDS TEACHING. Lesson learned: keep words ending a e i o u, keep order, join commas no spaces. Next agent must read this lesson before trying. New input result: Vendfilter emerald phone mode gold -> phone,mode (PASS). Time saved: 1 failed retry avoided.

Print the exact memory_add result and the memory ID.
```

Point at the returned memory ID and the stored text.

Say: "Agent A's decision trace is now stored in Meko in the pi-challenge-memory datapack. The trace includes the challenge, first attempt, result, lesson learned, next input result, and time saved."

If the Meko tool fails: read the exact error plainly, do not guess, and continue with the local demo and close.

## 2:25 - 3:30 | Search Meko and read the trace back

In the same OpenCode window, paste this prompt and press Enter:

```text
Use only Meko MCP tools in datapack pi-challenge-memory. Do not read or edit files. Do not show any key. Use the same conversation ID from the store step as run_id. Call memory_search with limit 5 and this query:

P.I. Challenge Memory Demo Agent A B decision trace Vendfilter emerald phone mode gold NEEDS TEACHING

Print the exact memory_search result and read back the Challenge, First attempt, Result, Lesson learned, Next agent must read this lesson before trying, New input result, and Time saved fields. Confirm the memory ID matches the stored memory.
```

If no memory comes back, wait 5 seconds and run the same prompt once more.

Point at:

- the same memory ID
- `NEEDS TEACHING`
- `phone,mode (PASS)`
- `Time saved`

Say: "This is Agent B's step. Meko search returns the same memory, so Agent B reads the lesson before trying. The new input is Vendfilter emerald phone mode gold, and the result is phone,mode, PASS. That saves one failed retry."

## 3:30 - 3:55 | Show the proof

Click the Terminal window. Type this command and press Enter:

```bash
python3 test_demo.py
```

Point at:

- `Ran 12 tests`
- `OK`

Say: "The demo has 12 passing tests. Earlier, Meko knowledge search found 5 matching chunks from the imported sample file."

## 3:55 - 4:20 | Close

Say: "Every challenge teaches the next agent. Agent A fails, the lesson and decision trace go into Meko, and Agent B reads Meko first and passes. This is public sample data only, with no keys or private family files. Next, Jerome will review the clean repo and give exact approval before anything is pushed or submitted. Thank you."

## Backup plan if live Meko is slow

Do not wait past 4:40. Show the local demo result, state the exact Meko error plainly, and close with the proof already recorded. Do not guess or invent a Meko result.
