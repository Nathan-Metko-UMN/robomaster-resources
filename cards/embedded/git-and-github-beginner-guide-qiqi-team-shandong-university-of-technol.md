# Git and GitHub beginner guide, Qiqi team, Shandong University of Technology

<!-- source: https://github.com/QHaoooLG/Robomaster_QIQI -->
<!-- section: embedded/tutorials -->
<!-- about: Beginner Git and GitHub tutorial from the Qiqi team: install, basic commands, commit, clone and push, with no coverage of branches. -->

A 66-page, screenshot-based first Git tutorial written by a sentry embedded-control developer on the Qiqi team for new members. It covers Windows install, basic shell commands, local commits and pushing to GitHub. File dated December 2024; nothing depends on game rules.

[Chinese PDF](https://raw.githubusercontent.com/QHaoooLG/Robomaster_QIQI/resource/%E5%BC%80%E5%8F%91%E8%80%85%E5%B0%8F%E7%99%BD%E7%9A%84git%E5%85%A5%E9%97%A8%E6%8C%87%E5%8D%97.pdf) · [Repo](https://github.com/QHaoooLG/Robomaster_QIQI) · 66 pages · Qiqi, Shandong University of Technology

## Key points

- Motive: the lab kept versions as piles of .zip files, and some members used no version control at all. The author says this hurt development and made it hard to build on old code.
- The whole workflow is six commands: clone, add, status, commit, push, plus init for a local-only repository. The author recommends every project group on the team work this way through GitHub.
- Branches are left out on purpose, to keep the entry barrier low. Merge conflicts, pull requests and going back to an older version are not taught either, so a team sharing one repository needs a second tutorial.
- A first commit fails with 'Author identity unknown' until user.name and user.email are set. Use the email of your GitHub account, or GitHub will not credit the commits to you.
- Caution: for SSL errors when cloning on Windows, the guide turns off http.sslVerify globally (page 58). That removes certificate checking for every repository; fixing the certificate or proxy setup is safer.
- The author prefers to stage everything at once with 'git add *', though adding single files is shown too. The guide never mentions .gitignore, so build output can easily end up in the repository.
- Error on page 26: the command list moves folders with 'mv -r', but mv has no -r option. Plain 'mv' moves both files and folders.
- The author managed the sentry control code this way and reached 91 commits. The history made it possible to retrace how the robot's code developed.
- The team set up a GitHub organization after seeing that long-established teams had their own code repositories. The plan is to store teaching material, development documents and code there for later members.
- About a third of the pages are installer and sign-up screenshots, including a free accelerator tool for reaching GitHub from China. Readers in the US can skip the accelerator part.

## Where to look

| Pages | Topic |
|---|---|
| 1-8 | Why version control; zip files and cloud drives versus Git |
| 9-21 | Installing Git on Windows, with Linux commands |
| 22-27 | Command line basics: paths, ls, cd, file commands |
| 27-28 | Workspace, staging area, local and remote repository |
| 28-35 | git init, status and add |
| 36-39 | Commit, user identity, log and other commands |
| 40-47 | What GitHub is; access tool for users in China |
| 47-51 | Creating a GitHub account |
| 52-60 | Creating a remote repository and cloning; SSL error |
| 61-64 | Pushing to GitHub |
| 64-66 | Workflow recap, team lessons and GitHub organization plan |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
