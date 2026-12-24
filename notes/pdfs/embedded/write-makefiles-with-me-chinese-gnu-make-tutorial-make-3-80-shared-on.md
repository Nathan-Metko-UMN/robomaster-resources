# Write Makefiles With Me: Chinese GNU make tutorial (make 3.80, shared on a RoboMaster forum)

<!-- source: https://bbs.robomaster.com/article/1705 -->
<!-- section: embedded/tutorials -->
<!-- about: General 75-page Chinese tutorial on writing GNU Makefiles for C/C++, covering rules, variables, functions, options and implicit rules; based on make 3.80. -->

A 75-page general tutorial on GNU make for C/C++ projects, written by a Unix developer and shared in a RoboMaster post. It has no robot content. It is old: it uses make 3.80 on RedHat Linux 8.0, and its outline follows the GNU make manual, so English readers can use that manual instead.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/18/150154nil1lu2deoi8ylr8.attach/%E8%B7%9F%E6%88%91%E4%B8%80%E8%B5%B7%E5%86%99Makefile.PDF) · [Forum post](https://bbs.robomaster.com/article/1705) · 75 pages

## Key points

- Core idea: a rule lists a target, its prerequisites and shell commands. make runs the commands when the target is missing or any prerequisite is newer. Command lines must start with a Tab.
- One example (8 C files, 3 headers) is refined in steps: explicit rules, an object-list variable, then implicit rules that supply the .c file and compile command. A fourth version groups targets by shared header; the author dislikes it because dependencies get hard to read.
- Clean target advice: declare it .PHONY, put a minus sign before rm so errors are ignored, and never place it first, because the first target is the default.
- Header dependencies can be generated: gcc -MM lists only project headers, while -M adds system headers. The tutorial writes one .d file per .c file and includes them in the main Makefile.
- Each command line runs separately, so a cd on one line does not affect the next. Join them with a semicolon. For subfolders, call $(MAKE) -C subdir and use export to pass variables down.
- Variable assignment: = expands late and can loop on itself, := expands at once, ?= sets only if undefined, += appends. With =, the wildcard and shell functions may run an unpredictable number of times, so the tutorial points to := instead.
- Trailing spaces before a # comment become part of a variable's value, which can silently break paths built from it.
- Debugging options: -n prints commands without running them, -p dumps all rules and variables, --debug explains decisions, -w shows directory changes, and --warn-undefined-variables warns about undefined variables.
- Avoid parallel builds (-j) when several ar commands update the same static library, since the archive can be corrupted.
- Watch for typos in the text and code: many placeholders carry a stray semicolon after the angle bracket, and some option names are misspelled. Check syntax against the GNU manual before copying.

## Where to look

| Pages | Topic |
|---|---|
| 1-9 | Compile and link basics, first Makefile, clean rule |
| 9-12 | File names, include, how make runs |
| 12-21 | Rules: wildcards, VPATH, phony targets, static patterns, auto dependencies |
| 21-26 | Commands: echo, errors, nested make, command packs |
| 26-35 | Variables: assignment types, override, target and pattern variables |
| 35-38 | Conditionals |
| 39-49 | Functions: strings, file names, foreach, if, call, origin, shell |
| 49-56 | Running make: exit codes, targets, option list |
| 56-64 | Implicit rules, their variables and chains |
| 64-70 | Pattern rules, automatic variables, suffix rules, search order |
| 70-72 | Updating static libraries with ar |
| 72-75 | Author's closing notes and make developers |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
