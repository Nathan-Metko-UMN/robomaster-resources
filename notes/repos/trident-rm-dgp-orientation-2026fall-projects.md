# DGP Orientation projects: software recruiting take-home (HTTP text service), fall 2026

<!-- source: https://github.com/trident-rm/DGP-Orientation-2026fall-projects -->
<!-- section: team-admin/recruiting -->
<!-- about: Fall 2026 take-home project for RoboMaster software applicants: complete and test an HTTP text service in Python or Rust from starter code and a shared protocol. -->

Take-home project for applicants to a RoboMaster software group in fall 2026, published by the GitHub account trident-rm. Applicants read starter code and a protocol, teach themselves what they lack, complete an HTTP user text service in Python or Rust, and write tests. The README describes no robot code.

[Repository](https://github.com/trident-rm/DGP-Orientation-2026fall-projects) · Rust · license: MIT · last change 2026-09-23

## What you need

- Python or Rust toolchain, depending on the route (versions not given in the main README)
- Git and a GitHub account

## Build and run

1. Read `common/preface.md` for what is assessed and how to choose how much to finish.
2. Do the Git and GitHub exercise in `common/git-github.md`.
3. On GitHub, use the repository as a template to create a personal repository, and do all work there with a natural commit history.
4. Read `common/tasks.md` for the workflow, route choice, task levels and order of work.
5. Open `projects/python/README.md` or `projects/rust/README.md`, follow the development notes and run the starter code.
6. Pick a matching reference program with `common/reference-programs.md`, then implement and check the tasks one at a time against it.
7. Finish with the review questions in `common/self-check.md`.

## Where things are

| Path | What is there |
|---|---|
| `common/preface.md` | Assessment focus, how to choose scope, and how to study |
| `common/tasks.md` | Shared task description: workflow, routes, task levels, starting features, verification |
| `common/protocol.md` | Protocol for both routes: HTTP interface, state, input limits, concurrency, lifecycle |
| `common/reference-programs.md` | How to download, choose by platform, version-match and run the reference programs |
| `common/git-github.md` | Git and GitHub learning task |
| `common/self-check.md` | Self-check on concepts and engineering understanding |
| `projects/python/README.md` | Python route: toolchain, run commands, code entry points |
| `projects/python/learning.md` | Python study guide and how to search the official documentation |
| `projects/rust/README.md` | Rust route: toolchain, run commands, code entry points |
| `projects/rust/learning.md` | Rust study guide and how to search the official documentation |

## Good to know

- The main use for another team is as a model for its own software recruiting task. Nothing in the README covers auto-aim, embedded control or any other robot function.
- Both routes share one protocol and one set of requirements in `common/`. The language folders cover what differs: development notes, study guides and startup differences.
- The index entry describes the work as an HTTP client plus an async server, with Python aimed at beginners and Rust at experienced applicants.
- Exact build and run commands are not in the main README. They are in the README of each language route, which was not read for this note.
- The main README is in Chinese, so expect to translate the task documents before giving them to English-speaking applicants.
- The license is MIT, which allows reuse and changes if the copyright and license notice are kept.
- The full team name is not stated. The repository was created on 2026-09-17 and last changed on 2026-09-23.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
