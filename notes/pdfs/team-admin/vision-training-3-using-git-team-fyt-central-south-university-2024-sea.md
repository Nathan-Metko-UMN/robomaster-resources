# Vision Training 3: Using Git, Team FYT, Central South University (2024 season)

<!-- source: https://github.com/CSU-FYT-Vision/Vision-Tutorial -->
<!-- section: team-admin/training -->
<!-- about: Short beginner Git handout for new vision group members: setup, commits, branches, merge requests, submodules and homework. -->

A 4-page Git handout from the 2024-season vision training set of Team FYT, Central South University, dated December 2023. It is a commented command list for new vision group members, from installing Git to submodules, and ends with homework.

[Chinese PDF](https://raw.githubusercontent.com/CSU-FYT-Vision/Vision-Tutorial/main/%E8%A7%86%E8%A7%89%E5%9F%B9%E8%AE%AD3-git%E7%9A%84%E4%BD%BF%E7%94%A8.pdf) · [Repo](https://github.com/CSU-FYT-Vision/Vision-Tutorial) · 4 pages · Team FYT, Central South University · 2024

## Key points

- Scope is beginner Git on Linux with the apt package manager: install, set name and email, create or clone a repository, stage, commit, push. English Git tutorials cover the same commands, so the main value is seeing what one team expects recruits to know.
- Two ways to avoid typing passwords are listed: Git's credential store helper and an SSH key. Our caution: the store helper keeps credentials in plain text on disk, so SSH is the safer choice on shared team computers.
- Team workflow: change code on a dev branch, push that branch, then open a merge request (called MR on Coding, PR on Gitee and GitHub) and wait for someone else to approve it.
- For forks, it advises working on a dev branch as well, because the original repository may be updated in the meantime. The last page also lists commands to add, initialize and update submodules, and .gitignore patterns for single files, file types and build folders.
- Rollback is shown with a hard reset to a commit ID or a HEAD offset; the soft option undoes only the commit. Our caution: a hard reset also discards uncommitted changes to tracked files.
- Homework: join the team's training organization on Gitee, create a personal branch, use real names, and practice pushing and merging. Later assignments are handed in through Git. The main warning is to check the branch before each push so nobody's code is overwritten.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Tutorial links, installation, name and email setup |
| 2 | Password-free login, creating or cloning a repository, commit and push |
| 3 | Rollback, branches, merge requests |
| 4 | Fork pull requests, submodules, .gitignore patterns, homework |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
