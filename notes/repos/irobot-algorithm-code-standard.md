# CODE_STANDARD: Git and C++ code standard of the IRobot algorithm group (Xidian University)

<!-- source: https://github.com/IRobot-Algorithm/CODE_STANDARD -->
<!-- section: team-admin/project-management -->
<!-- about: Git commit, folder layout, C++ naming and comment rules of the IRobot algorithm group (Xidian University), with a reusable `.clang-format` file. -->

A written team standard for Git commits, project folder layout, C++ naming, headers and comments, with a matching `.clang-format` file. It comes from the IRobot algorithm group at Xidian University. It contains no robot code, only a README and the format file.

[Repository](https://github.com/IRobot-Algorithm/CODE_STANDARD) · IRobot (Xidian University) · license: not stated · last change 2024-11-07

## What you need

- C++ code base (ROS2 or plain CMake)
- Git
- clang-format, version not stated

## Build and run

1. Copy `.clang-format` from this repository into your own project and format your C++ code with clang-format. The README names the file but gives no command or editor setup.
2. Write commits as `type(scope) : message`, with type one of feat, fix, docs, style, refactor, test, chore. Example: `git commit -m "docs : add email."`
3. Put a `.gitignore` next to the `.git` folder and exclude `.vscode/*`, `build/*`, `install/*` and `log/*`.
4. If a changed `.gitignore` has no effect, commit first, then run `git rm -rf --cached .` and `git add .` so that files are tracked again under the new rules.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/IRobot-Algorithm/CODE_STANDARD/blob/main/README.md) | The full standard: section 1 Git rules, section 2 C++ code rules, section 3 explanation of the clang-format settings |
| [`.clang-format`](https://github.com/IRobot-Algorithm/CODE_STANDARD/blob/main/.clang-format) | Formatter settings for C++, based on Google style with team changes |

## Good to know

- Naming: types in `MyExcitingClass` form, variables in lower case with underscores, class members with a trailing underscore, struct members without one, enum values in upper case. Functions may be `myFunction()` or `my_function()`.
- Files: lower-case names, `.cpp` for sources and `.hpp` for headers. Headers go in `include/package/`, and function bodies stay out of headers unless they fit within 10 lines.
- Header guards follow `<PACKAGENAME>__<FILE>_HPP_`. Include order is system files, other libraries, then project headers. A `.cpp` file that implements a header includes that header first. Only project headers use quotes.
- Comments: nearly every function declaration needs a comment block with `@brief`, `@param` and `@return`; the README gives a template. Simple getters and setters are exempt. Unfinished work is marked with `TODO`.
- Format settings described: 100-column limit, 2-space continuation indent, pointer symbol next to the variable name, opening braces on the same line, constructor initializers broken before the comma, comments not rewrapped.
- ROS2 projects keep the normal ROS2 layout. Other projects use `docs`, `build`, `configure/settings.xml`, `include`, `src`, `CMakeLists.txt` and `README.md`.
- Commit messages must stay within 72 characters (100 is given as an alternative). Commits should be small and frequent, without binaries or editor settings. The examples differ on the space before the colon, so choose one form.
- The README covers no branch, code review or automatic checking rules. It is in Chinese, but the code examples and setting names are readable without translation.
- No license is stated. The README credits Ruan Yifeng's blog for the commit message part and the 2023 IRobot vision group standard. Last change: 2024-11-07.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
