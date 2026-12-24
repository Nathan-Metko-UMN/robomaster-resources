# Algorithm Group Mid-Term Review Rules for Trainees, v0.1 (HFUT vision training, 2026)

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: team-admin/training -->
<!-- about: Mid-term review rules for algorithm group trainees: a C++/CMake project with Git history, a 100-point scoring sheet and bonus items. -->

Rules and scoring sheet for the mid-term review of algorithm group trainees, from a repository named hfut_rm_vision_training_materials (2026 season). Each trainee builds and publishes one C++ project on any topic. It tests software engineering habits, not vision skills.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/%E7%AE%97%E6%B3%95%E7%BB%842026%E4%B8%AD%E6%9C%9F%E8%80%83%E6%A0%B8.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 10 pages · Hefei University of Technology (HFUT), inferred from the repository name · 2026

## Key points

- The review counts for 10 to 20% of the total training grade, with the exact weight set at final scoring. Projects were due 14 December 2025 as a public repository link; GitLab or Gitee is accepted if GitHub registration fails.
- The topic is free: a tool, simulator, text processor, path planner, small database, game or interpreter all qualify. Project size is not a main grading factor.
- Code minimums: at least two classes with real methods, at least one holding internal state, and at least one inheritance, composition or aggregation relationship. Putting all logic in main.cpp is not allowed.
- The project must build with CMake, using separate src and include folders. Splitting reusable code into a library target that the executable links to is recommended. It must run without unhandled crashes and give visible output.
- The README must cover purpose, features, folder layout, and build and run steps. Main classes and public interfaces need comments that explain logic instead of repeating the code.
- Git history must show real development: at least 5 meaningful commits (more than 5 for full marks), each with one purpose where possible and a clear message that matches the change. The feat/fix/refactor/docs message style is recommended.
- Scoring out of 100: code and object-oriented design 40, CMake and structure 20, README and comments 20, Git use 20. Each line item is worth 10 points, with short descriptions for 0, 5 and 10.
- Up to 10 bonus points: unit tests +3, automated builds or tests with GitHub Actions +3, extra design documents or diagrams +2, demo video +2.
- Trainees may consult open-source projects and use AI tools such as ChatGPT, but must write the main functions themselves and defend the project at the final team entry review. Failing to answer questions about it can reduce the score to 0.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Purpose, grade weight, what to submit, deadline |
| 2-3 | C++ class and modularity requirements |
| 3-5 | CMake setup and folder structure |
| 5-6 | README and comment requirements |
| 6-7 | Git commit rules and message examples |
| 7-8 | Build and run requirements, topic ideas |
| 8-10 | Scoring sheet |
| 10 | Bonus points, AI tool policy, project defense |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
