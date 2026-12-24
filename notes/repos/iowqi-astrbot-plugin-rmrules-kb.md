# astrbot_plugin_rmrules_kb: AstrBot rule-search chat plugin for RoboMaster 2027 manuals

<!-- source: https://github.com/iowqi/astrbot_plugin_rmrules_kb -->
<!-- section: tools/other -->
<!-- about: AstrBot chat plugin that searches six RoboMaster 2027 manuals by vector and keyword and gives matching rules to a language model; manuals and index are not included. -->

AstrBot chat plugin that finds clauses, tables and figure captions in six RoboMaster 2027 manuals and passes them to the language model, either automatically or through the `rmrules_search` tool. Filters by season and by RMUC or RMUL. Not robot code. By GitHub user iowqi, team not stated. README reports a working install.

[Repository](https://github.com/iowqi/astrbot_plugin_rmrules_kb) · Python · 2027 · license: not stated · last change 2026-12-23

## What you need

- AstrBot 4.30.5 (the version the author tested)
- Python packages in `requirements.txt`, including openai, numpy and Pillow; README says a standard AstrBot install already has them
- OpenAI-compatible embedding service; default Qwen3-Embedding-0.6B, 1024 dimensions, at `http://127.0.0.1:8080/v1`
- Optional paid vision model for figure captions; default `deepseek/deepseek-flash` with thinking on
- Rule manuals already converted by MinerU: `full.md`, optional `content_list.json`, and `images/`
- README commands are for Windows PowerShell

## Build and run

1. Copy the repository to `AstrBot/data/plugins/astrbot_plugin_rmrules_kb/`. The folder name must match `name` in `metadata.yaml`.
2. Put the MinerU output folders in `RMRules/` at the workspace root (the folder that holds `AstrBot/`), or set `source_dirs` in the plugin settings.
3. Set up an embedding provider in AstrBot and enter its ID as `embedding_provider_id` (default `local_qwen3_embedding`). For captions, also set `vision_provider_id`.
4. From the workspace root, run the plugin's `scripts/build_index.py` with `--astrbot-dir .\AstrBot --data-dir .\AstrBot\data\plugin_data\astrbot_plugin_rmrules_kb --source .\RMRules --vision-mode full`, using AstrBot's Python.
5. To avoid new vision calls, use `--vision-mode text`. To cap them in one run, use `--vision-mode full --max-new-captions 20`.
6. Restart AstrBot. A plugin hot reload is not enough for a newly added plugin folder.
7. Send `/rmkb status` in chat to check the index, embedding match and caption cache. `/rmkb search <question>` shows raw evidence with its source.
8. After adding manuals, an admin runs `/rmkb rebuild` (captions new images, costs money) or `/rmkb rebuild text` (cached captions only).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/iowqi/astrbot_plugin_rmrules_kb/blob/main/README.md) | Full documentation in Chinese: setup, settings, architecture, extension guide, troubleshooting |
| [`main.py`](https://github.com/iowqi/astrbot_plugin_rmrules_kb/blob/main/main.py) | AstrBot entry point: `rmrules_search` tool, automatic recall hook, `/rmkb` commands, answer-style prompt |
| [`_conf_schema.json`](https://github.com/iowqi/astrbot_plugin_rmrules_kb/blob/main/_conf_schema.json) | Plugin settings: providers, recall mode, result counts, thresholds |
| `rmrules_kb/parser.py` | Parses manuals into chapters, single-rule chunks, tables and figures |
| `rmrules_kb/retrieval.py` | Filters, BM25 keyword search, vector similarity, rank fusion and score adjustments |
| `rmrules_kb/query.py` | Detects season, RMUC or RMUL, manual type and rule numbers in a question; keyword lists to edit for English |
| `rmrules_kb/indexing.py` | Index build pipeline: parsing, captions, embeddings, atomic database write |
| `rmrules_kb/vision.py` | Caption prompt, vision model calls and caption cache |
| `rmrules_kb/formatting.py` | Tool JSON output and the evidence text given to the model |
| `scripts/build_index.py` | Offline full or text-only index build |
| `scripts/evaluate.py` | 24-question retrieval test |
| [`tests/`](https://github.com/iowqi/astrbot_plugin_rmrules_kb/tree/main/tests) | Unit and integration tests, plus `eval_queries.jsonl` |

## Good to know

- The top-level file list shows no manuals and no prebuilt index. You must supply the manuals, convert them with MinerU and build the index yourself.
- Search merges vector similarity (weight 1.0) and BM25 (weight 1.25) by reciprocal rank fusion with k=60. If the embedding model does not match the index, it falls back to keyword search only.
- Author's 24-question test: correct manual ranked first in 100% of cases and 100% keyword coverage in the top 5. The set was also used for tuning, so the README says it does not predict results on other questions.
- First full build: 749 text and 223 image chunks, 222 figures captioned, using 191,869 prompt and 173,044 completion tokens. README estimates 5 to 15 minutes for 200+ captions.
- Built around Chinese manuals and questions: keyword matching uses Chinese character pairs and Chinese term lists. English use is not described; expect to adapt `query.py` and the prompts, and to test retrieval.
- Answers are short and omit the source unless the user asks for it. This is only a prompt instruction, so a model may ignore it.
- One of the six manuals is a preview of rule changes, not an official rulebook. It is tagged `preview` and ranked slightly lower, but can still appear in broad questions about new-season changes.
- MinerU text recognition errors are left in, such as merged numbers in University Championship rules table 5-17 and garbled text in the protocol CRC appendix. Check key values against the original PDF.
- No license is stated. The repository was created and last changed on 2026-12-23 and has 0 stars, so there is no sign of outside use yet.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
