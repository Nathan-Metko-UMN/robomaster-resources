# Code tour: DKU RoboMaster skill: rule-document library for AI assistants (Duke Kunshan, 2027)

<!-- source: https://github.com/dku-robomaster/darkuro-robomaster-skill -->
<!-- section: tools/other -->
<!-- about: Duke Kunshan University's skill for Codex or Claude Code, with 2026 and 2027 RoboMaster rule PDFs, a Q&A spreadsheet, a file finder, an installer and an integrity checker. -->

A skill for Codex or Claude Code that points the assistant to bundled original RoboMaster PDFs and one Q&A spreadsheet. It runs on a PC with Python 3.9+ and uses only the standard library. No robot code. The installer, catalogue tool and integrity checker are all complete scripts.

[Repository](https://github.com/dku-robomaster/darkuro-robomaster-skill) · DKU RoboMaster (Duke Kunshan University) · 2027 · license: not stated · commit `ab6ebed` of 2026-11-19 · [README notes](../repos/dku-robomaster-darkuro-robomaster-skill.md)

## How it runs

1. `install.py`: `main()` reads `--app` (`codex` by default, or `claude`), `--destination` and `--replace`. The parent folder is `~/.agents/skills` or `~/.claude/skills`; `--destination` overrides both.
2. `install.py`: `install()` stops if the destination overlaps the repository skill, is a symbolic link, or already exists without `--replace`.
3. `tools/verify_bundle.py`: `verify()` rejects symlinks, `.txt` files and old text-snapshot folders, then checks the skill name and the relative links in `SKILL.md`.
4. `tools/verify_bundle.py`: for each entry in `bundled-library.json`, `verify()` checks the PDF header or XLSX structure, the size and the SHA-256. The PDF and XLSX files in `assets` must match the catalogue exactly.
5. `install.py`: the skill is copied to a temporary folder and verified again. With `--replace`, the old copy moves to a timestamped folder in `skill-backups`, then the new copy takes its place.
6. `skills/dku-robomaster/SKILL.md`: after a new conversation or a skill-list refresh, the user invokes `dku-robomaster` and the assistant starts from this file. Its text was not shown for this tour.
7. `skills/dku-robomaster/scripts/pdf_catalog.py`: `load()` reads the `rules` and `core_documents` lists, checks that each file exists inside the skill folder, and takes season and version from the document name by regular expression.
8. `skills/dku-robomaster/scripts/pdf_catalog.py`: `list` or `find` prints JSON with `file_path`, `file_type`, season, version, size and hash. The newest season in a document name comes first.
9. `skills/dku-robomaster/scripts/pdf_catalog.py`: the `next_step` field tells the assistant to open `file_path` with a PDF or spreadsheet reader. The script never reads document text.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/README.md) | Contents, install commands, example prompt, and update and maintenance steps, in Chinese |
| [`skills/dku-robomaster/SKILL.md`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/skills/dku-robomaster/SKILL.md) | Entry instructions for the assistant (text not shown here) |
| [`skills/dku-robomaster/references/bundled-library.json`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/skills/dku-robomaster/references/bundled-library.json) | Catalogue read by both scripts: name, path, size and SHA-256 of each document |
| [`skills/dku-robomaster/scripts/pdf_catalog.py`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/skills/dku-robomaster/scripts/pdf_catalog.py) | `list` and `find` commands that locate documents by name and path |
| [`skills/dku-robomaster/assets/`](https://github.com/dku-robomaster/darkuro-robomaster-skill/tree/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/skills/dku-robomaster/assets) | Original documents: 19 rule PDFs and the 2027 Q&A spreadsheet in `rules-originals/`, plus `division-roles-original.pdf` |
| [`skills/dku-robomaster/references/`](https://github.com/dku-robomaster/darkuro-robomaster-skill/tree/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/skills/dku-robomaster/references) | Markdown guides: `team-context.md`, `division-roles.md`, `engineering-workflows.md`, `knowledge-sources.md`, `bundled-library.md` (text not shown here) |
| [`skills/dku-robomaster/agents/openai.yaml`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/skills/dku-robomaster/agents/openai.yaml) | Display name, short description and default prompt, all in Chinese |
| [`install.py`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/install.py) | Local installer with verification, backup and restore if the final move fails |
| [`tools/verify_bundle.py`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/tools/verify_bundle.py) | `verify()`: integrity and layout check, used by the installer or run alone |
| Install.command and Install.bat | Double-click installers for macOS and Windows; the README says they install for Codex |
| [`AGENTS.md`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/AGENTS.md) | Root guide for assistants that open the repository directly (text not shown here) |
| [`NOTICE.md`](https://github.com/dku-robomaster/darkuro-robomaster-skill/blob/ab6ebed12c54fda296ad1dc8a79ac0e9c2ee7a63/NOTICE.md) | Rights and permission scope of the third-party files, according to the README (text not shown here) |

## To run it on your robot

- Team content: replace `team-context.md` and `division-roles.md` in `references/`, and `assets/division-roles-original.pdf`. By name and README description, these hold the DKU team background and roles.
- Skill name: `dku-robomaster` is hard-coded in `install.py`, in `tools/verify_bundle.py` (`DEFAULT_SKILL` and the `name:` check) and in `default_prompt` in `agents/openai.yaml`. Change the folder and `SKILL.md` to match.
- Documents: for each added, removed or replaced PDF or XLSX, update `original`, `name`, `size_bytes` and `sha256` in `references/bundled-library.json`, or `verify()` fails.
- Catalogue lists: keep at least one entry in both `rules` and `core_documents` in `bundled-library.json`. `verify()` fails if either list is empty.
- Language: rewrite `display_name`, `short_description` and `default_prompt` in `agents/openai.yaml` in English. They are in Chinese.
- Other assistants: pass their skills folder with `--destination` to `install.py`, or add a choice to `--app`. Only `codex` and `claude` are built in.
- Other file types: `verify()` in `tools/verify_bundle.py` accepts only `.pdf` and `.xlsx` as catalogue entries and rejects any `.txt` file in the skill.

## Worth reusing

- `scripts/pdf_catalog.py`: small document finder with JSON output. Needs only the standard library and a catalogue in the format of `bundled-library.json`.
- `verify()` in `tools/verify_bundle.py`: size, SHA-256, PDF header and XLSX structure checks for a document library. Remove the `SKILL.md` checks to use it elsewhere.
- `install()` in `install.py`: staged copy, second check, timestamped backup and restore on a failed move. Depends on `verify()` and `DEFAULT_SKILL`.
- The package layout: one `SKILL.md`, short reference guides, a JSON catalogue and untouched original files. A usable pattern for another team's assistant skill.

## Watch out

- `find` matches only file names and paths, and every search term must match. It cannot search inside a rule book. The README examples use Chinese search words.
- One 2027 RMUC English manual is stored in a `2026/` subfolder, according to the README. Because `find` also searches paths, a search for 2026 can return it. Check the year in the document itself.
- The bundled rules can be out of date. The README dates the PDF copies 2026-10-30 and the spreadsheet 2026-11-18, and says to check official announcements before answering on current rules.
- `find` returns 8 results by default and `list` returns 30, with a maximum of 100. Compare `total_matches` with the number of results shown.
- The SHA-256 values come from the catalogue in the same repository. They detect damaged or mismatched files but do not prove that a file is the official one.
- Each `--replace` keeps the full old copy in `skill-backups`, and the installer never deletes old ones. The README gives the package size as about 97 MiB.
- The index lists the license as not stated. The README refers to `NOTICE.md` for rights in the third-party files. Read it before you copy or share the PDFs.
- `verify()` only compiles the skill scripts to check syntax. It does not run them. The `text_files` value of 0 in its output is a fixed number, not a count.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
