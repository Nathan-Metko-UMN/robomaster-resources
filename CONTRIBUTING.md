# Contributing

The pages are built from the JSON files in `data/`. Edit the data, not the pages.

1. Find the topic file, for example `data/entries/electrical/supercapacitors.json`, and add or change an entry.
2. Run `python tools/build.py` (Python 3.12 or newer, no packages needed).
3. Open a pull request with the data and the rebuilt pages.

## Entry format

| Field | Required | Example |
|---|---|---|
| `id` | yes | any new 8 characters, for example `a1b2c3d4` |
| `title` | yes | `RM2024 supercapacitor controller, hardware and firmware` |
| `url` | yes | `https://bbs.robomaster.com/article/1889985` |
| `cat` | yes | `electrical/supercapacitors` (full list in `data/taxonomy.json`) |
| `kind` | yes | `code`, `cad`, `hardware`, `pdf`, `report`, `article`, `video`, `rules`, `tool`, ... |
| `desc` | yes | One to three plain sentences, 260 characters at most |
| `lang` | yes | `zh`, `en`, `both` or `other` |
| `also` | no | Up to 3 more topics that should show the entry |
| `team`, `season` | no | `WDR (Hefei University of Technology, Xuancheng)`, `2026` |
| `license`, `access` | no | `CC BY-NC-SA 4.0`, `login may be needed` |
| `files` | no | `[{"name": "Report.pdf", "url": "https://..."}]` |
| `best`, `minor` | no | `true` for the best few of a topic, or for small and older items |
| `orig` | no | Original Chinese title |

`data/topics.json` holds the introduction, the first links, the groups and the Chinese search terms of every topic page.

## Translations

Translate a full document only if its license allows it (MIT, GPL, CC BY, CC BY-SA, CC BY-NC-SA and similar). Name the authors, link the source and keep the license. For anything else, write short notes in your own words and link the original.
