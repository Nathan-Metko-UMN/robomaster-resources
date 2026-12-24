# GNU make Chinese Manual (make 3.8, 2004), shared on the RoboMaster forum

<!-- source: https://bbs.robomaster.com/article/1705 -->
<!-- section: embedded/tools -->
<!-- about: Chinese adaptation of the GNU make 3.8 manual covering rules, variables, functions, options and common errors; general Linux reference, not RoboMaster-specific. -->

A 218-page Chinese adaptation of the GNU make "info make" manual, with the translator's own advice and examples. Cover dated 2004, afterword 2006, written for make 3.8; the forum file is from 2015. It has no RoboMaster content, and English readers can use the official GNU make manual instead.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/18/150145okr0crznfomabdkq.attach/GNU%20make%E4%B8%AD%E6%96%87%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/article/1705) · 218 pages

## Key points

- Worth opening mainly if a Chinese-speaking teammate wants a make reference. It follows the English GNU manual closely, and the additions are the translator's comments and work experience.
- Rebuild logic: a target is rebuilt when it is missing or older than any prerequisite. Order-only prerequisites are the exception: a change in them does not force a rebuild.
- Command lines must begin with a Tab. The error chapter blames the common missing-separator failure on editors, mostly Windows ones, that insert 4 or 8 spaces instead.
- Each command line runs in its own shell, so a cd on one line does not affect the next. Put dependent commands on one line, as in: cd subdir && $(MAKE).
- Declare clean and similar targets as .PHONY. Otherwise a file named clean in the folder makes the target look up to date and the delete command never runs.
- The author prefers := over = in complex Makefiles. The = form expands late, can loop forever if it refers to itself, and is harder to predict.
- Wildcards are not expanded in variable definitions, so objects = *.o fails with a missing-rule error once the .o files are deleted. Use the wildcard function to list the .c files, then swap .c for .o to get the object list.
- Header tracking: have the compiler generate one .d dependency file per source file and include them all, so a header edit rebuilds the right objects.
- For subfolders, use phony targets that call $(MAKE) -C instead of a shell loop. A loop needs its own error check, which stops working under -k, and it cannot build folders in parallel.
- Useful debug options: -n prints commands without running them, -p dumps all rules and variables, -k continues after errors, and --warn-undefined-variables flags undefined names.

## Where to look

| Pages | Topic |
|---|---|
| 3-12 | Table of contents |
| 16-26 | First Makefile example, automatic rules, clean |
| 29-39 | File naming, include, how make reads a Makefile |
| 40-54 | Rule syntax, wildcards, directory search |
| 54-62 | Phony and special targets |
| 64-71 | Static pattern rules, automatic header dependencies |
| 71-90 | Commands: echo, parallel runs, errors, recursive make |
| 90-115 | Variables: assignment types, override, per-target values |
| 115-120 | Conditionals |
| 121-143 | Built-in functions |
| 143-157 | Running make and command-line options |
| 157-181 | Implicit rules, pattern rules, automatic variables |
| 182-186 | Static libraries |
| 191-210 | Makefile conventions, install folders, standard targets |
| 210-213 | Common error messages and causes |
| 213-217 | Index of directives, functions and variables |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
