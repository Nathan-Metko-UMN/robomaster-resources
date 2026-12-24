# AIM 2627 Linux Coursework: auto-graded Bash training for recruits, UNNC AIM, 2026-27

<!-- source: https://github.com/unnc-aim/aim-2627-linux-coursework -->
<!-- section: team-admin/training -->
<!-- about: Template repository with 8 Bash tasks and a bonus that teaches new team members Linux, graded automatically by GitHub Actions on Ubuntu 24.04. -->

Template repository from AIM Robotics (University of Nottingham Ningbo China) that teaches new members Linux, framed as a sentry development machine handover. It has 8 required Bash tasks (100 points) and a bonus (10 points), graded by GitHub Actions. Topics: file permissions, logs, startup faults, dpkg, SSH, service repair.

[Repository](https://github.com/unnc-aim/aim-2627-linux-coursework) · Python · AIM (University of Nottingham Ningbo China) · 2027 · license: MIT · last change 2026-10-10

## What you need

- GitHub account with Actions enabled; official grading runs on the hosted `ubuntu-24.04` runner, no Docker
- Optional local testing: Ubuntu 24.04 LTS virtual machine, amd64 or arm64, with sudo
- Ubuntu packages: git, python3, openssh-client, openssh-server, tmux, procps, curl, dpkg
- Windows or macOS is enough for editing scripts and testing by push
- Optional AI session archive: `agent-session-commit[pre-commit]==0.1.3`

## Build and run

1. On GitHub choose Use this template, then Create a new repository. The README says not to fork. Clone your copy and work on `main`.
2. Read the brief in `Problem.pdf`, then fill in `src/main/q1.sh` to `q8.sh` and, if wanted, `bonus.sh`. Delete the closing placeholder message and `exit 77` in each script you complete.
3. For local tests, install the dependencies: `sudo apt-get update && sudo apt-get install -y git python3 openssh-client openssh-server tmux procps curl dpkg`
4. Run every test with `bash tools/test.sh`, or one task with `bash tools/test.sh --question Q4`. Use `--question B` for the bonus and `--verbose` to see output from successful runs. Results go to `generated/`.
5. Commit only the answer scripts: `git add src/main`, `git commit -m "Complete Q1 path navigation"`, `git push origin main`.
6. Open Actions, then Linux Coursework CI, then the run for your commit. Read the Summary, or download the artifact with `summary.md`, `score.json`, `runs.json` and `artifacts/`.
7. AIM students submit the link to that Actions run through the form linked in the README. Local single-task results do not count.

## Where things are

| Path | What is there |
|---|---|
| [`Problem.pdf`](https://github.com/unnc-aim/aim-2627-linux-coursework/blob/main/Problem.pdf) | The full brief: tasks, interfaces and scoring rules |
| [`README.md`](https://github.com/unnc-aim/aim-2627-linux-coursework/blob/main/README.md) | Setup, repository layout, self-test, submission and FAQ (Chinese) |
| `src/main/` | Nine Bash skeletons to fill in: `q1.sh` to `q8.sh` and `bonus.sh` |
| [`samples/`](https://github.com/unnc-aim/aim-2627-linux-coursework/tree/main/samples) | Static example inputs for reading and practice |
| `samples/README.md` | Explains the samples and how to run a script once by hand |
| `tests/coursework.py` | All public test scenarios, assertions and score weights |
| `tests/skeleton-sha256.json` | Hashes used to recognize unmodified skeletons |
| [`tools/`](https://github.com/unnc-aim/aim-2627-linux-coursework/tree/main/tools) | Test entry point `test.sh` and the instructor training programs |
| `.github/workflows/ci.yml` | GitHub Actions grading workflow |

## Good to know

- To pass, a student needs at least 60 of the 100 required points and every check in Q7 (SSH) and Q8 (service repair and cleanup). Partial credit is given within a task.
- Q5 runs a startup check that may fail on a missing model or unreadable device. The script must record stdout, stderr and the real exit code, then exit normally itself. Q6 uses dpkg without root to install into a private sysroot.
- Student scripts run as a temporary normal user without sudo. The tester itself needs sudo to create accounts and an SSH service, so use the Ubuntu training virtual machine for local runs.
- Input data varies between scenarios and scripts may be run twice. Do not hard-code users, ports, PIDs, paths or package versions, quote paths because they may contain spaces, and make scripts safe to run again.
- CI compares all changes with the first template commit and takes trusted tests from it. Students may change only the answer files and the optional session archive, and must not rewrite Git history.
- An untouched template gives a green CI run with a score of 0, because `exit 77` means not implemented. Once answers are started, CI fails until the pass conditions are met but still shows scores. Check the Summary or `assessment_passed` in `score.json`.
- The README is in Chinese and points to the PDF for exact file formats and scoring. The PDF was not read for this note, so its language is unconfirmed. Plan on translating both for an English-speaking team.
- To reuse it, replace the AIM submission form (hosted on docs.qq.com) and the deadline process. If you edit the brief or tests, do so in your own template before students copy it.
- MIT license. Created on 2026-10-09 and last changed on 2026-10-10. AI help is allowed. All grading tests are public, and the README does not mention a reference solution.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
