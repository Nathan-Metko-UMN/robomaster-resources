# EC-Shared-Lib: shared embedded C library template with Ceedling tests, DragoPass, 2026

<!-- source: https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--Ceedling -->
<!-- section: embedded/tools -->
<!-- about: Archived DragoPass demo of a C library shared across robot firmware projects, with Ceedling unit tests, lint checks and a GitHub Actions release branch for submodule use. -->

A demo repository layout for keeping one C library shared by several RoboMaster embedded projects. It covers unit tests, lint, coverage and an automated release branch used as a Git submodule. From the DragoPass embedded control group; not tied to a robot type. The repository is archived.

[Repository](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--Ceedling) · C · DragoPass (The Chinese University of Hong Kong, Shenzhen) · 2026 · license: BSD-3-Clause · last change 2026-05-02

## What you need

- Ruby >= 3.0
- Ceedling >= 1.0 (`gem install ceedling`)
- clang-format >= 15
- clang-tidy 18.x (19 and later removed naming options the lint rules use)
- gcc, any version, for tests and coverage
- gcovr, any version, for coverage reports
- Ubuntu, macOS or Windows
- GitHub Actions, for CI and publishing the release branch

## Build and run

1. Clone the `main` branch and install the tools; steps for each operating system are in `docs/setup.md`.
2. Run `rake check_tools` to check the Ruby, Ceedling, clang-format and clang-tidy versions.
3. If the default clang version is wrong, name the binary with a variable, for example `CLANG_TIDY=clang-tidy-18 rake lint`. `CLANG_FORMAT` works the same way.
4. Run `rake compile_db` to generate `compile_commands.json`, then restart the IDE or clangd. For VS Code, copy `.vscode/settings.example.json` to `.vscode/settings.json`.
5. Run `rake test` for the full test matrix, or `rake ci` for format check, lint, tests and coverage. `rake -T` lists all commands.
6. To use it in firmware, add the `release` branch as a Git submodule and put the submodule's `src/` on the include path. The usage guide is `src/README.md`.
7. In the firmware project, write a config header with switches such as `#define SL_USE_FREERTOS 1` and compile with `-DSL_USER_CONFIG=\"firmware/my_sl_config.h\"`.
8. To publish, create a GitHub Release from `main` with a tag such as `v1.2.3`. The workflow then rewrites the `release` branch from `src/`.

## Where things are

| Path | What is there |
|---|---|
| `src/README.md` | Guide to adding the library to a firmware project as a submodule and configuring it |
| `src/source/` | Library modules, one folder each, with the test file beside the source |
| `src/config/` | Default settings (`sl_config_default.h`) and the internal config entry header (`internal.h`) |
| `test/mixins/` | Ceedling configurations: pure, rtos, hal_f4, hal_h7, all_on |
| `test/support/` | Shared headers used only in tests |
| `deps/stubs/` | Stub headers for FreeRTOS and the HAL, so tests build without vendor code |
| [`project.yml`](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--Ceedling/blob/main/project.yml) | Main Ceedling configuration |
| [`Rakefile`](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--Ceedling/blob/main/Rakefile) | Single entry point for format, lint, test, coverage and CI tasks |
| `.github/workflows/` | CI, plus `release.yml`, which builds the release branch |
| `docs/setup.md` | Tool installation for Ubuntu, macOS and Windows |
| [`CLAUDE.md`](https://github.com/inaku-Gyan/RM-EC-Demo-SharedLib--Ceedling/blob/main/CLAUDE.md) | Design constraints and detailed coding rules |

## Good to know

- The `main` branch builds only tests and produces no firmware binary. The README reports no test on a real board.
- The README does not list which modules the library contains. `sl_pid` appears only as a naming example, so check `src/source/` before expecting usable robot code.
- The test matrix has four configurations: pure C, RTOS with HAL F4, RTOS with HAL H7, and everything on. FreeRTOS and HAL are replaced by stub headers.
- Firmware projects are not meant to edit the library. All differences go through config macros such as `SL_USE_FREERTOS` and `SL_INCLUDE_HAL`.
- Release tags must be SemVer with a leading `v`, sit on `main`, and not be lower than the last release. Old major versions therefore get no hotfix line.
- Pre-releases also update the `release` branch. Pin the submodule to a specific tag if you need a stable version.
- Do not push to `release` by hand: the next publish overwrites it.
- The repository is archived and last changed on 2026-05-02, two days after creation. README branch links point to `RM-DragoPass-EC-Group/EC-Shared-Lib`, which was not checked for this note.
- The license is BSD-3-Clause. The README is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
