# VMAS: vectorized 2D simulator for multi-robot reinforcement learning

<!-- source: https://github.com/proroklab/VectorizedMultiAgentSimulator -->
<!-- section: autonomy/simulation -->
<!-- about: Known problems and fixes from the issue threads of proroklab/VectorizedMultiAgentSimulator. -->

Differentiable 2D physics engine in PyTorch that runs many environments in parallel, with ready-made multi-robot scenarios and a simple interface for adding your own. Installs from PyPI and trains through BenchMARL. Not RoboMaster-specific.

[Repository](https://github.com/proroklab/VectorizedMultiAgentSimulator) · Python · Prorok Lab (University of Cambridge) · license: GPL-3.0 · last change 2026-05-19

## Known problems and fixes

- **FileNotFoundError for vmas/simulator/secrcode.ttf when rendering after pip install (seen on 1.2.3)** The font file was missing from the pip package. Upgrade: the author pointed to vmas==1.2.4, and the reporter confirmed that vmas==1.2.6 works. ([issue 30](https://github.com/proroklab/VectorizedMultiAgentSimulator/issues/30))
- **Can the step function be customized for robots with their own dynamics (e.g. steering angle and speed inputs)?** No custom step (2023). Put the dynamics in the scenario's process_action and convert your actions to the 2D forces and torque the physics step expects. See the diff_drive.py and vel_control debug scenarios. A kinematic bicycle model was written in PR #68. ([issue 64](https://github.com/proroklab/VectorizedMultiAgentSimulator/issues/64))
- **Can the number of agents or obstacles vary between resets, or between training and evaluation?** Author: agent, env and obstacle counts are fixed in VMAS and BenchMARL. A trained policy can still run with a different obstacle count if its input size stays the same, e.g. lidar observations instead of a list of obstacle positions. ([issue 158](https://github.com/proroklab/VectorizedMultiAgentSimulator/issues/158))
- **env.reset(seed=0) gives each parallel env a different start; how to give all envs the same start state?** After reset, loop over env.world.entities and copy env 0 to all: entity.set_pos(torch.tile(entity.state.pos[0], (num_envs, 1)), batch_index=None), and the same with set_vel for movable entities. Reporter confirmed. Or sample one position in the scenario and repeat it. ([issue 161](https://github.com/proroklab/VectorizedMultiAgentSimulator/issues/161))
- **Simulation is slow, even without rendering, when running a single environment** The speed gain comes from batching: with one env it is only similar to other simulators. Use many envs, preferably on a GPU, and divide the time by num_envs. joint_passage is one of the heaviest scenarios (several colliding boxes plus a joint), so test with others too. ([issue 145](https://github.com/proroklab/VectorizedMultiAgentSimulator/issues/145))
- **Map origin is at a corner, and the rendered view is off center and keeps changing zoom** Author proposed scenario.render_origin, e.g. [world_x_dim/2, world_y_dim/2], with fixes in #93. To stop the dynamic zoom, raise scenario.viewer_zoom until the view stays fixed (confirmed). viewer_size only sets the aspect ratio. ([issue 92](https://github.com/proroklab/VectorizedMultiAgentSimulator/issues/92))
- **Error, then very slow running, with device="mps" on Apple Silicon** Author says it now runs on mps, but many operations such as aten::linalg_vector_norm are unsupported there and fall back to the CPU, which is extremely slow. Use device="cpu" on a Mac. ([issue 40](https://github.com/proroklab/VectorizedMultiAgentSimulator/issues/40))
- **How to get a sparse reward in the navigation scenario?** Most scenarios already have sparse rewards; turn off the dense one. In navigation, disable the dense (position) reward by its parameter, set just above final_reward in navigation.py, and set the scalar final_reward to 1, not 0. The collision reward is separate. ([issue 152](https://github.com/proroklab/VectorizedMultiAgentSimulator/issues/152))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
