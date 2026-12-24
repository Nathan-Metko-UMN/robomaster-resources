# Ballistic-Neural-Network: neural network for projectile aim (team and season not stated)

<!-- source: https://github.com/Greatghost/Ballistic-Neural-Network -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Small Python neural network that turns a target position into pitch, yaw and muzzle speed for auto-aim, trained and tested on simulated trajectories. -->

A small Python neural network that takes a target position (x, y, z) and returns gimbal pitch, yaw and muzzle speed for RoboMaster auto-aim. It is trained on simulated trajectories. The repository is one script plus documents, with no robot integration listed.

[Repository](https://github.com/Greatghost/Ballistic-Neural-Network) · Python · license: not stated · last change 2026-05-20

## What you need

- Python (version not stated)
- Target computer: x86 NUC or a high-performance microcontroller, according to the README
- Timing figures refer to an Intel Core i5-12400 / 12500

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Greatghost/Ballistic-Neural-Network/blob/main/README.md) | Method, network structure, compute estimates, test results and limits (Chinese) |
| [`local_dev_ballistic_nn.py`](https://github.com/Greatghost/Ballistic-Neural-Network/blob/main/local_dev_ballistic_nn.py) | The only source file listed; start here to look for the simulator, training and inference code |

## Good to know

- The README gives no install steps, library list or run command, and the file list shows no requirements file or trained weights. Read `local_dev_ballistic_nn.py` to find out how to train and run it.
- Network: fully connected, 3-256-256-128-64-3, ReLU, about 108k parameters. A Tanh output is scaled back to the pitch, yaw and muzzle speed ranges.
- Training data comes from a 3D simulation with gravity, squared air drag and wind, integrated with semi-implicit Euler. The README reports no tests with real projectiles.
- Reported result on 80 samples: 81.25% within 2 cm, mean error 4.2 cm, worst error 75.4 cm. Known limits: weak on targets outside the training data, and several pitch and muzzle speed pairs can hit the same point, which raises error in extreme cases.
- Claimed time per solve is 0.05-0.1 ms, against 10-20 ms for a search over about 800 simulated trajectories. The README describes these times as based on experience and estimates.
- The claimed benefit is lower delay, not better physics: for a target moving sideways at 2.0 m/s, the README estimates 3.0 cm of movement during a 15 ms search and 0.2 mm during a 0.1 ms solve.
- An optional local physics search can refine the output in 1-3 ms. The README recommends it only on a NUC; a microcontroller would use the network output directly.
- Muzzle speed is an output, meant to set friction wheel speed. The README does not cover robots that shoot at a fixed muzzle speed; they would probably need the network changed and retrained.
- No license is stated. A second Chinese document in the top level is titled as a detailed analysis of compute load and time advantage.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
