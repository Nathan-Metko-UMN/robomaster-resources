# The Mythical Man-Month, 20th Anniversary Edition (Chinese translation), shared on the RM forum

<!-- source: https://bbs.robomaster.com/article/5007 -->
<!-- section: team-admin/project-management -->
<!-- about: Chinese edition of Brooks's classic book on why projects run late and how to organize teams, schedules and testing; read the English original instead. -->

Chinese translation of Frederick P. Brooks Jr.'s classic book on managing large software projects (1975, expanded 1995), shared on the RoboMaster forum in 2018. It has no RoboMaster content. English readers should get the original English edition instead of this PDF.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201811/10/164431xwopg0d8eihd228q.attach/%E4%B8%AD%E6%96%87%E7%89%88-%E4%BA%BA%E6%9C%88%E7%A5%9E%E8%AF%9D20%E5%91%A8%E5%B9%B4%E7%BA%AA%E5%BF%B5%E7%89%88.pdf) · [Forum post](https://bbs.robomaster.com/article/5007) · 218 pages

## Key points

- Brooks's Law: adding people to a late project makes it later. New members need training from experienced ones, work must be split again, and communication grows. Relevant when a robot is behind before a review.
- Pairwise communication grows as n(n-1)/2, so people and months are not interchangeable unless tasks need no coordination.
- Brooks's schedule rule: 1/3 planning, 1/6 coding, 1/4 component test and early system test, 1/4 full system test. About half the time goes to testing, and too little system test time is called a disaster.
- Conceptual integrity is his top design goal: one person or a small like-minded group should own the architecture, while others own implementation.
- Surgical team model: one lead designs and writes the core work, a deputy knows all of it, and specialists support them. A team of ten then builds what one or two minds designed.
- Projects slip one day at a time. Use milestones that are clearly done or not done, such as a signed specification or all tests passed, and a critical path (PERT) chart to see which delays matter.
- Integration: test with stand-in components and small sample files, control and log every change, and add one component at a time. Fixing a defect has a 20-50% chance of introducing another.
- Second-system effect: a designer's second system tends to be overbuilt, because ideas held back from the first one all get added.
- 1995 update: Brooks calls the waterfall model wrong and drops his plan to build one version to throw away. He prefers growing a system that always runs, and cites Microsoft teams that rebuild and test every night.
- No Silver Bullet (1986): no single tool or method would give a tenfold gain within ten years, because the hard part is the design itself. He favors buying over building, rapid prototypes, incremental growth and training great designers.

## Where to look

| Pages | Topic |
|---|---|
| 8-12 | Table of contents |
| 18-27 | Man-month myth, schedule split, Brooks's Law |
| 28-33 | Surgical team structure |
| 34-44 | Conceptual integrity and second-system effect |
| 45-60 | Passing on decisions, communication, team organization |
| 61-66 | Effort estimates and productivity data |
| 72-82 | Key documents, planning for change, maintenance |
| 83-96 | Tools, debugging and system integration |
| 97-103 | Milestones, slipping schedules, status reports |
| 104-113 | Program documentation |
| 114-145 | No Silver Bullet and the later reply |
| 146-164 | Short list of every claim in the book, with 1995 comments |
| 165-189 | What Brooks changed his mind about after 20 years |
| 192-204 | Notes and references |
| 205-216 | English-Chinese index |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
