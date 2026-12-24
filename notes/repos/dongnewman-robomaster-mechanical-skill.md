# RoboMaster Mechanical Skill: SolidWorks design and review skill for AI agents (ARTINX, 2027)

<!-- source: https://github.com/dongnewman/RoboMaster-Mechanical-Skill -->
<!-- section: mechanical/design-skills -->
<!-- about: Codex skill from ARTINX that gives an AI agent RoboMaster SolidWorks design rules and a referee CAD model index; suited to local edits, not full layouts. -->

A Codex skill that gives an AI agent RoboMaster mechanical design rules for drawing and checking parts in SolidWorks. It was written by the embedded control lead of ARTINX (SUSTech), not by the mechanical group. It is not tied to one robot type. The author trusts it for local edits, not whole-robot layouts.

[Repository](https://github.com/dongnewman/RoboMaster-Mechanical-Skill) · PowerShell · ARTINX (Southern University of Science and Technology) · 2027 · license: MIT · last change 2026-12-23

## What you need

- SolidWorks
- Codex; the author used it with a model the README calls GPT-6.3 Astra
- Reasoning effort set to xhigh, as the author suggests
- Enough model usage quota; the README warns that it can run out

## Build and run

1. Download the repository ZIP from `https://github.com/dongnewman/RoboMaster-Mechanical-Skill/archive/refs/heads/main.zip`.
2. Give the ZIP to the GPT agent and ask it to install the skill. The README gives no manual install steps.
3. Edit `rm-mechanical-design/references/team.md` to replace the default habits with your own team's.
4. Set the agent to xhigh reasoning effort and ask for a specific, local design change.
5. Review every drawing yourself before sending it for machining.

## Where things are

| Path | What is there |
|---|---|
| [`rm-mechanical-design/`](https://github.com/dongnewman/RoboMaster-Mechanical-Skill/tree/main/rm-mechanical-design) | The skill itself, including its reference files |
| `rm-mechanical-design/references/team.md` | Team habits; the file to change for your own team |
| `rm-mechanical-design/references/models.md` | Index of the referee system CAD models |
| [`README.md`](https://github.com/dongnewman/RoboMaster-Mechanical-Skill/blob/main/README.md) | Background, limits and install advice, in Chinese |
| [`LICENSE`](https://github.com/dongnewman/RoboMaster-Mechanical-Skill/blob/main/LICENSE) | MIT license text |

## Good to know

- Design concerns named in the README: low weight with enough strength, lightening cutouts, screw choice, referee system mounting rules, size limits, interference, wiring layout, machinability and cost.
- It pushes the agent toward standard parts. The author says that without this instruction the model draws many needless custom machined parts, which raises cost.
- The author warns that drawings can still contain very basic errors, so a person must check them before machining.
- The author reports good results on local edits and on hard, open-ended problems such as assembly interference left to run overnight, but says AI is still weak at whole mechanical layouts. No measurements are given.
- It is meant to help new mechanical members and other groups produce drawings quickly, but the author advises against use by people with no mechanical ability.
- It has only been tried with Codex and GPT. Other agents and models are untested by the author.
- The library index lists 14 official referee CAD models and 2027 rule PDFs as bundled. Check them against the current official releases before relying on them.
- Two top-level files have Chinese names: a quick-start guide (`.md`) and a Windows `.cmd` script whose name says it fills in missing manuals. The README does not explain the script, so read it before running it.
- The README is in Chinese, and the language of the skill files was not checked. The license is MIT. The repository was created on 2026-12-22 and last changed on 2026-12-23, so it has little history.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
