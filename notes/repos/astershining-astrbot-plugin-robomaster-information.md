# astrbot_plugin_Robomaster_Information: RoboMaster forum to QQ news bot (AstrBot plugin)

<!-- source: https://github.com/asterShining/astrbot_plugin_Robomaster_Information -->
<!-- section: tools/other -->
<!-- about: AstrBot plugin in Python that checks the official RoboMaster forum about every 10 minutes and posts AI summaries and key links of new articles to QQ chats over OneBot v11. -->

Python plugin for the AstrBot chat bot. It polls the article page of the official RoboMaster forum, summarizes each new article with the language model set in AstrBot, and posts the summary and key links to QQ chats. By GitHub user asterShining, team not stated. It is not robot code.

[Repository](https://github.com/asterShining/astrbot_plugin_Robomaster_Information) · Python · license: AGPL-3.0 · last change 2026-06-09

## What you need

- AstrBot, installed and running, with its WebUI (version not stated in the README)
- A QQ connection over OneBot v11, for example NapCat/aiocqhttp
- A language model configured in AstrBot for the summaries
- Python library `httpx`
- Network access to `https://bbs.robomaster.com/article`

## Build and run

1. Install the plugin or place its folder in the AstrBot plugin directory.
2. In the plugin folder run `pip install -r requirements.txt`, then reload the plugin in the AstrBot WebUI.
3. Send `/rm whoami` in a QQ private chat or the target group and copy the returned `sender_id`.
4. In the WebUI plugin settings, put that ID in `admin_qq_ids`. Admin commands such as `/rm fetch` and `/rm check` depend on it.
5. Set targets: group numbers in `push_group_ids`, private QQ numbers in `push_user_ids`, or send `/rm subscribe` in the target chat.
6. Test with `/rm fetch` (newest qualifying article) or `/rm fetch 2` (second newest). These do not mark the article as already sent.
7. Send `/rm status` to see the last check time, target counts and number of recorded article IDs. Send `/rm check` to force a check.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/asterShining/astrbot_plugin_Robomaster_Information/blob/master/README.md) | Setup, command list, all settings and a troubleshooting section, in Chinese |
| [`rm_bbs_service.py`](https://github.com/asterShining/astrbot_plugin_Robomaster_Information/blob/master/rm_bbs_service.py) | Forum parsing logic; the file to edit if the forum page layout changes |
| [`main.py`](https://github.com/asterShining/astrbot_plugin_Robomaster_Information/blob/master/main.py) | Main plugin source file, by its name the entry point |
| [`_conf_schema.json`](https://github.com/asterShining/astrbot_plugin_Robomaster_Information/blob/master/_conf_schema.json) | Definition of the settings shown in the AstrBot WebUI |
| [`subscription_store.py`](https://github.com/asterShining/astrbot_plugin_Robomaster_Information/blob/master/subscription_store.py) | By its name, storage of chat subscriptions |
| [`command_utils.py`](https://github.com/asterShining/astrbot_plugin_Robomaster_Information/blob/master/command_utils.py) | By its name, helper functions for the `/rm` commands |
| [`tests/`](https://github.com/asterShining/astrbot_plugin_Robomaster_Information/tree/master/tests) | Tests; contents not described in the README |
| [`CHANGELOG.md`](https://github.com/asterShining/astrbot_plugin_Robomaster_Information/blob/master/CHANGELOG.md) | Version history |
| [`requirements.txt`](https://github.com/asterShining/astrbot_plugin_Robomaster_Information/blob/master/requirements.txt) | Python dependencies |

## Good to know

- Only QQ through OneBot v11 is supported. A team on Discord or Slack would have to write its own message delivery.
- The forum offers the plugin no webhook, so it polls: every 600 s by default plus 30 s of random jitter, with a 60 s minimum. The author advises staying at 600 s or more to avoid loading the forum or triggering its access controls.
- The first run only records the current articles as a baseline and sends nothing. Later checks compare the first 15 articles by ID (`monitor_article_count`), which also catches older-dated posts released late after review.
- Pinned articles and articles under 50 characters (`min_content_chars`) are not pushed. With no push target set, new articles stay pending until one is added.
- Up to 8000 characters of an article go to the model (`content_limit_chars`). If the summary fails, the plugin sends a text excerpt instead.
- Each message shows up to 5 key links by default (`max_key_links`): GitHub, Gitee or GitLab repositories, file downloads, cloud drives, documents and videos.
- It reads article data embedded in the forum's Nuxt HTML, so a site redesign can break it. A JSON API address can be set in `api_url`; HTML parsing is then the fallback.
- The README does not mention English output or a summary language setting. Its sample message is in Chinese.
- License is AGPL-3.0. The repository was created 2026-05-31 and last changed 2026-06-09, so it had about 10 days of activity.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
