# RMUC-OfflineRL: offline RL for match tactics from referee logs, Navigator (BNBU), 2026

<!-- source: https://github.com/Harkerbest/RMUC-OfflineRL -->
<!-- section: autonomy/learning -->
<!-- about: PyTorch framework that learns 1 Hz move, target and fire decisions from RMUC 2026 referee logs; no gain over behavior cloning and no real-robot test yet. -->

PyTorch framework that trains a once-per-second tactical policy (move goal, target, fire permission) from 613 logged RMUC 2026 regional matches. Trained on human-driven infantry and meant for the sentry. By Navigator, Beijing Normal-Hong Kong Baptist University. Offline stage done; no closed-loop or real-robot test.

[Repository](https://github.com/Harkerbest/RMUC-OfflineRL) · Python · Navigator (Beijing Normal-Hong Kong Baptist University) · 2026 · license: MIT · last change 2026-11-10

## What you need

- Python with PyTorch (README installs the CUDA 12.1 build)
- Packages in `requirements.txt`
- NVIDIA GPU; multi-GPU through `torchrun`, single-GPU script for Windows
- Official RMUC 2026 regional dataset (SQLite, about 4 million state rows), downloaded separately from the RoboMaster forum
- Optional: RMUC 2026 field top-view image for the viewers (DJI material, not included)

## Build and run

1. Download the dataset from the forum post https://bbs.robomaster.com/article/1936220 and put `rmuc_2026_region_dataset.7z` or the extracted `.sqlite` in `dataset/`.
2. Install: `pip install torch --index-url https://download.pytorch.org/whl/cu121`, then `pip install -r requirements.txt`.
3. Smoke test on 40 matches: `LIMIT_GAMES=40 bash scripts/run_all.sh`.
4. Full pipeline (data build, checks, IQL/BC/DT training, evaluation, export): `bash scripts/run_all.sh`. Set GPU count with `NPROC=4`.
5. Train on sentry logs instead: `AGENT=sentry DATA=data/sentry_tactical bash scripts/run_all.sh`.
6. Windows, one GPU: `powershell -ExecutionPolicy Bypass -File scripts\win_train.ps1`.
7. Replay a match with model decisions overlaid: `python -m viz.export_replay --db dataset/rmuc_2026_region_dataset.sqlite --game-id <id> --run rm_runs/infantry_iql_tactical`, then `python -m viz.serve`.
8. Deploy: load `MLPPolicyRunner` from `rm_rl.deploy`, call `runner.step(obs_161)`, then pass the result through `apply_safety` with heat, ammo and position.

## Where things are

| Path | What is there |
|---|---|
| `scripts/run_all.sh` | Full pipeline from raw data to exported policy; skips stages that are up to date |
| [`configs/`](https://github.com/Harkerbest/RMUC-OfflineRL/tree/main/configs) | Training settings; `infantry_{iql,bc,dt}_tactical.yaml` are the main ones |
| `rm_rl/data/features.py` | 161-value observation, action labels, blue-to-red mirroring |
| `rm_rl/data/build_dataset.py` | Turns the SQLite logs into training transitions |
| `rm_rl/data/reward.py` | Per-second team reward shaping |
| `rm_rl/data/vis_map.py` | Visibility estimate built from where robots actually exchanged fire |
| `rm_rl/algos/` | IQL, behavior cloning, Decision Transformer and network code |
| `rm_rl/eval/` | Fitted Q evaluation and win-alignment tools |
| `rm_rl/deploy.py` | Policy loading, output scaling and safety limits |
| [`viz/`](https://github.com/Harkerbest/RMUC-OfflineRL/tree/main/viz) | Match replay in the browser, position heatmaps, policy vector field |
| `jev_demo/REPORT.md` | Comparison with the external Jev model; exposes the label flaws |
| [`dataset/`](https://github.com/Harkerbest/RMUC-OfflineRL/tree/main/dataset) | Where the match data goes; also holds a guide to the data fields |

## Good to know

- Target label flaw: labels come from gun heading and enemy positions that are also in the observation. A simple geometry rule scores 1.000, so the reported 74.6% target accuracy is not proof of tactical skill.
- Timing flaw: the fire label describes the second just ended, while the move label describes the next 5 s. The authors say to fix both label flaws before adding any outside model.
- IQL and Decision Transformer show no measurable gain over behavior cloning (within 0.6 after bias correction). On move goals, IQL error is 1.91 m; standing still scores 1.54 m on the same sample.
- Offline evaluation cannot tell whether the policy beats existing sentry scripts. The authors say closed-loop testing is needed; a simple 2D simulator is only planned.
- Infantry data was chosen because sentry logs mostly show team-written scripts: sentries spend 81% of a match in 5 grid cells of 1 m, infantry 40%. A sentry has the same health and heat limits as a fully upgraded infantry.
- The observation uses full-field referee data that a real robot may not have, such as enemy health, upgrade level and position. Masking unavailable values and retraining is planned. `--vis-radius` and `--vis-dropout` build partly observed data.
- Outputs are a displacement goal in meters, a target slot and a fire permission flag. You must supply navigation, auto-aim and trigger timing. Transfer from infantry data to the hero fails.
- Use `best.pt`, not `final.pt`. The README mentions no downloadable weights, training time or GPU memory needs, and does not explain how to build the 161 inputs live on a robot.
- The README states MIT for source code only; GitHub does not recognize the license, so read `LICENSE` and `THIRD_PARTY_NOTICES.md`. Match data belongs to DJI RoboMaster and is not included.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
