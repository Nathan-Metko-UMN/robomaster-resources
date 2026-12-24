# C Programming Lab Manual (April 2024), from the HFUT RoboMaster vision training repo

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: learning/embedded-courses -->
<!-- about: Beginner C lab manual with ten exercises using Code::Blocks, shared in an HFUT RoboMaster vision training repository; no robot content. -->

A 30-page beginner C lab manual with ten exercises, dated April 2024; no author is named. It sits in a vision training repository whose name points to HFUT (Hefei University of Technology). It is general coursework with no RoboMaster, robot or microcontroller content.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/C%E8%AF%AD%E8%A8%80%E7%A8%8B%E5%BA%8F%E8%AE%BE%E8%AE%A1%E5%AE%9E%E9%AA%8C%E6%8C%87%E5%AF%BC%E4%B9%A6-20240408%E7%89%88.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 30 pages · Hefei University of Technology (HFUT), inferred from the repository name

## Key points

- Ten labs in order: IDE setup, data types and operators, branches, loops, 1D arrays, 2D arrays, strings, pointers, functions, and small applications built from functions. Structs, file I/O, dynamic memory and bit operations have no lab.
- The toolchain is Code::Blocks 20.03 with the bundled MinGW compiler (145 MB installer). Lab 1 covers install, project creation, build versus run, breakpoints, stepping and the Watches window.
- Two setup traps: installing outside the default folder can leave the compiler undetected until you set its path under Settings > Compiler, and project paths must not contain Chinese characters.
- Each lab has a goal, tasks, discussion and follow-up questions; all but Labs 8 and 10 also list cautions. No answer key is included, so a trainer must prepare solutions for the fill-in-the-blank programs.
- Tasks that would reuse well for new members: a text adventure with at least 3 endings, and a password lock that opens after 2 correct entries in a row and exits after 5 wrong ones in a row.
- Harder tasks include 10 rows of Pascal's triangle, matrix transpose, joining strings without strcat, recursive factorial, LCM of 5 integers, and finding perfect and amicable numbers up to 30,000.
- Useful cautions for beginners: fix the first compiler error and rebuild, read warnings, do not put & before a string array name in scanf, give every recursion a stop condition, and limit global variables.
- Check the listings before handing them out. Some have typos that stop compilation, such as a colon or parenthesis in the wrong place (pages 17 and 28) and a missing semicolon (page 27).
- Our remark: the code style is dated. Many samples use void main and gets(), which was removed from the language in C11, so teach int main and fgets instead.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Purpose, preparation, lab steps and report format |
| 3-11 | Lab 1: Code::Blocks install, compiler path, build and debugging |
| 12-13 | Lab 2: data types, operators, type conversion |
| 14 | Lab 3: if, if-else, switch |
| 15 | Lab 4: for, while, do-while |
| 16-17 | Lab 5: 1D arrays, sorting, primes |
| 18-21 | Lab 6: 2D arrays, Pascal's triangle, matrix transpose |
| 22-24 | Lab 7: character arrays and strings |
| 25-26 | Lab 8: pointers |
| 27-29 | Lab 9: functions, static variables, recursion |
| 30 | Lab 10: small programs built from functions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
