# DKU RoboMaster skill: AI assistant skill with original rule PDFs, season 2027

<!-- source: https://github.com/dku-robomaster/darkuro-robomaster-skill -->
<!-- section: tools/other -->
<!-- about: Codex and Claude Code skill from Duke Kunshan University that answers RoboMaster questions from 19 bundled 2026 and 2027 rule PDFs and the 2027 rules Q&A spreadsheet. -->

A skill for Codex or Claude Code from the Duke Kunshan University team. It points the assistant to bundled original rule documents (19 PDFs, one Q&A spreadsheet) for rules, mechanical, embedded control, vision, purchasing and training questions. It contains no robot code or CAD.

[Repository](https://github.com/dku-robomaster/darkuro-robomaster-skill) · Python · DKU RoboMaster (Duke Kunshan University) · 2027 · license: not stated · last change 2026-11-19 · **[Code tour](../code-tours/dku-robomaster-darkuro-robomaster-skill.md)**

## What you need

- Python 3.9 or newer (installer and catalog tool use only the standard library)
- Codex, Claude Code, or another assistant that supports skills or AGENTS.md
- A client that can read PDF and XLSX files
- About 97 MiB of disk space for the bundle

## Build and run

1. Clone https://github.com/dku-robomaster/darkuro-robomaster-skill and open a terminal in its root folder.
2. For Claude Code run `python3 install.py --app claude`; it installs to `~/.claude/skills/dku-robomaster`.
3. For Codex run `python3 install.py --app codex`; it installs to `~/.agents/skills/dku-robomaster`. Double-clicking `Install.bat` (Windows) or `Install.command` (macOS) also installs to Codex.
4. For another tool run `python3 install.py --destination <skills folder>`, or copy the whole `skills/dku-robomaster` folder.
5. Start a new session or refresh the skill list, then call `dku-robomaster` with a question. Ask for file version, chapter and page.
6. List the documents without an assistant: `python3 skills/dku-robomaster/scripts/pdf_catalog.py list`. Use `find 2027` in place of `list` to filter by name.
7. Update with `git pull`, then `python3 install.py --app codex --replace` (or `--app claude`). The old copy is moved to `skill-backups/`.
8. Check the bundle with `python3 tools/verify_bundle.py`; it tests file headers, sizes, SHA-256 hashes, references and script syntax.

## Where things are

| Path | What is there |
|---|---|
| `skills/dku-robomaster/SKILL.md` | Entry point the assistant reads |
| `skills/dku-robomaster/assets/rules-originals/` | 19 original PDFs (rules, manuals, build specs, protocols) and the 2027 official rules Q&A spreadsheet |
| `skills/dku-robomaster/assets/division-roles-original.pdf` | The team's own description of member roles |
| `skills/dku-robomaster/references/bundled-library.json` | Catalog with path, source, size and SHA-256 of each document |
| `skills/dku-robomaster/references/` | Markdown guides on team background and engineering methods |
| `skills/dku-robomaster/scripts/pdf_catalog.py` | Command-line tool that lists and finds documents by name and metadata |
| [`install.py`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/main/install.py) | Installer for Codex, Claude Code or a chosen folder |
| `tools/verify_bundle.py` | Integrity check for the bundle |
| [`AGENTS.md`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/main/AGENTS.md) | Instructions for assistants that open the repository directly |
| [`NOTICE.md`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/main/NOTICE.md) | Rights and permitted use of the third-party files |

## Good to know

- The PDF copies were collected on 2026-10-30 and the spreadsheet was added on 2026-11-18. Later rule changes are not included; the README says to check official announcements and errata before relying on a rule.
- 2026 and 2027 files sit side by side, and one 2027 University Championship (RMUC) manual in English is stored in the `2026/` subfolder. Confirm the season from the file name and the document itself.
- The catalog tool searches only file names and metadata, not document text. The assistant must open the original file, so answers depend on how well the client reads PDFs and spreadsheets.
- The README is in Chinese and names only one manual as English. It does not state the language of the other documents.
- Team background and role documents describe Duke Kunshan University. Another team would need to replace them with its own.
- Lectures, CAD, videos, purchasing data and changing team records are not bundled. The official wiki, forum and a team resource site are only linked.
- The first install stops if a folder with the same name already exists; use `--replace` to update.
- No license is stated on GitHub. Read `NOTICE.md` for rights in the third-party files before redistributing them.
- The README gives no example answers or accuracy tests for the skill.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
