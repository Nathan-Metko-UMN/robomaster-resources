# Embedded C/C++ code style guide, JiaoLong (Shanghai Jiao Tong University), 2020

<!-- source: https://github.com/SJTU-RoboMaster-Team/Electronic-control-code-specification -->
<!-- section: embedded/tutorials -->
<!-- about: JiaoLong's 2020 C/C++ style guide for embedded robot code, covering versioning, file layout, naming, comments and class rules, with control algorithm and Git sections left empty. -->

A single README with coding rules for the embedded control group's shared robot framework and per-robot logic. It was drafted by three group members over a weekend and has no code. Several sections are empty, including control algorithms and Git.

[Repository](https://github.com/SJTU-RoboMaster-Team/Electronic-control-code-specification) · Jiaoloong (Shanghai Jiao Tong University) · license: not stated · last change 2020-10-10

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SJTU-RoboMaster-Team/Electronic-control-code-specification/blob/master/README.md) | The whole guide: versioning, file layout, headers, naming, macros, comments, and class, struct and enum rules |

## Good to know

- Versions use a.b.c: a = refactor, assigned by the group; b = generation, raised with group approval, even is unstable and odd is stable; c = sub-version, raised freely. The framework and each robot's logic have separate versions. Changes are logged in `UpdateHistory.md`.
- Related functions share one .c/.h pair, with UpperCamelCase file and folder names and `Src` and `Inc` subfolders. The main config sits in `BoardConfig`, module configs are named `XXX_Config.h`, and a module's umbrella header is `XXX_All.h` or `.hpp`.
- Headers start with a file banner, then includes, then six marked parts: pin map, constants, types, specific init configuration, external variables, APIs. The promised full header example was never added.
- Naming: variables lowerCamelCase; functions and classes UpperCamelCase; macros, global constants and enum values ALL_CAPS. Struct types end in `_t` and enum types in `_e`. Private members are accessed through `Get`/`Set` functions.
- The guide prefers functions over macros and `inline constexpr` for constants, for example `inline constexpr uint32_t CROSS_MOVE_SPEED = 10;`. Inline variables need C++17, so check your compiler before copying this.
- `new` is strictly forbidden in classes; the reason given is that the default heap/stack is small. Constructors stay short, setup goes in `Reset` or `Init`, and each object does its work through a `Handle` function.
- Data flow rule: modules should read inputs rather than have others write into them. For example, chassis motor targets are set in the chassis class, not in the remote control class.
- Framework functions need a Doxygen-style comment with `@brief`, `@param` and `@return`. Important or hard functions also need `@author`. Key steps get `//` comments that a mid-level member can follow.
- The control algorithm, Git and static global variable sections are headings only. No formatter or linter config is included, no license is stated, and the last change was 2020-10-10.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
