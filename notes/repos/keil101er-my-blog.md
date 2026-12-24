# my-blog: wheel-legged infantry and motor control notes, Aurora (Jiangsu University), 2026

<!-- source: https://github.com/keil101er/my-blog -->
<!-- section: community/blogs -->
<!-- about: Chinese-language blog by a Jiangsu University Aurora member on wheel-legged balancing infantry control (LQR, five-bar, VMC), FOC and embedded topics; no firmware. -->

Personal technical blog by a member of team Aurora at Jiangsu University. It covers control of a wheel-legged balancing infantry, FOC motor control, embedded development, C, and a RoboMaster season review. It holds articles, not robot firmware.

[Repository](https://github.com/keil101er/my-blog) · TypeScript · AURORA (Jiangsu University) · 2026 · license: not stated · last change 2026-12-07

## What you need

- To read: a web browser; the articles are published on GitHub Pages
- To build the site locally: Node.js 20 and npm
- Site generator: VitePress 1.x
- Robot described in the notes: STM32F407 main controller and DM-8009 joint motors

## Build and run

1. To read only, open `https://keil101er.github.io/my-blog/`. The README recommends the site for articles with formulas, images or video.
2. For a local copy: `git clone https://github.com/keil101er/my-blog.git`, then `cd my-blog`.
3. Install the dependencies with `npm ci`.
4. Start the preview with `npm run docs:dev` and open the local address it prints. Pages refresh when the Markdown changes.
5. For a production build, run `npm run docs:build`, then `npm run docs:preview`.

## Where things are

| Path | What is there |
|---|---|
| `notes/projects/WheelLeggedControlOverview.md` | Entry page for the wheel-legged robot: balance control, LQR modeling and gain scheduling, five-bar kinematics, virtual model control |
| `notes/competition/RoboMasterReview.md` | RoboMaster review: preparation, debugging, full-robot integration and matches |
| `notes/motor-control/MotorControlAlgorithm.md` | Motor control index: FOC chain, Simulink code generation, flux observer with PLL, LESO disturbance rejection in the speed loop |
| `notes/embedded/EmbeddedLearningOverview.md` | Embedded index: CAN and EtherCAT, code layering, FreeRTOS tasks and queues, Cortex-M interrupts, debugging and startup |
| `notes/c/CLearningOverview.md` | C index: function pointers, type aliases, storage and scope, object-style encapsulation, lifetime, polymorphism |
| [`images/`](https://github.com/keil101er/my-blog/tree/main/images) | Article images |
| [`video/`](https://github.com/keil101er/my-blog/tree/main/video) | Article videos |
| [`drafts/`](https://github.com/keil101er/my-blog/tree/main/drafts) | Unfinished drafts, left out of the site build |
| `.vitepress/config.mts` | Site settings, navigation and sidebar |

## Good to know

- No firmware is included, so there is nothing to flash. The TypeScript that GitHub reports belongs to the website, not to a robot.
- The balance controller is an LQR whose gains are scheduled by leg length, combined with five-bar leg kinematics and virtual model control.
- The season review traces power cuts during jump landings to the battery, which is relevant to teams building a jumping wheel-legged robot.
- This note is based on the README, the top-level file list and a short index summary. The articles were not read, so their depth, gain values and test data are not confirmed here.
- The README is in Chinese and mentions no English version. Expect to need a translation tool for the articles.
- No license is stated. Ask the author before reusing text, figures or code from the articles.
- `npm test` is only a placeholder. The README says to check changes with a production build and preview.
- The repository was created on 2026-08-25 and last changed on 2026-12-07. The README invites corrections and questions through GitHub Issues.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
