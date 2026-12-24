# Three-Week C Language Primer, HFUT RoboMaster vision training materials (January 2026)

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: learning/embedded-courses -->
<!-- about: A 21-day beginner C course from HFUT's RoboMaster vision training, with daily tasks, sample code, gcc, gdb, Make and CMake practice, and two final projects. -->

A 49-page, 21-day C course for complete beginners, from a Hefei University of Technology (HFUT) RoboMaster vision training repository, dated January 2026. It teaches general C on a PC; there is no robot, microcontroller or vision code in it.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/C%20%E8%AF%AD%E8%A8%80%E4%B8%89%E5%91%A8%E5%85%A5%E9%97%A8.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 49 pages · Hefei University of Technology (HFUT)

## Key points

- Week 1 covers syntax, conditions, loops and functions. Week 2 covers arrays, strings, pointers and structs. Week 3 covers files, dynamic memory, multi-file projects, gcc, gdb, Make and CMake.
- Days 1 to 19 share the same four parts: topics, reading links, a skills checklist and one small task, usually with full sample code. This template is easy to copy for your own recruit training.
- Tasks build up from Hello World to a calculator, grade converter, number-guessing game (Day 7), pointer swap (Day 11) and contact list (Day 14).
- Recruits are advised to keep one folder per day with code and Markdown notes, and to commit daily to Git and GitHub. The tasks are optional and do not count toward the final assessment.
- The main project (Day 20) is a student grade manager with add, delete, search, edit, save and load. The PDF gives headers and the menu program; students write the student and file modules themselves.
- The stretch project (Day 21) is a console Flappy Bird. Only the header and main loop are given, with a 100 ms frame delay. The sample reads keys during play only on Windows, so Linux users must add non-blocking input.
- Likely bug on page 39: CMakeLists.txt points to a folder named 'includes', but the project folder is 'include'. Correct the name or the headers will not be found.
- Watch the file path on page 44: the program saves to data/students.txt relative to where it runs. Started from the build folder, as page 39 shows, it will not find the project's data folder.
- Windows build traps it documents: Makefile commands need a real Tab, MinGW may name the tool mingw32-make, and Chinese characters in the project path may break the CMake build.
- Most daily reading links go to the Chinese site Runoob, so English readers need substitutes. The GCC, GDB and CMake manuals it links are in English, and it also recommends the books K&R, C Primer Plus and Pointers on C.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Goals and recommended books, sites and video courses |
| 3-4 | 21-day schedule table and expected results |
| 5-6 | Folder layout and daily Git routine |
| 6-15 | Week 1: basics through the number-guessing game |
| 16-19 | Arrays and strings |
| 19-21 | Pointers, and pointers with functions |
| 22-26 | Structs and the contact list task |
| 26-29 | File operations and dynamic memory |
| 29-32 | Header files and multi-file programs |
| 32-34 | gcc, gdb and Makefile, with Windows notes |
| 34-40 | CMake project setup and path errors |
| 40-44 | Student grade manager project |
| 45-48 | Console Flappy Bird project |
| 48-49 | Study advice and next topics |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
