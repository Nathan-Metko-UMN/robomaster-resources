# DJI-database: archive of official RoboMaster documents, 2024-2027, by SUT-DTS

<!-- source: https://github.com/SUT-DTS/DJI-database -->
<!-- section: rules/rmuc -->
<!-- about: Team SUT-DTS archive of official RoboMaster rules, protocols, review documents, referee system files, manuals and CAD for 2024-2027, with an English index and a 2027 rule Q&A. -->

A document archive, not robot code. Team SUT-DTS collected official RoboMaster rules, protocols, technical review documents, referee system files, product manuals and CAD for the 2024 to 2027 seasons, in Chinese and English versions. It also holds a 2027 rule Q&A archive.

[Repository](https://github.com/SUT-DTS/DJI-database) · HTML · SUT-DTS · 2027 · license: not stated · last change 2026-12-17

## What you need

- Git, to clone the archive and pull updates
- Visual Studio Code (optional), for the supplied Q&A search workspace
- A CAD program that opens STEP files, for the 3D models

## Build and run

1. Read the section `English Directory Index` in `README.md`. It links to every main folder, whose names are in Chinese.
2. Clone with `git clone https://github.com/SUT-DTS/DJI-database`, or open single files on GitHub.
3. Run `git pull --ff-only` later to get new Q&A entries and other changes.
4. To search the rule Q&A, open the `.code-workspace` file from the top level in Visual Studio Code. A search guide is in the Q&A folder.
5. Download the three large event engine tutorial archives (474 to 778 MiB each) from the GitHub release `v1.0.0-assets`.
6. For the five other files above 100 MiB, use the official download links in the `README.md` table.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SUT-DTS/DJI-database/blob/main/README.md) | Directory index in Chinese and English, plus links to the large files |
| [`HANDOVER.md`](https://github.com/SUT-DTS/DJI-database/blob/main/HANDOVER.md) | Maintainer notes: what belongs in each folder, Q&A sync, test results, open tasks |
| Competition rules folder (Chinese name) | RMUC and RMUL rules and communication protocols for 2024-2027 (the protocols cover custom UI and robot interaction), RMUA rules for 2025 and 2026, building specifications for 2024 and 2025 |
| Technical review folder (Chinese name) | 2024-2027 review documents: season plan, mid-term review, complete-form review, rule and referee tests |
| Competition products folder (Chinese name) | Referee system modules and FAQ, student edition of the event engine, robot kits, motors, ESCs, RM Assistant |
| Training folder (Chinese name) | Official competition guide, open-source materials, index of courses and salons |
| Rule Q&A folder (Chinese name) | 2027 rule questions, one Markdown file each, with an index by category |
| Unofficial materials folder (Chinese name) | Team and community material, including practice question banks for the 2027 tests |
| Language versions and references file (Chinese name, .md) | Notes on language versions and the source references |
| Download list and check report (Chinese name, .md) | Download statistics and a summary of external links |
| [`scripts/`](https://github.com/SUT-DTS/DJI-database/tree/main/scripts) | Scripts; the README does not describe them |

## Good to know

- The README says both Chinese and English versions are archived, but it does not list which documents have an English version. Check the language versions file or the folder itself.
- The Q&A entries keep their original text, so expect Chinese. A GitHub Actions job is set to sync them every hour at minute 17 and commit verified changes.
- Some Q&A attachments are no longer available. The README says the sync reports list them.
- There are no 2027 RMUA rules in the archive, and no 2024 RMUA rules are listed.
- Product files cover the M3508, GM6020 and M2006 motors, the C610, C615 and C620 ESCs, the Type C development board, and discontinued parts such as the Manifold 2G.
- Five files are only linked, not stored: STEP models of the AI Robot 2019, AI Robot 2020 and 2020 self-assembled Type A robot, the 2023 drone kit PDF, and a font package. They fail if the official links go down.
- This is a copy made by a team. Check the official RoboMaster site for the current rule version before you make a design decision.
- No license is stated. The documents come from the official RoboMaster websites.
- The repository was created on 2026-12-09 and last changed on 2026-12-17, so it has a short maintenance history.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
