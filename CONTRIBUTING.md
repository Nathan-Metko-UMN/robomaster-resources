# Contributing

Pages are built from the JSON files in `data/entries/`. Edit the data, not the pages.

1. Add a JSON file under `data/entries/<section>/`, or edit an existing one.
2. Run `python tools/build.py` to rebuild the pages.
3. Open a pull request.

## Entry format

| Field | Required | Example |
|---|---|---|
| `title` | yes | `Supercapacitor controller, hardware and firmware` |
| `url` | yes | `https://bbs.robomaster.com/article/1889985` |
| `cat` | yes | `electrical/supercapacitors` (full list in `data/taxonomy.json`) |
| `kind` | yes | `code`, `cad`, `hardware`, `pdf`, `article`, `video`, `rules`, ... |
| `desc` | yes | One or two plain sentences, 240 characters at most |
| `lang` | yes | `zh`, `en`, `both` or `other` |
| `orig` | no | Original Chinese title |
| `team`, `season` | no | `WDR (Hefei University of Technology)`, `2026` |
| `license`, `access` | no | `CC BY-NC-SA 4.0`, `login needed` |
| `files` | no | `[{"name": "Report.pdf", "url": "https://..."}]` |
| `star` | no | `true` for the best few in a section |

## Translations

Translate a full document only if its license allows it (MIT, GPL, CC BY, CC BY-SA, CC BY-NC-SA and similar). Name the authors, link the source and keep the same license. For anything else, write a short summary in your own words and link to the original.
