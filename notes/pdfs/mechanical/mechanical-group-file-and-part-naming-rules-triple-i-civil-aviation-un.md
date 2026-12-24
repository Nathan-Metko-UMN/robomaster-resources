# Mechanical group file and part naming rules, Triple i (Civil Aviation University of China), 2025

<!-- source: https://bbs.robomaster.com/wiki/24969388/997969 -->
<!-- section: mechanical/design-skills -->
<!-- about: Short CAD rule sheet covering three-field part names, assembly folder structure, sub-assembly splitting and backups before edits. -->

A 4-page internal rule sheet from the Triple i team at Civil Aviation University of China, dated 2025-11-27. It sets how the mechanical group names CAD parts, sorts assembly folders and backs up files.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ba1c3cd015e04d8d82082d363c1b925f1764226032093/%E6%9C%BA%E6%A2%B0%E7%BB%84%E6%96%87%E4%BB%B6%E5%8F%8A%E5%85%B6%E9%9B%B6%E4%BB%B6%E5%91%BD%E5%90%8D%E8%A7%84%E8%8C%83.pdf) · [Forum post](https://bbs.robomaster.com/wiki/24969388/997969) · 4 pages · Triple i, Civil Aviation University of China · 2026

## Key points

- Part names have three fields joined by hyphens: location, purpose, material. The team's example amounts to "friction wheel-fixing-plate stock".
- The location field follows the robot's main areas, such as gimbal, chassis, motors and referee system. The purpose field says what the part does, for example fixing something or raising it as a spacer.
- The material field mainly separates plate stock, 3D-printed parts and a third class the document calls "C parts" without defining it.
- Every assembly starts with its own clearly named folder, sorted from broad to narrow categories with numbered contents, so a teammate can tell what is inside.
- Large assemblies such as a full robot are split by position or function into sub-assemblies and merged later. Members can then draw in parallel, and later fixes disturb other areas less.
- Inside the CAD assembly, parts are also grouped into named folders in the design tree on the left, which helps reviewers find them. Folders and parts can be dragged into place.
- Before each modification, the existing files are compressed and saved as a backup. The document gives no version numbering scheme, and mentions no PDM or Git.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Part naming format and first folder rules |
| 1-2 | Splitting large assemblies into sub-assemblies |
| 2-4 | Making and sorting design tree folders |
| 4 | Backup before each modification |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
