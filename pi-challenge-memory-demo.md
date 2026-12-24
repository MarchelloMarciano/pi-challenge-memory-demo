# P.I. Challenge Memory Demo

ContextCon public demo. Sample jobs only. No private family data.

## Idea
Every challenge teaches the next agent.
Agent A tries a sample coding challenge, fails, and stores the lesson and decision trace in Meko.
Agent B reads Meko first, learns from the fail, and passes the same job type on a new input.

## Sample job
Job type: filter vowel end words.
Rule: keep words ending in a, e, i, o, or u. Keep order. Join with commas, no spaces.
Example: Vendfilter apple cat egg dog -> apple
New input: Vendfilter pixel infinite family mode -> infinite,mode

## Decision trace format
Challenge:
First attempt:
Result: NEEDS TEACHING or PASS
Lesson learned:
Next agent must read this lesson before trying.
New input result:
Time saved:

## Safety
Public sample jobs only.
Never store passwords, API keys, family data, camera data, private code, addresses, or account numbers in Meko.
