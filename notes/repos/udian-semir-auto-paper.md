# Auto_Paper: daily arXiv digest with AI summaries and RoboMaster relevance notes

<!-- source: https://github.com/Udian-Semir/Auto_Paper -->
<!-- section: tools/other -->
<!-- about: GitHub Actions job that posts up to 6 arXiv papers a day as Issues, with DeepSeek summaries in Chinese or English and notes on RoboMaster use. -->

A Python script and GitHub Actions job that picks up to 6 arXiv papers each day, has DeepSeek summarize them, and posts the result as a GitHub Issue. Each summary can include notes on use in auto-aim, radar station and sentry work. It is a reading aid, not robot code. The team is not stated.

[Repository](https://github.com/Udian-Semir/Auto_Paper) · Python · license: MIT · last change 2026-12-23

## What you need

- DeepSeek API key, stored as `DEEPSEEK_API_KEY`
- GitHub account with Actions enabled, for the automatic daily run
- Python with the packages in `requirements.txt`, for local runs (Python version not stated in the README)
- Optional: Semantic Scholar API key, stored as `S2_API_KEY`, for steadier access to the last fallback source

## Build and run

1. Automatic use: fork the repository to your own GitHub account.
2. In the fork, open Settings > Secrets and variables > Actions and add a repository secret named `DEEPSEEK_API_KEY`.
3. Under Settings > Actions > General > Workflow permissions, choose "Read and write permissions" so the job can create Issues.
4. In `config.yaml`, set `summary_language: "en"` for English summaries, then edit `queries`, `categories` and `application_context` to fit your team.
5. Open the Actions tab, select the daily paper workflow (defined in `.github/workflows/daily_paper.yml`) and click Run workflow to test it. After that it runs daily at 21:00 Beijing time.
6. Local use: run `pip install -r requirements.txt`, then set `DEEPSEEK_API_KEY` as an environment variable or in a `.env` file in the project root.
7. Run `python paper_agent.py`. The report is saved as `reports/YYYY-MM-DD.md` and the data as `data/YYYY-MM-DD.json`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Udian-Semir/Auto_Paper/blob/main/README.md) | Setup guide, topic list and sample Issue, in Chinese |
| [`config.yaml`](https://github.com/Udian-Semir/Auto_Paper/blob/main/config.yaml) | Search keywords, arXiv categories, paper limits, summary language and RoboMaster context text |
| [`paper_agent.py`](https://github.com/Udian-Semir/Auto_Paper/blob/main/paper_agent.py) | Main script |
| `.github/workflows/daily_paper.yml` | Scheduled GitHub Actions job |
| [`requirements.txt`](https://github.com/Udian-Semir/Auto_Paper/blob/main/requirements.txt) | Python dependencies |
| [`data/`](https://github.com/Udian-Semir/Auto_Paper/tree/main/data) | JSON backups of the collected papers |
| [`tests/`](https://github.com/Udian-Semir/Auto_Paper/tree/main/tests) | Tests; the README does not describe them |

## Good to know

- Sources are tried in order: arXiv RSS, then the arXiv API, then Semantic Scholar.
- Default topics include SLAM, visual and camera pose estimation, reinforcement learning, decision making, LLM agents, vision-language-action models, world models and optimization.
- The README's sample settings allow 4 papers per keyword and 6 per day. Selection favors strong title matches while keeping some spread across topics.
- RoboMaster notes cover links to auto-aim, links to radar station and sentry decisions, and obstacles to real use. Turn them off with `enable_application_analysis: false`.
- The README shows Chinese (`zh`) as the summary language and lists `en` as the English option. It does not say whether the fixed Issue headings also switch to English.
- Papers are arXiv preprints. The README warns that arXiv metadata cannot reliably prove conference acceptance, so the tool does not label papers as top-conference work.
- The README gives no DeepSeek cost per run and no check of summary accuracy. Read the original paper before relying on a summary.
- The README says MIT License, but GitHub shows no license and no license file appears in the top-level list. Confirm with the author before redistributing.
- This note is based on the README and file list only; the code was not read or run.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
