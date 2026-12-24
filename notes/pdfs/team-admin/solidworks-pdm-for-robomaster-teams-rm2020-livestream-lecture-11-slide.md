# SolidWorks PDM for RoboMaster Teams: RM2020 Livestream Lecture 11 Slides (Zhongdian Keji)

<!-- source: https://bbs.robomaster.com/wiki/697214/7058 -->
<!-- section: team-admin/project-management -->
<!-- about: Lecture slides introducing SolidWorks PDM for RoboMaster teams: vault folders, part libraries, permissions, check-in/check-out and web review. -->

Slides from an official RoboMaster 2020 online lecture (21 February 2020) by a trainer from a SolidWorks reseller. They introduce SolidWorks PDM, a shared CAD vault with version control, as a team tool. It is a feature overview with a vendor's viewpoint, not a setup guide.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202002/23/173753c5npl98uunsi1sg4.attach/RM2020%20%E7%9B%B4%E6%92%AD%E9%97%B4%E7%AC%AC%E5%8D%81%E4%B8%80%E6%9C%9F%20PDM%E6%95%B0%E6%8D%AE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F.pdf) · [Forum post](https://bbs.robomaster.com/wiki/697214/7058) · 26 pages · 2020

## Key points

- Problems it targets: nobody is sure which 3D file is correct, which is newest or where it is stored; remote design review is awkward; sorting out file references eats time; and working alongside other designers is hard.
- Suggested vault layout: one folder per team department, then a top-level product directory structure, then a directory for each product series.
- Keep three shared part libraries: standard parts sorted by part type, common parts sorted by general product features, and bought-in parts sorted by product category.
- Only a library manager should edit the shared libraries. Designers just insert parts from them, so everyone works from the same components in the same design environment.
- PDM stores working versions and formal revisions with rollback, builds a bill of materials for each version, compares structures between versions, and shows where a part is used. File links survive moving or renaming.
- Permissions come in two layers. Static ones set folder access by department, group or person; dynamic ones change who can view or revise a file at each stage of a release workflow.
- Workflows are drawn in a graphical editor and can differ by department, project or product, so a review can run as a closed loop.
- Check-out, check-in, get latest version, change state and where-used search sit inside the SolidWorks window. Task pane icons show status: pencil for modified, green for saved, grey for checked in.
- A web client lets members log in remotely to search files, preview them and review designs, with the review records stored in the system.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Common data problems and the SolidWorks platform overview |
| 8-10 | Team vault structure, version features and part libraries |
| 12-13 | Workflows, static and dynamic permissions |
| 15-19 | PDM inside SolidWorks: menus, status icons, previews |
| 21-24 | Web client: login, preview, search, remote review |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
