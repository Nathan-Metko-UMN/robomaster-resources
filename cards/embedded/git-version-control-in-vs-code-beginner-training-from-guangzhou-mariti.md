# Git version control in VS Code: beginner training from Guangzhou Maritime University (Nov 2024)

<!-- source: https://bbs.robomaster.com/article/55660 -->
<!-- section: embedded/tools -->
<!-- about: Beginner handout on using Git inside VS Code: commits, rollback, branches, merge conflicts and syncing with a remote repository. -->

A 24-page beginner training handout from the ICEBREAKER robotics lab at Guangzhou Maritime University, dated 2 November 2024. It teaches local commits, rollback, branches and remote push/pull through the VS Code interface instead of the command line. Nothing in it depends on a rule season.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/76aff917c08142e988d23415d5cc3854/vscode_git%E6%9C%AC%E5%9C%B0%E4%BB%A3%E7%A0%81%E7%89%88%E6%9C%AC%E7%AE%A1%E7%90%86%E5%8F%8A%E8%BF%9C%E7%A8%8B%E4%BB%93%E5%BA%93%E4%BF%9D%E5%AD%98.pdf) · [Forum post](https://bbs.robomaster.com/article/55660) · 24 pages · ICEBREAKER, Guangzhou Maritime University

## Key points

- Aimed at new members who back up code by copying project folders. The author budgets about 1.5 hours to learn four skills: commit, roll back, sync with a remote, and create and merge branches.
- Setup is VS Code, Git and the Git Graph extension. Installation is not covered; the last page links to outside tutorials. Git Graph is preferred over the built-in VS Code history view.
- Local workflow: initialize the repository, stage changes with the plus button, write a message, then commit. Git Graph shows an error about loading commits until the first commit exists, which is normal.
- Rollback is done by right-clicking a commit in Git Graph and resetting the branch to it. The guide warns that later commits then vanish from the history, so create a branch unless you are sure you want to discard them.
- Branch demo: create a branch from the current one or from a chosen one, double-click to switch, and right-click to delete or merge. The bold name in Git Graph marks the branch you are on.
- Merge conflicts are resolved with the VS Code choices: keep the current text, take the incoming text, keep both, or compare. The resolved files must then be committed. The merged branch remains available afterwards.
- The remote example uses Gitee, a Chinese host, because GitHub access can be unreliable in China. The author says the same steps carry over to GitHub.
- Common beginner scare: the first pull may report an error because the remote has no branch matching local main. After pushing, the web page may still show master, so switch to main in the branch menu to see the code.
- For firmware projects, track only source code and list build output in a .gitignore file. Teamwork advice is brief: each person finishes and tests their own part, then merges it into the main code.
- Correction for readers: page 10 describes Rebase Branch as jumping to another branch. In Git, rebase replays commits onto another base; switching branches is checkout.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Why use Git, setup and learning goals |
| 3 | Working area, staging area and repository |
| 4-7 | Initialize a repository, interface tour, first commit |
| 8-9 | Rolling back to an earlier commit, with warning |
| 9-14 | Creating, switching and deleting branches |
| 15-16 | Merging and resolving conflicts |
| 17-18 | Creating a remote repository on Gitee |
| 18-23 | Adding the remote, pulling, pushing and checking the result |
| 23-24 | Teamwork, .gitignore and reference links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
