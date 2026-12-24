# translate-skill: Chinese-English translation skill with RoboMaster glossary (UNNC)

<!-- source: https://github.com/CompPsyUnion/translate-skill -->
<!-- section: tools/translation -->
<!-- about: AI agent skill and prompt template for translating technical Markdown between Chinese and English, with a RoboMaster glossary in CSV form. -->

Prompt instructions and CSV glossaries that make an AI coding assistant translate technical Markdown between Chinese and English in either direction. Made by the Computer Psycho Union at the University of Nottingham Ningbo China; one of its four glossaries covers RoboMaster terms. It contains no robot code.

[Repository](https://github.com/CompPsyUnion/translate-skill) · Computer Psycho Union (University of Nottingham Ningbo China) · license: MIT · last change 2026-10-24

## What you need

- An AI agent that supports skills, e.g. Claude Code, Cursor or Antigravity
- Node.js `npx`, only for the command-line install
- Alternative without install: any mainstream chat LLM plus the prompt template

## Build and run

1. Install from the command line: `npx skills add CompPsyUnion/translate-skill`
2. Or copy the folder `.agents/skills/translate-skill` into the root of your project.
3. Ask the agent, for example: `Please use translate-skill to translate README.md into Chinese.` For English output, name English instead. Direction can also be detected from the document language.
4. Read the result in the new file: `_en.md` suffix for English output, `_zh.md` for Chinese. The source file is not overwritten.
5. Check the self-review table. For documents over 15 paragraphs the full table goes to `<basename>_review.md`.
6. Without installing: paste `docs/prompt_for_md.md` into a chat LLM and put the document in the source slot at the end.
7. To add your own terms, edit the CSV files in `.agents/skills/translate-skill/resources`.

## Where things are

| Path | What is there |
|---|---|
| `.agents/skills/translate-skill/resources/glossary_aim.csv` | RoboMaster glossary: competitions, robots, field elements, referee system, match stages |
| `.agents/skills/translate-skill/SKILL.md` | Core instructions, Markdown protection rules and self-review workflow |
| `docs/prompt_for_md.md` | Single prompt for both directions, usable without installing the skill |
| `.agents/skills/translate-skill/resources/glossary_cs.csv` | General computer science glossary |
| `.agents/skills/translate-skill/resources/glossary_unnc.csv` | University institution and degree terms |
| `.agents/skills/translate-skill/resources/glossary_cpu.csv` | Student club names, events and recruiting terms |
| `.agents/skills/translate-skill/examples/` | Two bilingual sample pairs: stack vs. heap, and Docker |
| [`README.md`](https://github.com/CompPsyUnion/translate-skill/blob/main/README.md) | Full documentation in English and Chinese |

## Good to know

- The RoboMaster glossary started from `unnc-aim/aim-translation-skill`. The README says it was extended with official terms checked against the RoboMaster rules and robot building specification manuals.
- Code blocks, inline code, LaTeX formulas, link URLs and YAML frontmatter structure are to stay unchanged; only natural-language text and link display text are translated.
- The AI scores each paragraph from 0 to 100: 40% meaning, 30% code and syntax safety, 30% writing quality. Any paragraph under 85, or an average under 90, triggers retranslation, up to 3 loops.
- The scores come from the same AI that translates. The README describes no external checker and gives no measured accuracy, so have a person check critical specifications.
- The README describes Markdown and text only. It does not mention PDF, Word or image input, so manuals in those formats would need conversion first.
- The university and club glossaries are specific to UNNC. Another team will mainly want the RoboMaster and computer science files, plus its own terms.
- The README does not state the number of glossary entries or which rules manual season was used. The glossary contents were not read for this note.
- MIT license. Created 2026-09-04, last changed 2026-10-24.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
