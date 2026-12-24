# C in Three Weeks: beginner handbook, HFUT RoboMaster vision training (January 2026)

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: learning/embedded-courses -->
<!-- about: A 21-day beginner C course from HFUT's RoboMaster vision training, with daily tasks, GCC, GDB, Make and CMake, and two small projects. -->

A 44-page, 21-day C course for complete beginners, from the vision training repository of the RoboMaster team at Hefei University of Technology (HFUT), dated 2026-01-04. It teaches general C and build tools only; there is no robot, STM32 or vision code in it.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/C%E8%AF%AD%E8%A8%80%E4%B8%89%E5%91%A8%E5%85%A5%E9%97%A8_%E5%AE%8C%E6%95%B4%E7%89%88.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 44 pages · Hefei University of Technology (HFUT)

## Key points

- Days 1 to 19 share the same four parts: topics, links to free tutorials, a self-check list and a small task with sample code. Days 20 and 21 are projects. Tasks and projects are optional and do not count toward the final assessment.
- Week 1 covers types, operators, branches, loops and functions, ending in a number guessing game. Week 2 covers arrays, strings, pointers and structs, ending in a contact list.
- Week 3 is the part closest to team work: file I/O, malloc/free, header files, GCC and GDB, Make and CMake, then two projects.
- The main project is a student grade manager split into several files, with add, delete, find, edit, save and load, built with CMake. The optional one is a console Flappy Bird. Both give only headers and main.c, so the student writes the functions behind them.
- Trainees are advised to keep one folder per day with code and Markdown notes, and to push to GitHub daily. This builds Git habits alongside C and is easy to copy for your own recruits.
- Windows build traps it covers: with MinGW the make command may be called mingw32-make, and Chinese characters in the project path may make the build fail. On any system, Makefile command lines must start with a Tab, not spaces.
- Error we noticed in the Day 19 CMake sample: it adds a folder named "includes", but the project folder is "include". Correct the name or the headers will not be found.
- Two more sample flaws we noticed: the Day 4 grading code rates scores above 100 as "good", and the Day 21 Flappy Bird loop reads the keyboard only on Windows, so Linux users must add their own input code.
- For an English-speaking team the day-by-day order and task list are the useful part. The three books it recommends, The C Programming Language, C Primer Plus and Pointers on C, are all available in English.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Goals, recommended books and video courses |
| 3-5 | Day-by-day schedule tables and expected results |
| 5-7 | Folder layout, notes and daily Git routine |
| 7-15 | Week 1: basics, ending in the guessing game |
| 15-24 | Week 2: arrays, strings, pointers, structs, contact list |
| 24-27 | File I/O and dynamic memory |
| 27-29 | Header files and multi-file programs |
| 29-32 | GCC, GDB and a first Makefile |
| 32-36 | CMake project and Windows build problems |
| 36-40 | Project 1: student grade manager |
| 40-44 | Project 2: console Flappy Bird |
| 44 | Study advice and what to learn next |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
