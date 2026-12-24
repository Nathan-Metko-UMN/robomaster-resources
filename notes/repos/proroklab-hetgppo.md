# HetGPPO: multi-robot reinforcement learning with a separate policy per robot (code, paper)

<!-- source: https://github.com/proroklab/HetGPPO -->
<!-- section: papers/multi-robot -->
<!-- about: Known problems and fixes from the issue threads of proroklab/HetGPPO. -->

Code for two papers: robots that each learn their own policy, and measuring how much those policies differ. RLlib 2.1.0 training scripts for the VMAS 2D simulator, plus data from tests on two RoboMaster S1 robots.

[Repository](https://github.com/proroklab/HetGPPO) · Python · Prorok Lab (University of Cambridge) · 2023 · license: not stated · last change 2025-11-10

## Known problems and fixes

- **Which Python version is needed? The pinned rllib 2.1.0 cannot be installed on newer Python 3 versions.** Use Python 3.8. The reporter says rllib 2.1.0 is not available on newer Python, and that 2.2.0 is the oldest version for Python 3.10 and up, which the code would have to be updated for. They asked for a README note or a code update; the author replied "Done". ([issue 6](https://github.com/proroklab/HetGPPO/issues/6))
- **train/train_flocking.py crashes in ray.init at try_to_create_directory(self._temp_dir).** Ray has no permission to create its temp directory. Change the scratch dir in utils.py (around line 38) to a folder you can write to; logs go there too. Author's answer, no follow-up from the reporter. ([issue 3](https://github.com/proroklab/HetGPPO/issues/3))
- **train/train_navigation.py fails with RayActorError in MultiPPOTrainer.__init__, although train_flocking.py runs.** Fixed by the author after the September 2024 report, and the reporter confirmed it works. If you see this with an older copy, update first. The replies do not say what was changed. ([issue 5](https://github.com/proroklab/HetGPPO/issues/5))
- **pip install -r requirements.txt hangs while building torch_scatter (torch 2.0.0, Python 3.10).** The author removed these packages from requirements.txt. Install torch_geometric separately with its official installation guide. Another user solved the torch_scatter problem by downgrading Nvidia to 11.8 (they wrote driver, probably meaning CUDA). ([issue 2](https://github.com/proroklab/HetGPPO/issues/2))
- **Ray fails on Ubuntu server: "Timed out while waiting for node to startup", head node not registered after 10 seconds.** Author had not seen it and proposed reinstalling the pinned version: pip install --force "ray[rllib]"==2.1.0. A later comment says training runs normally, but not what fixed it. Suggested, not confirmed. ([issue 4](https://github.com/proroklab/HetGPPO/issues/4))
- **How do you see the training simulation as video?** Metrics and evaluation videos should go to wandb, and probably also to the rllib run folder. You may need to set the wandb API key file path in the train script (train_navigation.py line 73). One user still got only metrics and no video; that was left unanswered. ([issue 4](https://github.com/proroklab/HetGPPO/issues/4))
- **Can GPPO use Dict observation and action spaces, with agents mapped to policies by id?** Not supported in this repo; you must route the dict entries to the networks in the model yourself. VMAS itself can now take and return dicts keyed by agent name, but not through rllib. ([issue 1](https://github.com/proroklab/HetGPPO/issues/1))
- **How does VMAS map agents to policies in rllib, and why is it not a MultiAgentEnv?** VMAS does no policy mapping: it gives one observation and takes one action per agent, as tuples. rllib did not support vectorized MultiAgentEnv, so the repo treats VMAS as a single-agent VectorEnv with a custom trainer. The author was moving to torchrl. ([issue 1](https://github.com/proroklab/HetGPPO/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
