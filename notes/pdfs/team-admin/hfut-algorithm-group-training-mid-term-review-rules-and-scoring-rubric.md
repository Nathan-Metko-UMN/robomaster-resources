# HFUT algorithm group training: mid-term review rules and scoring rubric, 2026 season (v0.1)

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: team-admin/training -->
<!-- about: Mid-term review rules and 100-point rubric for algorithm group trainees: one C++ project with classes, CMake, README and clean Git history. -->

Rules for the mid-term review of trainees in a RoboMaster algorithm (vision) group, taken from the HFUT vision training repository. Each trainee builds and publishes one C++ project, graded on engineering habits, not on vision knowledge.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/%E7%AE%97%E6%B3%95%E7%BB%842026%E4%B8%AD%E6%9C%9F%E8%80%83%E6%A0%B8.ver.0.1.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 10 pages · Hefei University of Technology (HFUT) · 2026

## Key points

- The review tests coding, project structure, documentation and Git habits from the first half of training. It counts for 10 to 20% of the total grade, with the exact weight fixed later.
- The topic is free: tools, simulators, path planning, a small database, game logic or a simple interpreter all qualify. Project size is not a main grading factor.
- Minimum C++ content: at least two real classes with methods, at least one class holding state, and at least one relationship such as inheritance, composition or aggregation. Putting all logic in main.cpp is not allowed.
- CMake is mandatory, with separate src and include folders. The recommended pattern builds the modules as a library target and links a thin executable to it. The program must compile, run without unhandled crashes and give visible output.
- Git history must show development: at least 5 meaningful commits, each with one purpose and a message that matches the change. The rubric gives full marks only for more than 5. Prefixes feat, fix, refactor and docs are recommended.
- The 100 points split into 40 for code and object-oriented design, 20 for CMake and structure, 20 for README and comments, and 20 for Git. Each sub-item is worth 10 points, with short descriptions for 0, 5 and 10.
- Up to 10 bonus points: 4 for unit tests (GoogleTest, Catch2 or self-written), 4 for extra documents such as design notes or diagrams, and 2 for a demo video.
- AI tools and third-party libraries are allowed, but trainees must understand the code, list the libraries in the README and write the main functions themselves.
- Trainees explain and defend the project at the final team-entry review. Failing to answer questions about the code can raise doubt about who wrote it and lead to a score of 0.
- Submission was a public repository link, due 14 December 2025. GitLab or Gitee is accepted if GitHub is unavailable, but an unreachable link counts as not submitted. Extra projects in any language are not scored here but may help in the later team-entry review.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Purpose and grade weight |
| 2 | What to submit, how, and deadline |
| 2-3 | C++ and class requirements |
| 3-4 | CMake requirements with examples |
| 5 | Folder structure |
| 5-6 | README and comment rules |
| 6-7 | Git commit rules |
| 7 | Build and run requirements, topic ideas |
| 8-9 | Scoring rubric and bonus points |
| 9-10 | Other rules: AI tools, libraries, oral defense |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
