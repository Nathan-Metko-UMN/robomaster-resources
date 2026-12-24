# Arena-1: RMUC 2027 and 2026 match simulator for Python strategy agents (v0.8.0-beta.2)

<!-- source: https://github.com/RM-Arena/Arena-1 -->
<!-- section: autonomy/simulation -->
<!-- about: Beta desktop simulator of RMUC 2027 (5v5) and 2026 (6v6) matches for Python strategies, with first-person driving, replays, batch games and an RL environment. -->

Physics-based simulator of a RoboMaster University Championship match, run as a desktop app or from source. Python strategies control teams of robots, and a person can take over a ground robot in first person. Published by RM-Arena; still in beta.

[Repository](https://github.com/RM-Arena/Arena-1) · Python · 2027 · license: Source-available, non-commercial learning use only · last change 2026-10-29 · **[Code tour](../code-tours/rm-arena-arena-1.md)**

## What you need

- Desktop app: no build tools listed; supported operating systems not stated in the README
- From source: Python (version not stated in the README)
- uv (Python package manager)
- Node.js
- Bun
- Rust

## Build and run

1. Simplest route: download the desktop app from https://github.com/RM-Arena/Arena-1/releases, choose strategies and a lineup, then start a match.
2. From source: `git clone https://github.com/RM-Arena/Arena-1.git`, then `cd Arena-1`.
3. Install dependencies with `python scripts/project.py setup`.
4. Start it with `python scripts/project.py run`.
5. Press P while watching a match to take over a ground robot in first person.
6. Batch games: `uv run --locked python -m rmuc_arena run --games 8 --workers 2 --trusted-local --output replays/demo`
7. Reinforcement learning environment: `uv run --locked python -m rmuc_arena env --num-envs 4 --compact`
8. Write a strategy: generate a task folder, give its `AGENT_TASK.md` to a coding agent, implement `act(obs, state)`, test it in practice matches, then submit a competition version.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RM-Arena/Arena-1/blob/main/README.md) | Overview, screenshots, quick start and links to the documentation site (Chinese) |
| [`CHANGELOG.md`](https://github.com/RM-Arena/Arena-1/blob/main/CHANGELOG.md) | Version history |
| `examples/gpt61_sol_max_2027` | The one built-in example strategy, for RMUC 2027 |
| [`rmuc_arena/`](https://github.com/RM-Arena/Arena-1/tree/main/rmuc_arena) | Python package behind the `python -m rmuc_arena` commands |
| `scripts/project.py` | Setup and run script for source installs |
| [`docs/`](https://github.com/RM-Arena/Arena-1/tree/main/docs) | Documentation and media, including recorded 2027 and 2026 matches in `docs/media/` |
| [`CONTRIBUTING.md`](https://github.com/RM-Arena/Arena-1/blob/main/CONTRIBUTING.md) | Contribution guide |
| [`LICENSE`](https://github.com/RM-Arena/Arena-1/blob/main/LICENSE) | License terms; the README says non-commercial learning only |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/RM-Arena/Arena-1/blob/main/THIRD_PARTY_NOTICES.md) | Notices for third-party assets |

## Good to know

- RMUC 2027 (5v5) is the default ruleset and centers on control points, technology core assembly, and base attack and defense. RMUC 2026 (6v6) keeps the classic robot classes and rules.
- In 2027 mode, robot models that do not meet the 2027 specifications cannot be selected; free battle mode gives the reason for each exclusion.
- Strategies can command the whole team, a single robot, or several cooperating robots, and robots and strategies can be mixed freely.
- Matches produce replays, automatic highlight clips, an MVP, post-match data and MP4 video.
- `--trusted-local` is meant only for strategies you trust. Isolated running is covered in the development guide: https://rm-arena.github.io/Arena-1/guide/development
- New or updated strategies belong in https://github.com/RM-Arena/Arena-Strategies, not in `examples/`. Other strategies are available from the library inside the app.
- Commercial use is prohibited; the project is for non-commercial learning only. It is independent and does not represent the event organizer.
- The README names no physics engine, gives no figures on simulation accuracy or speed, and does not mention use with real robot code or hardware.
- This note is based on the README and top-level file list only. The README says the WeChat group QR code has expired.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
