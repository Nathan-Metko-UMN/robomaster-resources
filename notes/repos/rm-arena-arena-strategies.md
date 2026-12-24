# Arena-Strategies: Python strategy library for the Arena-1 match simulator, seasons 2026-2027

<!-- source: https://github.com/RM-Arena/Arena-Strategies -->
<!-- section: autonomy/decision -->
<!-- about: Python team strategies for simulated RMUC 2026 and 2027 matches in Arena-1, many credited to AI models, with a publishing tool and one benchmark record. -->

Distribution repository for whole-team match strategies that run in the Arena-1 simulator under RMUC 2026 or RMUC 2027 rules. Many are credited to AI models such as Claude Opus 5.5 and GPT-6.1-Sol-Max. Arena-1 clients download updates from it automatically. It contains no code for real robots.

[Repository](https://github.com/RM-Arena/Arena-Strategies) · Python · 2027 · license: Non-commercial learning license (same as Arena-1) · last change 2026-10-29

## What you need

- Arena-1 v0.7.0-beta.1 or newer (separate repository, RM-Arena/Arena-1)
- Python 3.10+ to run publish.py locally, no third-party packages
- Git, only for people who submit strategies

## Build and run

1. To use the strategies: install Arena-1 v0.7.0-beta.1 or newer. It checks for updates after startup and every 15 minutes, or on demand from its strategy library page. Git and a GitHub login are not needed.
2. To add one: create `strategies/<season>/<vendor>/<name>/` with `manifest.json`, the strategy `.py` source, and optional `showcase.json` and `profile.json`. Season is `RMUC2026` or `RMUC2027` and must match `rules_profile`.
3. After any code change, regenerate the manifest with Arena-1's submission tool so the source hash and version are correct.
4. Run `git add` on new files, then preview the release with `python publish.py --tracked`. For a pull request, check with `python publish.py`.
5. Push or merge to `main`. GitHub Actions validates the source, builds the ZIP and `catalog.json`, and commits them. Clients get the update at their next check.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RM-Arena/Arena-Strategies/blob/main/README.md) | Usage, submission steps, file layout and update behavior, in Chinese |
| [`strategies/`](https://github.com/RM-Arena/Arena-Strategies/tree/main/strategies) | Published strategies by season, model vendor and name (695 files) |
| [`strategies/RMUC2027/GPT/GPT-6.1-Sol-Max-team/`](https://github.com/RM-Arena/Arena-Strategies/tree/main/strategies/RMUC2027/GPT/GPT-6.1-Sol-Max-team) | Source and tactics card of the GPT 2027 team strategy |
| [`benchmarks/gpt61_sol_max_2027.json`](https://github.com/RM-Arena/Arena-Strategies/blob/main/benchmarks/gpt61_sol_max_2027.json) | Full evaluation record for that strategy |
| [`strategies/ids.json`](https://github.com/RM-Arena/Arena-Strategies/blob/main/strategies/ids.json) | Maps strategy folders to the IDs used by the client |
| [`publish.py`](https://github.com/RM-Arena/Arena-Strategies/blob/main/publish.py) | Standalone validation and publishing tool |
| [`library.json`](https://github.com/RM-Arena/Arena-Strategies/blob/main/library.json) | Minimum client version |
| [`catalog.json`](https://github.com/RM-Arena/Arena-Strategies/blob/main/catalog.json) | Generated release index read by the client |
| [`bundles/`](https://github.com/RM-Arena/Arena-Strategies/tree/main/bundles) | Generated strategy ZIP snapshots named by SHA-256 (4 files) |
| [`development/templates/`](https://github.com/RM-Arena/Arena-Strategies/tree/main/development/templates) | Two Claude adaptive strategy sources, one of them for 2027 |
| [`fixtures/`](https://github.com/RM-Arena/Arena-Strategies/tree/main/fixtures) | Original checkpoint inputs kept for regression tests (737 files) |
| [`.github/workflows/publish.yml`](https://github.com/RM-Arena/Arena-Strategies/blob/main/.github/workflows/publish.yml) | GitHub Actions publishing workflow |

## Good to know

- The GPT 2027 strategy fields models 2712, 305, 305, 2763 and 2772, including three serial-leg robots. The heavy robot anchors the base, infantry hold the outpost and pass, and mobile infantry flank by the end ramp and outside the highway.
- Its version `c74822a475af24c3` won 15 of 16 fixed-seed simulated matches of 420 s with sides swapped and the same lineup on both teams. There were no strategy errors, and p99 decision time was at most 14.6 ms.
- On the installed 0.7.2-beta.3 client the same strategy went 1-1. The authors call all these results development checks, not independent win rates.
- The README does not document the strategy API or how to write strategy logic. Look in the Arena-1 repository and existing `strategy.py` files.
- New strategies get the ID `<folder>_<year>`, so do not rename a folder after release. For strategies listed in `strategies/ids.json`, update the path there when moving them.
- An online strategy replaces the built-in one with the same ID. Strategies uploaded by the user stay separate. If a download or check fails, the client keeps its cached and built-in versions.
- If a strategy needs new SDK, rules or engine features, raise `min_client_version` in `library.json`. Older clients keep their existing strategies and prompt for an upgrade.
- The license is a non-commercial learning license carried over from Arena-1. Read `LICENSE` before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
