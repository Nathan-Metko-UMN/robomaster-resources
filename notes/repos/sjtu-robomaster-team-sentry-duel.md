# Sentry Duel: 1v1 grid game for writing and training sentry AIs, Jiaolong (SJTU)

<!-- source: https://github.com/SJTU-RoboMaster-Team/sentry-duel -->
<!-- section: autonomy/learning -->
<!-- about: Turn-based 7x7 game where C++ sentry bots fight 1v1, with an engine, sample bots, PPO training code and a web site for replays, human play and rankings. -->

A turn-based 1v1 game on a 7x7 grid where two C++ bots play sentries that move, turn, scan and fire. Made by the Jiaolong team of Shanghai Jiao Tong University. It includes a C++ engine, sample bots, reinforcement learning code and a web site. It is a programming contest platform, not code for a real sentry.

[Repository](https://github.com/SJTU-RoboMaster-Team/sentry-duel) · Python · Jiaoloong (Shanghai Jiao Tong University) · license: MIT · last change 2026-09-14

## What you need

- C++17 compiler (the README uses g++), CMake and make
- Python 3
- fastapi and uvicorn for the web server; full list in server/requirements.txt
- requirements-rl.txt for the training code (contents not shown in the README)
- Linux-style system implied by the .so bots and shell scripts; no OS version stated

## Build and run

1. Build the engine: `cd engine && mkdir build && cd build && cmake .. && make`. This produces `runner` and `libsentry_duel_engine.so`.
2. Build the sample bots: `cd ai && make`. This produces `baseline_ai.so` and `hunter_ai.so`.
3. From the repository root, run one match: `python3 cli/run_match.py --red ai/baseline_ai.so --blue ai/hunter_ai.so --game-id demo1`. The replay is saved to `replays/game_demo1.json`.
4. Install the web packages: `pip install --user --break-system-packages fastapi uvicorn`. Check `server/requirements.txt` for anything else.
5. Start the site: `cd server`, then `python3 -m uvicorn app:app --host 127.0.0.1 --port 8000`. Open `http://localhost:8000/` for the latest match or `/viewer/demo1` for a specific one.
6. Write your own bot: copy `ai/baseline_ai.cpp` and edit `act(const Board& board, char my_color)`, using `move()`, `turn`, `scan()` and `fire()`.
7. Compile it from `ai/`: `g++ -std=c++17 -O2 -fPIC -shared -Wl,-z,lazy -Wl,--allow-shlib-undefined -I../engine/include -L../engine/build -Wl,-rpath,'$ORIGIN/../engine/build' -lsentry_duel_engine your_ai.cpp -o your_ai.so`

## Where things are

| Path | What is there |
|---|---|
| [`sentry_duel_docs/rules.md`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/blob/main/sentry_duel_docs/rules.md) | Game rules |
| [`sentry_duel_docs/api.md`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/blob/main/sentry_duel_docs/api.md) | API document |
| [`engine/include/sentry_duel.h`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/blob/main/engine/include/sentry_duel.h) | Main header for bot authors; utils.h beside it is the only other one needed |
| [`engine/src/`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/tree/main/engine/src) | Engine source: board, match, bot runner and human-player runner |
| [`ai/baseline_ai.cpp`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/blob/main/ai/baseline_ai.cpp) | Sample bot to copy as a starting point |
| [`ai/hunter_ai.cpp`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/blob/main/ai/hunter_ai.cpp) | Second sample bot, also a default leaderboard entry |
| [`cli/run_match.py`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/blob/main/cli/run_match.py) | Runs one match and writes a JSON replay |
| [`rl/README.md`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/blob/main/rl/README.md) | Start here for training; rl/SPEC.md is the specification |
| [`rl/training/`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/tree/main/rl/training) | PPO training, model, monitoring, evaluation and C++ export scripts |
| [`rl/env/`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/tree/main/rl/env) | C++ training environment, observation builder and tests |
| [`server/app.py`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/blob/main/server/app.py) | FastAPI web server; the browser viewer is in server/viewer/ |
| [`engine/tests/`](https://github.com/SJTU-RoboMaster-Team/sentry-duel/tree/main/engine/tests) | Engine test bots and scripts, including crash, timeout and scan cases |

## Good to know

- Uploaded bots are not sandboxed at system level; the README lists this as unfinished work for open uploads. Do not expose the server to untrusted users as it stands.
- Each `act()` call may take at most 1 second. A timeout forfeits the turn and gives the opponent 1 point. A segmentation fault loses the whole match.
- In human mode, a player gets up to 3 action-consuming moves per turn. The first rotation is free in the first action after game start or a respawn, while still on the spawn point. Tied games get at most 5 full overtime rounds.
- The site offers live matches, replays at 1x, 2x or 5x, and human-vs-AI play. Batch tests run 100 games, with each bot playing red 50 times.
- A leaderboard submission plays 20 games against every other entry, 10 per color. Score is (wins + 0.5 x draws) / games. Each account holds one place by default and can submit 10 times per day.
- Leaderboard places are tied to JAccount logins, so another team would probably need to change the login. The README does not explain how to configure it.
- The main README does not cover the training code or `build.sh` and `build_ai.sh`. It gives no training times or win rates. This note did not read the separate `rl/README.md`.
- The README uses the folder name `sentry_duel_engine`, but the listed files sit at the repository root. Adjust paths to match your clone.
- MIT license. Created 2026-09-04 and last changed 2026-09-14.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
