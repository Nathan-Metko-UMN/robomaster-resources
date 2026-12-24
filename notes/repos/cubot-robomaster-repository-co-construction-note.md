# CUBOT Repository Co-Construction Note: team rules for Git and embedded C style

<!-- source: https://github.com/CUBOT-robomaster/Repository_Co-Construction_Note -->
<!-- section: embedded/tutorials -->
<!-- about: CUBOT's one-page team standard for Git branches, commit messages, C naming, header layout and comments, with short GM6020 and M3508 motor code examples. -->

A one-page README from team CUBOT that sets rules for Git branches, commit messages, C naming, header files and comments in its robot firmware. It is a written standard only: there is no firmware, template or tool in the repository, and it is not tied to one robot.

[Repository](https://github.com/CUBOT-robomaster/Repository_Co-Construction_Note) · CUBOT (China University of Mining and Technology) · license: not stated · last change 2025-02-09

## Build and run

1. Branches: keep `main` stable and never edit it directly; it generally only receives merges from `develop`.
2. Create each `feature` branch from `develop`, which holds the latest finished and bug-fixed code. Everyday commits go to the development branch, which the README calls both `develop` and `dev`.
3. Write commits as `type(scope): body`, for example `feat(tasks/chassis): add supercapacitor control module`. Scope is written as project name/module name.
4. Use `feat` or `fix` as the main types. Others: `docs`, `style`, `build`, `refactor`, `revert`, `test`, `perf`, `ci`, `chore`. If a change mixes main and special types, use the main type.
5. Split a commit that touches several modules. For major changes, add a body explaining the earlier state and the reason for the change.
6. Format C code with spaces around operators, a space after each comma in parameter lists, aligned equals signs on adjacent lines, and `Type* name` for pointers.
7. Leave two to three blank lines between function bodies and between declarations, never more than three.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CUBOT-robomaster/Repository_Co-Construction_Note/blob/main/README.md) | The whole repository: branch and commit rules, C naming and spacing rules, header file template, comment style, and a short collaboration log |

## Good to know

- Naming: functions and types use UpperCamelCase (types may end in `_t`) to stand apart from HAL library functions; parameters and globals use lowerCamelCase; macros use UPPER_CASE with underscores.
- Variable naming is not strictly enforced beyond one consistent style. Names should be English, not pinyin. Single letters are banned except `i`, `j`, `k` as local loop variables.
- Released code may not contain commented-out code. Hard-coded values should become named parameters, unused variables should be deleted, and every variable should have a comment.
- Headers hold only macros, types and declarations, with include guards and an `extern "C"` block. File-private items stay in the source file as `static`. Avoid `extern` globals of custom struct types.
- Comments use Doxygen format, but the team does not run Doxygen. Source files get a short `@brief`; headers get full `@note`, `@param` and `@retval` entries.
- Motor constants in the examples: encoder range 0 to 8191 for M3508 and GM6020, M3508 current command limit 16384, GM6020 voltage command limit 30000, and 0.043945 degrees per encoder count (360/8192).
- The GM6020 comment example gives feedback CAN ID 0x205 for motor ID 1 and 0x20B for motor ID 7.
- Nothing enforces the rules: commit messages are typed by hand, and no formatter config, linter or commit hook is included. The README examples also do not always follow its own naming rules.
- No license is stated. The log mentions a separate CUBOT repository, `Framework_Based_on_FreeRTOS`, and says the Gitee mirror key had probably expired by December 2024.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
