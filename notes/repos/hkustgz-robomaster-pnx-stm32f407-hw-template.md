# stm32f407_hw_template: STM32F407 homework template for new embedded members, PnX

<!-- source: https://github.com/HKUSTGZ-ROBOMASTER-PNX/stm32f407_hw_template -->
<!-- section: team-admin/training -->
<!-- about: PnX homework template for new embedded members, with folders for the C-board (STM32F407IGH6) and an STM32F407VGT6 board, plus a short Git guide. -->

Template repository that students of the PnX team (HKUST Guangzhou) copy to do embedded control homework on an STM32F407 board. It has one project folder per board, a progress log and a short Git guide. It is training material, not robot code.

[Repository](https://github.com/HKUSTGZ-ROBOMASTER-PNX/stm32f407_hw_template) · C · PnX (Hong Kong University of Science and Technology, Guangzhou) · license: not stated · last change 2026-09-19

## What you need

- One of two boards: C-board (STM32F407IGH6) or minimum system board (STM32F407VGT6)
- Git and an account on a Git host for a public homework repository

## Build and run

1. Clone the template: `git clone https://github.com/HKUSTGZ-ROBOMASTER-PNX/stm32f407_hw_template.git`
2. Create your own public repository named `f407_homework_[your name or number]`.
3. Copy only the folder for your board into it if you prefer: `stm32f407igh6/` or `stm32f407vgt6/`.
4. If you started from a local folder, link it to your repository: `git remote add upstream [your repository url]`
5. Stage and commit each change: `git add .` then `git commit -m "[init/feat/chore/fix/refactor]:[conclusion of change]"`
6. Push with `git push origin`, record finished tasks and screenshots in `LOG.md`, and submit the repository link.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/stm32f407_hw_template/blob/main/README.md) | Homework rules, Git basics and commit message format (Chinese) |
| [`LOG.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/stm32f407_hw_template/blob/main/LOG.md) | Log file for completed tasks and screenshots |
| [`stm32f407igh6/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/stm32f407_hw_template/tree/main/stm32f407igh6) | Folder for the C-board (STM32F407IGH6) |
| [`stm32f407vgt6/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/stm32f407_hw_template/tree/main/stm32f407vgt6) | Folder for the STM32F407VGT6 minimum system board |
| [`.vscode/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/stm32f407_hw_template/tree/main/.vscode) | VS Code workspace settings |
| [`assets/`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/stm32f407_hw_template/tree/main/assets) | Asset folder; contents not listed |

## Good to know

- The README gives no build or flash steps and names no toolchain, debugger or library versions. The contents of the two board folders were not listed, so check them for project files first.
- Assignments are planned around LED effects, each one extending the previous one. The README does not include the assignment texts.
- Commit types: init for the first commit, feat for new functions, fix for bugs, chore for changes unrelated to the main code, refactor for restructuring.
- The README adds the remote under the name `upstream` but pushes to `origin`. In a clone of the template, `origin` still points to the PnX repository, so set `origin` to your own repository before pushing.
- No license is stated, so ask the team before reusing or redistributing the code.
- The repository was created and last changed on 2026-09-19 and has 0 stars.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
