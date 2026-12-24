# RM_rule_reader: question answering over RoboMaster rule manual PDFs (team not stated)

<!-- source: https://github.com/marble703/RM_rule_reader -->
<!-- section: tools/other -->
<!-- about: Python tool that indexes RoboMaster rule manual PDFs and answers questions with page references, using ChromaDB, BM25 and the OpenAI API. -->

Python command-line tool that indexes RoboMaster rule manual PDFs (text, tables, images) and answers questions with page and section references. It is desk software, not robot code. Published by GitHub user marble703; all scripts named in the README are present.

[Repository](https://github.com/marble703/RM_rule_reader) · Python · license: not stated · last change 2026-03-02

## What you need

- Python 3 (exact version not stated)
- Packages in `requirements.txt`; the index uses ChromaDB and BM25
- OpenAI API key; `OPENAI_BASE_URL` is an optional setting for a proxy
- OpenAI models: `text-embedding-3-small` for indexing, `gpt-4o` for answers (defaults)
- Your own rule manual PDFs; none are in the repository

## Build and run

1. Install packages: `pip install -r requirements.txt`
2. Copy the key template with `cp .env.example .env`, then set `OPENAI_API_KEY` in `.env`. Set `OPENAI_BASE_URL` only if you use a proxy.
3. Create `data/pdfs/` if it is missing and put the rule manual PDFs in it.
4. Build the index once: `python3 build_index.py`. It parses, chunks, embeds, and writes the ChromaDB and BM25 indexes.
5. Ask questions interactively with `python3 query.py`, or pass one question as an argument: `python3 query.py <question>`.
6. Check or sync the index: `python3 manage_index.py status` lists contents; `python3 manage_index.py sync` matches it to `data/pdfs/`.
7. Change single files with `python3 manage_index.py add <pdf>`, `update <pdf>` or `remove <part of file name>`. Use `rebuild` for a full rebuild.
8. From Python, `from query import search` returns matching passages only; `from query import query` also returns a written answer and its sources.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/marble703/RM_rule_reader/blob/main/README.md) | Setup, commands, settings and cost table (Chinese) |
| [`config.py`](https://github.com/marble703/RM_rule_reader/blob/main/config.py) | Model names, chunk size, overlap and number of results |
| [`parse_pdf.py`](https://github.com/marble703/RM_rule_reader/blob/main/parse_pdf.py) | Extracts text, tables and images from PDFs |
| [`build_index.py`](https://github.com/marble703/RM_rule_reader/blob/main/build_index.py) | Chunking, embedding, and ChromaDB and BM25 index creation |
| [`retriever.py`](https://github.com/marble703/RM_rule_reader/blob/main/retriever.py) | Hybrid search: vector plus BM25, merged with reciprocal rank fusion (RRF) |
| [`query.py`](https://github.com/marble703/RM_rule_reader/blob/main/query.py) | Command-line questions, plus `search` and `query` functions |
| [`manage_index.py`](https://github.com/marble703/RM_rule_reader/blob/main/manage_index.py) | Add, remove, update, sync or rebuild indexed PDFs |
| [`test_local.py`](https://github.com/marble703/RM_rule_reader/blob/main/test_local.py) | Local test that needs no API key |
| [`.env.example`](https://github.com/marble703/RM_rule_reader/blob/main/.env.example) | Template for the API key and optional proxy address |

## Good to know

- Vector search is combined with BM25 keyword search. The README names exact number lookup and understanding of rule clauses as the goals.
- Defaults in `config.py`: chunks of 500 tokens with 100 tokens of overlap, and 5 chunks returned per search.
- README cost estimates: about 0.05 yuan to index 3 PDFs (about 400 pages), 0.07 yuan per `gpt-4o` query and 0.004 yuan per `gpt-4o-mini` query. The sample build shows about 1400 chunks and $0.007.
- `search` avoids chat model cost and can be wrapped as a tool for another language model; the README includes an example wrapper.
- `remove` matches partial file names, so a version string such as `V1.0.0` removes every document whose name contains it.
- No answer accuracy figures are given. Check answers against the cited page before relying on them.
- The README examples use Chinese questions. It does not say how well English questions or English manuals work.
- No license is stated, so reuse terms are unknown. Ask the author before redistributing or building on the code.
- The repository was created and last changed on 2026-03-02 and has 0 stars. The README does not name a team or say which season's manuals were used.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
