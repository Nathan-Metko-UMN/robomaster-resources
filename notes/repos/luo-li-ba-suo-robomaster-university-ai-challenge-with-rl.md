# RoboMaster AI Challenge 2D simulator with reinforcement learning (PPO + LSTM)

<!-- source: https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL -->
<!-- section: autonomy/learning -->
<!-- about: Python 2D simulator of the RoboMaster AI Challenge arena with PPO + LSTM training, self-play and a behavior-tree opponent. -->

A Python 2D simulation of the RoboMaster University AI Challenge arena, plus code to train multi-robot combat policies with PPO, LSTM and 1D convolution. It is simulation only; the README describes no deployment to real robots. Team not named. The README still lists open TODOs and a known damage bug.

[Repository](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL) · Python · I Hiter (Harbin Institute of Technology) · 2022 · license: not stated · last change 2026-12-20 · **[Code tour](../code-tours/luo-li-ba-suo-robomaster-university-ai-challenge-with-rl.md)**

## What you need

- Python (version not stated)
- pygame for rendering
- ElegantRL-style training code, included in `elegantrl/` and `elegantrl_dq/`

## Build and run

1. Watch the demo video first if you like: https://m.bilibili.com/video/BV1Xe411N7rC
2. Clone the repository and enter the `robomaster2D` folder.
3. Install the environment with `pip install -e .`
4. From the repository root, run `robomaster2D/robomaster2D/envs/RMUA_Env_for_RL.py` to drive a robot by hand and check that the environment works.
5. Set `render=True` in the environment parameters if you want a display, then call `env.render` to turn rendering on. With `render=False`, that call has no effect.
6. The README gives no training command. Judging by the names, `scripts/` and `elegantrl_dq/` are the places to look.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/blob/master/readme.md) | Chinese notes on training, environment, evaluation, self-play, multiprocessing and rendering |
| [`robomaster2D/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/master/robomaster2D) | The installable 2D arena environment |
| `robomaster2D/robomaster2D/envs/RMUA_Env_for_RL.py` | Environment file; run it directly for manual control |
| [`elegantrl/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/master/elegantrl) | Reinforcement learning library code, judging by the name |
| [`elegantrl_dq/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/master/elegantrl_dq) | Second, apparently modified copy of the learning code, judging by the name |
| [`scripts/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/master/scripts) | Scripts; contents not described in the README |
| [`docs/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/master/docs) | Documentation; contents not described in the README |
| [`tests/`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/tree/master/tests) | Tests; contents not described in the README |
| [`setup.py`](https://github.com/luo-li-ba-suo/RoboMaster-University-AI-Challenge-with-RL/blob/master/setup.py) | Top-level Python package setup |
| File with a Chinese name | Its name is a reminder: install the environment before running |

## Good to know

- The README claims a win rate of up to 92% against an attacking opponent built from a behavior tree and A* path planning. It gives no match count or test conditions for that figure.
- It cites the paper "Multi-Robot Real-time Game Strategy Learning based on Deep Reinforcement Learning" (IEEE Xplore 10011827) and says the current project performs better than the published results.
- The arena has two obstacle heights. Low obstacles, marked 1, block robots but not projectiles; the others are marked 0. An action mask allows firing only after aiming at an enemy, to avoid killing teammates.
- Author's training findings: LSTM clearly beat GRU, replacing ReLU with tanh made results worse, the actor's last layer uses orthogonal initialization with a small standard deviation, and entropy loss is removed for now.
- Neural-network opponents can sync with the policy being trained at an adjustable interval (self-play) or load a fixed saved policy. Syncing takes priority.
- Known bug: when one or more damage sources kill a robot at the same moment, damage can overflow, so the damage credited to each source is inaccurate.
- The separate evaluation process is suspected of causing memory overflow, and the author advises against it for long training. Message build-up in a multiprocessing pipe may also exhaust RAM.
- Rendering does not work with multiprocess environments because fork does not support pygame.font. A collision penalty and velocity observations are still listed as TODO.
- No license is stated, and the README lists no dependency versions or pretrained model. Ask the author about reuse terms before copying code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
