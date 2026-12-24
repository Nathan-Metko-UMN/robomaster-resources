# Write Makefiles with Me: a Chinese GNU make tutorial (2015 PDF, for make 3.80)

<!-- source: https://bbs.robomaster.com/article/1423 -->
<!-- section: embedded/tutorials -->
<!-- about: Chinese 75-page tutorial on GNU make 3.80 for C/C++ builds: rules, variables, functions, header dependencies, nested builds and debugging options. -->

A 75-page Chinese tutorial on GNU make for C/C++ projects, shared in a Linux video course post. It is general programming material, not tied to a robot or season. The PDF is dated 2015, but the text targets make 3.80 on RedHat Linux 8.0, so check details against the current GNU make manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/22/094448y99xbum4n1f1m0t9.attach/%E8%B7%9F%E6%88%91%E4%B8%80%E8%B5%B7%E5%86%99%20Makefile.pdf) · [Forum post](https://bbs.robomaster.com/article/1423) · 75 pages · not stated

## Key points

- The core idea: a target is rebuilt when it is missing or when any prerequisite is newer than it. Command lines under a rule must start with a Tab. The author treats the rest of make as detail built on this rule.
- One example project (8 C files, 3 headers) is refined in stages: every rule written out, then an object-list variable, then make's built-in .c to .o rule, then dependencies grouped by header. The author dislikes the last style because it is hard to see what each file depends on.
- Clean targets: declare clean as .PHONY so a file with that name cannot block it, prefix rm with a minus sign so errors are ignored, and keep it away from the top, because the first target is the default.
- Header tracking: let the compiler list the headers, save one .d file per source, and include those files in the main Makefile. With GCC use -MM, since -M also lists the standard library headers.
- Variables: = expands late and may refer to values defined further down, which risks endless recursion and slow function calls. := uses only what is already defined. ?= sets a value only if none exists, and += appends.
- Common trap: each command line runs separately, so a cd on one line does not affect the next. Join them with a semicolon. A trailing comment after a variable value can also leave unwanted spaces in a path.
- Multi-folder projects: the top Makefile calls make in each subfolder with $(MAKE) -C. Variables set in the top Makefile must be exported to reach the lower level; command-line ones pass down by default. Exported values do not override those set in the lower Makefile unless -e is used.
- Debugging: -n prints commands without running them, -p dumps all rules and variables, --debug has several detail levels, -w shows directory changes, and --warn-undefined-variables flags undefined names. Pages 49 and 55 disagree on the exit codes for -q, so check the official manual.
- Avoid parallel builds (-j) when several ar commands update the same static library, because the archive can be corrupted.
- An English reader can get the same material from the official GNU make manual: the author says the outline follows it, with work experience added. The code samples here are readable without Chinese, but some contain stray semicolons after angle brackets.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Why make matters; compiling and linking |
| 3-9 | Worked example, simplified step by step |
| 9-12 | File names, include, how make runs |
| 12-19 | Rules, wildcards, search paths, phony targets, static patterns |
| 19-21 | Automatic header dependencies |
| 21-26 | Commands, error handling, nested make |
| 26-35 | Variables and assignment operators |
| 35-38 | Conditionals |
| 39-49 | Functions for text, file names, loops and shell |
| 49-52 | Running make, standard target names, dry runs |
| 52-56 | Command-line option list |
| 56-64 | Built-in rules and their variables |
| 64-70 | Pattern rules, automatic variables, suffix rules |
| 70-72 | Static library archives |
| 72-75 | Author's closing notes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
