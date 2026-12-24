# RoboMaster event assistant: AstrBot chat plugin by CUBOT, season 2026

<!-- source: https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant -->
<!-- section: tools/team-software -->
<!-- about: AstrBot plugin by CUBOT that searches RoboMaster rule PDFs, answers match questions, indexes forum posts and pushes alerts to QQ and Feishu chats. -->

A Python plugin for the AstrBot chat bot by team CUBOT. In QQ and Feishu group chats it searches rule manual PDFs, answers schedule and score questions, indexes RoboMaster forum open-source posts, and pushes official notices and match alerts. It is chat software only and contains no robot code.

[Repository](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant) · Python · CUBOT (China University of Mining and Technology) · 2026 · license: Apache-2.0 · last change 2026-05-14

## What you need

- AstrBot 4.16 or later
- Python, in the same environment that runs AstrBot
- A chat platform: QQ via OneBot, the official QQ interface, or Feishu
- Packages in `requirements.txt`
- Rule manual PDFs with a text layer, downloadable over HTTPS or copied in by hand
- Optional: an LLM provider set up in AstrBot for summaries, query parsing and short explanations
- Optional: Playwright and Chromium for match images or browser-mode forum fetching
- Optional: forum login cookies in `cookies.json`

## Build and run

1. Install the plugin in a working AstrBot. The README gives no install steps for the plugin itself, so follow AstrBot's own plugin instructions.
2. Load a manual: as AstrBot admin, send the Chinese "update rule manual" command followed by one HTTPS PDF link. The plugin downloads the file and rebuilds the index. Send one command per manual.
3. For PDFs copied in by hand, use `data/plugin_data/astrbot_plugin_robomaster_assistant/manuals`, then send the "rebuild rule manual index" command.
4. Index the forum: turn on forum monitoring on the config page, or send the admin forum check command. The first monitored run only fills the database and pushes nothing.
5. Get alerts: as admin, send the separate subscribe commands for notices, matches and forum posts in the target chat, turn on each monitor on the config page, then reload the plugin.
6. Optional, for images or browser mode: in AstrBot's Python environment run `pip install playwright`, then `python -m playwright install chromium`. On Linux, add `--with-deps` if Chromium fails to start.
7. Test with the match query command for today's schedule. Admins can also send the monitor status command and the immediate notice and match check commands.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/blob/main/README.md) | Full user guide in Chinese: commands, settings, Playwright setup and troubleshooting |
| [`main.py`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/blob/main/main.py) | Main plugin file at the top level |
| [`_conf_schema.json`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/blob/main/_conf_schema.json) | Definitions of the settings shown on the AstrBot config page |
| [`requirements.txt`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/blob/main/requirements.txt) | Default Python dependencies; Playwright is not included |
| [`manual/`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/tree/main/manual) | Rule manual feature |
| [`match/`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/tree/main/match) | Match query and monitoring feature |
| [`forum/`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/tree/main/forum) | Forum open-source post feature |
| [`announcement/`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/tree/main/announcement) | Official notice feature |
| [`notifications/`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/tree/main/notifications) | Push notification code |
| [`core/`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/tree/main/core) | Core code; contents not described in the README |
| [`tools/`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/tree/main/tools) | Tools folder; the README says the plugin registers LLM tools with AstrBot |
| [`CHANGELOG.md`](https://github.com/CUBOT-robomaster/astrbot_plugin_robomaster_assistant/blob/main/CHANGELOG.md) | Version history |

## Good to know

- Commands and config labels in the README are Chinese, and no English interface is mentioned. An English-speaking team should expect to translate commands, replies and possibly the LLM prompts.
- Match data defaults to `auto`: the public API at `https://schedule.scutbot.cn` first, then the official RoboMaster `live_json` feed. Votes, replays and head-to-head history are not available from the official feed.
- Manual search reads only selectable PDF text. There is no OCR, so scanned manuals may not be searchable. If an update fails, the old manual and index are kept.
- Manual search falls back to local retrieval when no model is available. Embedding search is optional; its first cache build is slower and adds model cost.
- Forum summaries process up to 10 posts per run by default, at about 2k to 5k tokens each. The README estimates 20k to 50k tokens for the first build. With no summary model set, only the original text and basic information are saved.
- Forum fetching uses plain HTTP by default and may need cookies or browser mode if login, anti-bot checks or page rendering block it. Outside tools can supply posts as JSONL files with at least `title` and `url`.
- Default check intervals are 60 s for notices, 30 s for matches and 300 s for the forum. Notices and match events can also be posted to external webhooks.
- Match images are experimental and off by default. They use Playwright's own Chromium and ignore the custom Chromium path, which applies only to forum fetching. Without Playwright, replies stay as text.
- Apache-2.0 license. Created 2026-04-25, last changed 2026-05-14. Better Feishu interaction is still on the to-do list. The README credits RMAnnounce, rm-monitor and robomaster-monitor as references.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
