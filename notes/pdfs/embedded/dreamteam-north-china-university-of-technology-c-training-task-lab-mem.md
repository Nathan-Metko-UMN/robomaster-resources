# DreamTeam (North China University of Technology) C++ training task: lab member manager, 2025

<!-- source: https://bbs.robomaster.com/article/857264 -->
<!-- section: embedded/tutorials -->
<!-- about: One-page C++ exercise from DreamTeam's embedded training: build a lab member manager with classes, inheritance and CSV storage. -->

One-page programming assignment from DreamTeam's open-source embedded control training package, which aims to take beginners to chassis control in three months. Trainees build a console program that manages lab member records. It is a task brief only, with no solution code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/5bf36331b96849c2997fdb5dc2a3e6f61764522198470/C%2B%2B%E5%AE%9E%E9%AA%8C%E5%AE%A4%E6%88%90%E5%91%98%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F.pdf) · [Forum post](https://bbs.robomaster.com/article/857264) · 1 page · DreamTeam, North China University of Technology · 2026

## Key points

- The goal is to learn encapsulation and inheritance by replacing structs with classes: a shared base class called Member holds the common data and functions, teacher and student classes derive from it, and a lab class contains all the people.
- Member data must be protected from direct access, and trainees are told to reuse the base class code as much as possible instead of repeating it.
- Only the class features of C++ are allowed. Everything else is written in C style, and cin and cout are banned.
- Required functions: a menu, add a member, look up or delete by name, list all teachers or students, count each type, and exit. Every function needs prompts and must report bad input.
- Student records hold name, gender, major, group, position and student ID. Teacher records hold name, gender, major and position. They live in a CSV file read at startup and saved on exit, sorted by group and position. The brief refers to a supplied CSV template that is not in this PDF.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Full assignment: class design rules, required functions, data fields and CSV storage |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
