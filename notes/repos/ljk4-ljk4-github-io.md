# ljk4 blog: robotics student's notes on RoboMaster auto-aim, dart and engineer work

<!-- source: https://github.com/ljk4/ljk4.github.io -->
<!-- section: community/blogs -->
<!-- about: Chinese-language student blog with 36 posts, five on RoboMaster: auto-aim number classifier and corner correction, vision system choices, auto-aim changes, and dart and engineer group work. -->

Source of a personal blog by a robotics engineering student. 5 of its 36 posts cover RoboMaster: two on auto-aim, one on the vision system, and one each on dart and engineer group work. It is reading material, not robot code. The team is not named in the README.

[Repository](https://github.com/ljk4/ljk4.github.io) · Shell · license: MIT · last change 2026-11-13

## What you need

- To read: a web browser; posts are published at ljk4.github.io
- To build the site: Linux or macOS, x86_64 or arm64 (prebuilt Ruby is used on these)
- Bash, Git, curl, tar, xz, a SHA-256 checking tool and HTTPS certificates
- Jekyll with jekyll-theme-chirpy v7.4+; Ruby and gems are installed through mise

## Build and run

1. To read only, open https://ljk4.github.io or the article links in `README.md`. No build is needed.
2. To build a local copy, run `./tools/bootstrap.sh` once. It installs Ruby, Bundler and the gems into `.local/` inside the repository.
3. Start the local web server with `./tools/run.sh`.
4. Build and check the site with `./tools/test.sh`.
5. Optional: run `source tools/activate.sh` to use the project environment in the current shell.
6. To uninstall the local environment, delete `.local/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ljk4/ljk4.github.io/blob/main/README.md) | Dated list of all 36 posts with links, plus local build steps |
| [`_posts/`](https://github.com/ljk4/ljk4.github.io/tree/main/_posts) | Blog posts; the standard Jekyll location for article source |
| [`assets/`](https://github.com/ljk4/ljk4.github.io/tree/main/assets) | Site assets |
| [`_tabs/`](https://github.com/ljk4/ljk4.github.io/tree/main/_tabs) | Site tab pages used by the Chirpy theme |
| [`_config.yml`](https://github.com/ljk4/ljk4.github.io/blob/main/_config.yml) | Jekyll site configuration |
| [`tools/`](https://github.com/ljk4/ljk4.github.io/tree/main/tools) | Scripts to install, run, test and activate the local site environment |
| [`LICENSE`](https://github.com/ljk4/ljk4.github.io/blob/main/LICENSE) | MIT license text |

## Good to know

- This note is based on the README and the top-level file list. The posts were not read, so their methods, results and depth are unknown here.
- Auto-aim posts: number classifier optimization and corner correction (2025-08-01), and an account of auto-aim improvements (2026-03-01).
- Vision system post (2025-09-01): moving from 6D pose estimation to a traditional approach, described as engineering practice.
- Dart group and engineer group posts (both 2026-03-01) are titled as personal experience accounts. The README does not mention CAD, firmware or datasets for them.
- Related non-RoboMaster posts cover UR5e and PUMA560 arm kinematics, simulated arm grasping, ROS with MoveIt, arm singularities, YOLO, and Docker with WSL.
- The README is in Chinese and mentions no English version, so expect to use browser translation.
- The repository is MIT licensed. The README does not say whether the article text has separate terms.
- GitHub lists Shell as the main language. The build commands shown are for the website, not for a robot.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
