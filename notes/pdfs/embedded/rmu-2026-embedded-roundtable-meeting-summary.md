# RMU 2026 Embedded Roundtable: Meeting Summary

<!-- source: https://bbs.robomaster.com/wiki/8348066/1634359 -->
<!-- section: embedded/tutorials -->
<!-- about: Short summary of a 2026 roundtable with a DJI embedded engineer and a second guest on season workflow, training new members, testing and careers. -->

A 2-page summary, dated 2026-02-05, of an RMU 2026 roundtable with two guests, one a DJI embedded engineer who used to compete. It covers season preparation, training new members and careers. The file says parts may be AI-generated, some wording is garbled, and it has no code, figures or test data.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/fd725a62e5ac483ca08831a046e037851770304424268/RMU%202026%20%E6%8A%80%E6%9C%AF%E5%9C%86%E6%A1%8C%EF%BC%9A%E5%B5%8C%E5%85%A5%E5%BC%8F-%E4%BC%9A%E8%AE%AE%E7%BA%AA%E8%A6%81.pdf) · [Forum post](https://bbs.robomaster.com/wiki/8348066/1634359) · 2 pages · 2026

## Key points

- Early in the season, use the time while mechanical members build or repair a robot to write code and debug whatever does not need the robot.
- Add code in small steps so a new fault can be traced to one change. Commit to git regularly so the team can drop back to the last version for testing and driver practice.
- Design control logic around extreme cases and include a fallback for risky states.
- When several projects run at once, make the work visible, rank problems and requests by priority, batch similar problems, and think through coupled tasks in parallel.
- Train new members in three stages: basic concepts and principles, a hands-on demonstration, then self-directed learning inside a real project.
- To cut hardware faults, build a repeatable test setup made of a test platform, test code and test cases.
- For communication driver components, the advice is to use open-source versions maintained by a community. A garbled closing passage appears to say that spares are not enough: learn to locate a fault quickly instead of using blind trial and error.
- Only configuring library functions leaves an engineer easy to replace. Study how open-source frameworks work underneath, then modify them for performance and stability; AI-written code also has to be understood.
- In a resume or interview, present each project as problem, analysis, solution and result. Depth in one area, project originality and accumulated technical know-how are said to matter.
- Competition code mainly has to work, while company code is held to a higher standard: engineers answer for code that damages the architecture or stability. Poor communication can stall a whole project.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Season workflow, version control, fallback design, training new members, test platform |
| 1 | Moving from competition to company work; embedded roles at DJI, including gimbals |
| 2 | Career paths, depth versus breadth, code quality, AI tools, resume screening |
| 2 | Q&A on driver components, graduate study, and locating faults |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
