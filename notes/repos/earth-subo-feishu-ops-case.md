# Singularity Blueprint: Feishu (Lark) team operations case study, season 2027

<!-- source: https://github.com/EARTH-subo/feishu-ops-case -->
<!-- section: team-admin/project-management -->
<!-- about: Case study, without code, of a 16-person RoboMaster team running tasks, proposals, BOM stock and sponsor contracts in Feishu (Lark) with forms, automations, bots and a Flask dashboard. -->

Write-up of how the 16-person Singularity Blueprint team (Liaoning Technical University) runs tasks, proposals, BOM stock, purchasing and sponsor contracts in Feishu (Lark). Documents and screenshots only, no code. The task system is described as running with few real tasks; the purchasing bot is not live.

[Repository](https://github.com/EARTH-subo/feishu-ops-case) · Singularity Blueprint (Liaoning Technical University) · 2027 · license: not stated · last change 2026-11-03

## What you need

- Feishu (Lark) with multi-dimensional tables, forms, automations and chat bots
- Flask for the lab dashboard (port 5010 in their setup)
- GitHub data for the dashboard's contribution ranking
- Windows for their process launcher (code not in the repository)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/EARTH-subo/feishu-ops-case/blob/main/README.md) | Summary in Chinese: five-layer structure, key numbers, stated limits, future plan, and folder outline of the unpublished code |
| [`docs/`](https://github.com/EARTH-subo/feishu-ops-case/tree/main/docs) | Markdown source of the case study, in Chinese |
| [`assets/`](https://github.com/EARTH-subo/feishu-ops-case/tree/main/assets) | Folder for images; contents not listed individually |
| PDF in the top folder (Chinese file name) | 5-page case study: architecture and flow diagrams, Feishu screenshots, evidence table, manufacturing transfer table, future plans |

## Good to know

- No source code is included. The README outlines modules for BOM stock, purchasing, sponsor contracts, the dashboard and a Windows launcher, but says code and keys are kept out of the repository.
- Tasks and proposals share one table, separated by a record type field. It has 10 fields, 2 forms and 6 automations: group post, private message to the assignee, completion notice, daily reminder, proposal submitted, and review result.
- Task cards in chat have buttons to mark a task complete and to approve or reject. Three bots cover BOM stock, purchasing and sponsor contracts.
- Usage evidence is small: as of 2026-10-29 the table held 17 records including test data, with fewer than 10 real tasks. The author does not claim frequent use.
- A review countdown uses 2 more tables (11 and 7 fields) and one automation that runs daily at 12:30. The vehicle progress table is still unfinished.
- The Flask dashboard is meant for a lab screen. It combines task table records with a GitHub contribution ranking through `/api/feishu` and `/api/github`.
- Not built from scratch: reminders and dashboard adapt a RoboMaster BBS article (https://bbs.robomaster.com/article/1884257?source=4, CC BY-NC-SA 4.0). The BOM bot adapts an open-source project the README does not name.
- The README gives no setup steps, table templates or library versions. A team would have to rebuild the tables, automations and bots from the description. No license is stated for this repository.
- Turning tasks, shortages, reviews and contracts into tickets handled by an AI agent is a future plan only. The manufacturing use is also a thought exercise, not a customer project.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
