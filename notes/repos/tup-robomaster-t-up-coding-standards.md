# T-UP Coding Standards: C++, Python and ROS 2 style rules, TUP team, 2026

<!-- source: https://github.com/tup-robomaster/T-UP-Coding-Standards -->
<!-- section: team-admin/knowledge -->
<!-- about: Coding standard of the TUP team (Shenyang Aerospace University) for C++, Python and ROS 2: formatting, naming, project layout, Git workflow and code review rules. -->

House coding standard of the TUP robotics club at Shenyang Aerospace University, dated 2026-04-30. It covers formatting, naming, C++ practice, project folder layout, Git workflow and review. It is a document with example pictures, not robot code.

[Repository](https://github.com/tup-robomaster/T-UP-Coding-Standards) · HTML · TUP (Shenyang Aerospace University) · 2026 · license: not stated · last change 2026-04-30

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tup-robomaster/T-UP-Coding-Standards/blob/main/README.md) | Full text of the standard, in Chinese, with example pictures |
| [`pic/`](https://github.com/tup-robomaster/T-UP-Coding-Standards/tree/main/pic) | Picture folder, apparently the example screenshots used in the text |
| (two files with Chinese names) | The coding standard as one Markdown file and one HTML file, both in the top folder |

## Good to know

- Format: UTF-8 files with LF line endings, 2-space indents, no tabs, lines of 60 characters at most, and one blank line between functions, classes and code blocks.
- Naming: `snake_case` for files, folders, variables and namespaces; trailing underscore for class members (`chassis_power_`); `TARGET_VALUE` style for constants and macros; `LidarData` style for types; `findArmor` style for functions.
- C++ rules: C++11 or later, smart pointers over raw pointers, `const` over macros, `#ifndef` include guards, no `using namespace std;`, K&R braces even around single statements, and pointer or reference symbols next to the type. Comparisons put the literal value on the left.
- Structure limits: functions of 80 lines at most, namespaces nested 3 levels at most, and globals avoided or made `static` with a comment. Control logic, hardware drivers and ROS 2 communication need error handling.
- Comments: every code file starts with a header giving function, author, creation date and change history. Functions need documentation in the header file covering purpose, parameters, return value and error cases. Key logic and complex algorithms need inline comments.
- Project layout: `src/` split into `driver/`, `algorithm/` and `utils/`, plus `config/`, `tests/`, `3rdparty/`, `assets/` and `logs/`. ROS 2 workspaces follow the official layout.
- Git: no direct commits to `main`/`master`; work in `feature/name` branches and merge to `dev` by pull request. Commit types: feat, fix, docs, style, refactor, test. Never commit `build/`, `log/` or `install/`. Build and test locally before committing; the group lead reviews before merging.
- The file list shows no formatter or linter configuration such as `.clang-format`, so a team adopting these rules must write its own to enforce them.
- No license is stated. The text is Chinese only, and many rules rely on example pictures that were not viewed for this note.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
