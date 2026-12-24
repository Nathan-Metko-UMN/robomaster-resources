# RMU 2026 Roundtable: Software and Custom Client Session, Meeting Minutes

<!-- source: https://bbs.robomaster.com/wiki/8348066/1316488 -->
<!-- section: embedded/referee-ui -->
<!-- about: Minutes of a December 2025 roundtable on the RoboMaster custom client: scope, data link limits, workflow, framework choices and software careers. -->

Three-page minutes, dated 2025-12-19, of the software and client session of the RMU 2026 technical roundtable. A guest expert explains the new custom client topic, and DJI client software careers are covered. The file warns that parts may be AI-generated, and some tool names are garbled.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f5aa8f1acdf5401cb86c14a12342df7d1770303474226/2026%20%E6%8A%80%E6%9C%AF%E5%9C%86%E6%A1%8C%EF%BC%9A%E8%BD%AF%E4%BB%B6&%E5%AE%A2%E6%88%B7%E7%AB%AF-%E4%BC%9A%E8%AE%AE%E7%BA%AA%E8%A6%81.pdf) · [Forum post](https://bbs.robomaster.com/wiki/8348066/1316488) · 3 pages · 2026

## Key points

- Why the rule exists: the contest covered software less than other smart hardware contests do. The custom client gives teams room to design the interaction that best suits their robot and operator.
- Suggested scope: treat the custom client as a supplement to the official client that smooths operator interaction, not as a full replacement.
- On the limited data link: send information that helps the operator decide, not HD video. The model is a Tesla-style display of already recognized objects, with the operator acting like a commander in a strategy game.
- Effort: a simple client can be built fairly quickly, but a full-featured one is expected to take several seasons of iteration.
- If hardware is late, split the work: build the base components that do not depend on it first, and use simulation or mock data for unit tests and development.
- Suggested workflow: collect needs, filter and rank them, design the protocol and data fields, plan tests, prototype the layout, then schedule, build, test, accept and release. The product manager takes the user's view and keeps the process on track.
- Tool choice is left open. Options named include Qt, WPF, JavaFX, GTK, SwiftUI, Compose Multiplatform, SDL, LVGL, Unity and Unreal Engine; Python, JavaScript or Java are offered as starting languages.
- Beginners can start with UI/UX design and software prototyping, using mature design systems such as Google's Material Design and Apple's Human Interface Guidelines.
- For fast results, the session recommends a web-based client written with AI coding help, citing quick interface prototypes and good compatibility.
- Team structure: software groups often have little contact with the mechanical and vision groups, so the session suggests rethinking the development process and settling technical plans together.
- Open items at the time: the official client source had not been released, and referee system image problems were referred to technical support.
- Check the copyright of any images, fonts and sound effects used in a custom client. Related reference files were to follow through official channels.
- Career advice: go deep on one platform before cross-platform or full-stack work, and present contest software by breadth, depth, problem solving and teamwork. Moving from mechanical engineering to software is considered realistic.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Purpose of the custom client, software workflow, data link limits, late hardware, learning path, desktop frameworks |
| 1-2 | Game engine and front-end choices |
| 2 | DJI client team careers, AI and client jobs, Unity, web approach, copyright, follow-up items |
| 3 | Only the notice that parts may be AI-generated |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
