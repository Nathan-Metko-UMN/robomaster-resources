# EIDE-CubeMX-Toolchain-Demo: STM32 toolchain setup guide by RM-DragoPass-EC-Group

<!-- source: https://github.com/RM-DragoPass-EC-Group/EIDE-CubeMX-Toolchain-Demo -->
<!-- section: embedded/tools -->
<!-- about: Setup guide and test project for building STM32 firmware with VS Code, EIDE, Arm GCC, OpenOCD and STM32CubeMX on Windows and macOS. -->

Screenshot guide with a small STM32 test project for setting up VS Code, the Embedded IDE (EIDE) extension and STM32CubeMX. Published by RM-DragoPass-EC-Group for checking a new computer before any hardware is available. It is not robot code.

[Repository](https://github.com/RM-DragoPass-EC-Group/EIDE-CubeMX-Toolchain-Demo) · C · license: not stated · last change 2026-11-10

## What you need

- Windows or macOS computer; Linux users are told to adapt the macOS steps with their own package manager
- Git and a GitHub account
- VS Code with the `C/C++` and `Embedded IDE` (EIDE) extensions
- GNU Arm Embedded Toolchain (no version given)
- OpenOCD (no version given)
- macOS only: Homebrew and the dotnet SDK, which EIDE's unify_builder needs
- STM32CubeMX (no version given)
- No board or debug probe needed for the tests

## Build and run

1. Clone the repository, then install the `C/C++` and `Embedded IDE` extensions in VS Code.
2. Windows: in EIDE open `OPERATIONS`, choose `Setup Utility Tools`, then install `GNU Arm Embedded Toolchain` and `OpenOCD Programmer`.
3. macOS: install Homebrew, then run `brew install --cask dotnet-sdk`, `brew install arm-none-eabi-gcc` and `brew install open-ocd`.
4. Open the workspace `Demo.code-workspace` in `Demo-Project`, go to EIDE and choose `Rebuild`. A completed build means the compiler is set up.
5. Click `Flash`. With no probe or board it must fail; compare the error with the README screenshot to confirm that the flashing tools are set up.
6. Install STM32CubeMX. If an update is needed, run it as administrator and use `Check For Updates`.
7. Open the `.ioc` file in `Demo-Project` with STM32CubeMX and compare the result with the README screenshot.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RM-DragoPass-EC-Group/EIDE-CubeMX-Toolchain-Demo/blob/main/README.md) | The full setup guide, in Chinese with screenshots |
| [`Demo-Project/`](https://github.com/RM-DragoPass-EC-Group/EIDE-CubeMX-Toolchain-Demo/tree/main/Demo-Project) | Test project with the `Demo.code-workspace` workspace and a CubeMX `.ioc` file |
| [`pictures/`](https://github.com/RM-DragoPass-EC-Group/EIDE-CubeMX-Toolchain-Demo/tree/main/pictures) | Folder of images, apparently the README screenshots |

## Good to know

- The flash test only checks that the tools are configured. The guide does not cover flashing or debugging a real board.
- EIDE does not install the toolchain automatically on macOS. If it does not detect the Homebrew tools, set their paths by hand in the EIDE settings.
- The README links STM32CubeMX installers on the team's password-protected Feishu drive; the password is printed in the README.
- Some old STM32CubeMX versions require an account to update, so the authors suggest installing the version they share.
- STM32CubeMX sometimes hangs and will not exit. The guide's fix is to close it from the task manager.
- The README does not name the STM32 chip or board used by the demo project, or say what the firmware does.
- No license is stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
