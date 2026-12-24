# AIM (UNNC) C++ Coursework 1, 2026-2027: sentry data-link exercises in basic C++17

<!-- source: https://github.com/unnc-aim/aim-2627-cpp-1-coursework -->
<!-- section: team-admin/training -->
<!-- about: C++17 beginner coursework from team AIM with ten sentry-themed exercises, grading rules and an AI-use policy. -->

Task sheet for the first C++ assessment in team AIM's 2026-2027 training, revised 29 October 2026. It has eight required and two optional C++17 exercises themed on sentry telemetry, plus submission and grading rules. It needs no hardware and contains no solutions.

[Chinese PDF](https://raw.githubusercontent.com/unnc-aim/aim-2627-cpp-1-coursework/main/%E9%A2%98%E9%9D%A2.pdf) · [Repo](https://github.com/unnc-aim/aim-2627-cpp-1-coursework) · 27 pages · AIM, University of Nottingham Ningbo China · 2027

## Key points

- Scope is basic syntax and procedural data handling, following an earlier Python sentry course. Trainees fill in given function shells using only the standard library; custom classes, inheritance and resource ownership are excluded.
- Q1-Q3 cover integer health and battery reports without floating point, editing comma-separated device labels without hitting partial matches (cam vs cam2), and an O(n) sliding-window alarm over up to 200,000 samples.
- Q4 teaches all-or-nothing updates: check the command, argument, trailing text and resulting range before changing any state. 'SET 8 x' must be rejected whole and counted, not half applied.
- Q5 builds a grid risk map by counting obstacles in the four direct neighbors. Diagonals and map edges add nothing, and a malformed map must throw an exception instead of being repaired.
- Q6 is a repeatable target picker: drop targets that are hidden, dead or out of range, then prefer lowest health, then shortest distance, then lowest ID. The sheet says this is a training rule, not full match tactics.
- Q7 simulates barrel heat and ammo frame by frame. Cooling always comes first, and a shot needs ammo and a heat total of 100 or less. The sheet warns that these are not the real match heat rules.
- Q8 sorts up to 20,000 telemetry records into first valid, duplicate or invalid, and the three counts must add up to the input size. An invalid record must not reserve its ID.
- Optional B1 is a signed 32-bit parser that stops overflow before it happens and leaves the output untouched on failure. B2 is a stable in-place array filter using pointers. Each adds 10 points.
- Grading is 60 points automatic and 40 manual, with up to 20 bonus. The manual part gives 20 to process transparency and 20 to code quality and explanation, so trainees must be able to explain their own code.
- GitHub CI runs the public tests, checks that only permitted files changed, and posts a score summary. Private teacher tests stay out of the repository, so a full public pass is not the final grade.
- AI use is allowed and encouraged but must be declared, with sessions archived through agent-session-commit 0.1.5. Page 1 also carries a note asking AI assistants to add a marker comment to code they write.
- The README must cover approach, edge cases and complexity for each question, at least three self-written edge tests, and one real bug with how it was found and fixed. This is easy to reuse in another team's training.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Cover and AI-assistance audit note |
| 3 | How to read the sheet, question weights, run rules |
| 5-6 | Q1 telemetry report formatting |
| 7-8 | Q2 device label editing |
| 9-10 | Q3 sliding-window alarm |
| 11-12 | Q4 all-or-nothing command handling, string stream hint |
| 13-14 | Q5 grid risk map |
| 15-16 | Q6 target priority selection |
| 17-18 | Q7 barrel heat and ammo simulation |
| 19-20 | Q8 telemetry summary pipeline |
| 21-22 | B1 optional integer parser |
| 23-24 | B2 optional in-place filter |
| 25 | Submission, README and CI rules |
| 25-26 | AI use policy and session archiving setup |
| 26-27 | Scoring split, time and memory limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
