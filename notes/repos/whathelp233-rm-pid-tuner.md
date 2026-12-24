# rm_pid_tuner: LLM-based PID tuning package for ROS Noetic robots (2026, team not stated)

<!-- source: https://github.com/Whathelp233/rm_pid_tuner -->
<!-- section: tools/debugging -->
<!-- about: ROS Noetic package that tunes rm_controllers gimbal and chassis PID gains using LLM suggestions, with a rule-based fallback, change limits, and web and rqt views. -->

A ROS Noetic package that records gimbal or chassis response data from rm_controllers, asks an LLM (MiniMax M2.5 by default) for new PID gains, limits the change and applies it. It falls back to fixed rules when the LLM is unavailable. The README gives no robot test results.

[Repository](https://github.com/Whathelp233/rm_pid_tuner) · C++ · 2026 · license: BSD 3-Clause (per README; no LICENSE file in repo) · last change 2026-07-19

## What you need

- ROS Noetic with a catkin workspace
- Robot software based on the rm_controllers framework
- Python 3 with requests and numpy
- nlohmann-json (libnlohmann-json-dev)
- API key for MiniMax or another LLM service, plus internet access (not needed in rule-only mode)
- Node.js, optional, for the web dashboard

## Build and run

1. Install dependencies: `sudo apt-get install libnlohmann-json-dev` and `pip3 install requests numpy`.
2. In the catkin workspace, run `catkin build rm_pid_tuner`, then `source devel/setup.bash`.
3. Set the key with `export MINIMAX_API_KEY="your-api-key-here"`. Model, API URL and limits are in `config/pid_tuner_config.yaml`.
4. Start the robot controllers first so their PID values are on the parameter server; otherwise the tuner warns and uses defaults.
5. Run `roslaunch rm_pid_tuner pid_tuner.launch`. Add `use_llm:=false` for rules only, `web:=true` for the dashboard, or `rviz:=true` for RViz.
6. Start yaw tuning: `rosservice call /pid_tuner/start_tuning "controller_name: 'gimbal_controller' joint_names: ['yaw'] target_setpoint: 0.0 max_rounds: 30 conservative_mode: true"`
7. Watch with `rostopic echo /pid_tuner/tuning_status`, the dashboard at `http://localhost:8080`, or `rqt --standalone rqt_pid_tuner`.
8. Stop and restore the original gains: `rosservice call /pid_tuner/stop_tuning "save_params: false, restore_params: true"`.

## Where things are

| Path | What is there |
|---|---|
| [`README_CN.md`](https://github.com/Whathelp233/rm_pid_tuner/blob/master/README_CN.md) | Chinese README; its name suggests it holds the longer text with workflow, state machine, prompt and fallback rules |
| [`README.md`](https://github.com/Whathelp233/rm_pid_tuner/blob/master/README.md) | Main README, partly English, with install, launch and service commands |
| [`config/`](https://github.com/Whathelp233/rm_pid_tuner/tree/master/config) | Holds `pid_tuner_config.yaml`: LLM settings, buffer size, rounds and gain limits |
| [`launch/`](https://github.com/Whathelp233/rm_pid_tuner/tree/master/launch) | Launch files, including `pid_tuner.launch` |
| [`src/`](https://github.com/Whathelp233/rm_pid_tuner/tree/master/src) | Probably the C++ source; the README names `pid_tuner.cpp` and `data_buffer.cpp` without giving their folder |
| [`include/`](https://github.com/Whathelp233/rm_pid_tuner/tree/master/include) | Probably the C++ headers; the README names `controller_factory.h`, which sets joints and limits per controller |
| [`scripts/`](https://github.com/Whathelp233/rm_pid_tuner/tree/master/scripts) | Probably the Python LLM service, named `llm_interface.py` in the README |
| [`srv/`](https://github.com/Whathelp233/rm_pid_tuner/tree/master/srv) | Service definitions, such as StartTuning, StopTuning, SetPidParams and LLMAnalyze |
| [`msg/`](https://github.com/Whathelp233/rm_pid_tuner/tree/master/msg) | Message definitions, such as TuningStatus, TuningLog and PidParams |
| [`plugins/`](https://github.com/Whathelp233/rm_pid_tuner/tree/master/plugins) | Plugin folder, probably the rqt view |
| [`visualization/`](https://github.com/Whathelp233/rm_pid_tuner/tree/master/visualization) | Visualization files, probably the web dashboard |
| [`test_integration.py`](https://github.com/Whathelp233/rm_pid_tuner/blob/master/test_integration.py) | Integration test script; `test_regression.py` sits beside it |

## Good to know

- Each round fills a buffer (25 samples by default), requests new gains, applies limits and repeats until error is below 0.3 or 30 rounds have run. The unit of the 0.3 threshold is not stated.
- Default limits: each gain changes by at most 50% per round, with ceilings of P 100, I 10 and D 10. The README's gimbal example uses lower ceilings: P 50, I 5, D 5.
- 50% per round is still a large step on a real gimbal. The README describes no emergency stop or automatic abort on oscillation, so keep a way to cut power within reach.
- Conservative mode is on by default. It uses PI control with reduced gains to limit overshoot, so D may be disabled.
- The fallback rules multiply gains by fixed factors, for example I x1.2 for steady-state error, or P x0.7 and D x1.5 for oscillation.
- New gains are written with `ros::param::set`. Check that your controllers reload gains while running, because setting a ROS parameter alone does not guarantee it.
- Response data is sent to an outside LLM service over HTTPS. The timeout is 30 s, with up to 3 tries. Set the key by environment variable and keep it out of version control.
- For another robot, match the controller and joint names. The README examples cover gimbal yaw and pitch, chassis follow and a shooter type; other names use a custom configuration.
- The README says BSD 3-Clause and links a LICENSE file, but none is in the top-level file list and GitHub shows no license. It credits KINGSTON-115 for the original llm-pid-tuner.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
