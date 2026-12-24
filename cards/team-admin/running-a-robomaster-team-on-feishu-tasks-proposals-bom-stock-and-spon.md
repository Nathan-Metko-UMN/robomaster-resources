# Running a RoboMaster team on Feishu: tasks, proposals, BOM stock and sponsor contracts

<!-- source: https://github.com/EARTH-subo/feishu-ops-case -->
<!-- section: team-admin/project-management -->
<!-- about: Case study of a 16-person team running tasks, proposals, BOM stock and sponsor contracts through Feishu tables, bots and a dashboard. -->

A 5-page case study, written as a job-application portfolio piece, on a management system led by one member of the Singularity Blueprint (Qidian Lantu) team. It uses Feishu (Lark) tables, chat bots and a web dashboard, and adapts a RoboMaster BBS task system and an open-source BOM bot.

[Chinese PDF](https://raw.githubusercontent.com/EARTH-subo/feishu-ops-case/main/%E7%8E%8B%E7%AB%A3%E7%9F%B3_%E9%A3%9E%E4%B9%A6%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9F%E6%A1%88%E4%BE%8B.pdf) · [Repo](https://github.com/EARTH-subo/feishu-ops-case) · 5 pages · Qidian Lantu ("Singularity Blueprint"), Liaoning Technical University · 2027

## Key points

- Problem: 16 people in four technical areas, with no formal authority over them. Tasks lived in chat, stock in Excel and sponsor contracts in memory, so the captain relayed everything and parts were bought twice.
- Main design choice: add no new app. One Feishu table is the main data source, and forms, 6 automations, 3 bots and a dashboard connect to it, so members stay in the chat tool they already use.
- Task flow: a form creates a record, a card goes to the group and the assignee gets a private message. A button on the card marks it done by editing the record directly, with no outside service.
- Reminders for unfinished tasks go out daily at 09:00 to the assignee only, never the group, to avoid public pressure. Logs show them running on four straight days, 2 to 5 October.
- Technical proposals share the task table through two added fields, record type and review status. The captain approves or rejects on a card, but approval does not create a task, so half-formed ideas do not become schedule items.
- The BOM bot takes a file uploaded in chat, compares it with stock and returns a reduced BOM. It uses a 5-state session, AI name cleanup that falls back to local rules, and deletion by batch so mistakes can be undone.
- Bots connect through outbound WebSocket (lark-oapi), so no public callback address is needed. A Windows launcher restarts crashed bots and blocks duplicate instances, which would otherwise take each other's messages.
- The Flask dashboard on a lab screen shows task totals, to-do ranking, deadline countdowns and GitHub contributions. GitHub data is cached for 10 minutes to save API quota.
- Admitted limits: the 16 records include test data and real tasks are in single digits. The purchasing bot is coded but not live, bots start on demand without health checks or alerts, and permissions are only name lists.
- Advice from the review: get one flow (task assignment) working before copying the pattern to proposals, stock and contracts, and add fields to an existing table instead of making new tables.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Team problem, constraints and layered system overview |
| 2 | Task assignment and technical proposal flows, with table screenshot |
| 3 | BOM, purchasing and sponsor contract bots; dashboard, deployment and results |
| 4 | Transfer to manufacturing, lessons and weaknesses, future AI agent plan (not built) |
| 5 | Code folder structure and the RoboMaster BBS reference it builds on |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
