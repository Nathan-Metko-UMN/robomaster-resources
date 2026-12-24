# UNNC AIM C++ Lesson 1: C++17 Basics for Python Users (2026-27 Rookie Course)

<!-- source: https://github.com/unnc-aim/aim-2627-rookie-courses -->
<!-- section: learning/getting-started -->
<!-- about: Beginner C++17 handout for Python users from UNNC's AIM team, with 80 exercises covering CMake basics through pointers and structs. -->

A 70-page lecture handout from the AIM team's 2026-27 rookie training. It teaches basic C++17 to new members who already know Python, with 80 short exercises (S01-S80). It is a general programming lesson and contains no robot code.

[Chinese PDF](https://raw.githubusercontent.com/unnc-aim/aim-2627-rookie-courses/main/Computing/03-Cpp/Lesson-1/Lecture.pdf) · [Repo](https://github.com/unnc-aim/aim-2627-rookie-courses) · 70 pages · AIM, University of Nottingham Ningbo China · 2027

## Key points

- The 11 sections run from building a program, types, branches and loops through vectors, strings and string streams to functions, references, pointers and structs. Classes, constructors, destructors and exclusive ownership are left for lesson 2.
- Each exercise has a short task, input limits and a sample output. The handout omits full solutions, and it refers to starter code on the team's CPP-Classroom platform that is not printed in full here.
- The CMake part builds one file with a six-line CMakeLists.txt: CMake 3.16 or newer, C++17 required, compiler extensions off. It treats configure, build and run as separate steps and gives run paths for macOS/Linux and Windows.
- Errors are sorted by stage: a missing semicolon shows up at compile time, a function with no definition at link time, and a wrong answer only at run time. Beginners are told to start from the first meaningful message.
- Python habits that break in C++ get direct warnings: integer division truncates toward zero, index -1 is not the last element, chained comparisons do not work, and assigning a vector makes an independent copy.
- Overflow trap: storing int * int in a long long does not help, because the multiplication still happens as int. Convert one operand first. Exercise S12 tests this with inputs up to 10^9.
- Input handling is covered in depth: test the read itself instead of calling eof() beforehand, clear the leftover newline before getline, and parse each line in its own string stream so one bad line cannot block the rest.
- Several exercises use robot themes: a fire gate on HP, barrel heat and enemy presence (S19), a barrel heat simulation with a limit of 100 (S76), a dropped-frame alarm for gaps over 10 (S78) and nearest-target choice (S66).
- The pointer section stresses lifetime: a non-null pointer can still point to a dead object, and a pointer carries no array length. New data should be returned by value, never as a reference or address of a local variable.

## Where to look

| Pages | Topic |
|---|---|
| 3-8 | Compiling, streams, minimal CMake project, namespaces, error stages |
| 9-15 | Types, arithmetic, overflow, rounding |
| 16-21 | Conditions, input failure, switch |
| 22-29 | Loops, end of input, heat simulation, off-by-one debugging |
| 30-37 | Arrays, vectors, indexing, sliding windows |
| 38-44 | Strings, getline, character scanning |
| 45-49 | String streams and strict parsing |
| 50-55 | Functions, scope, overloads, pass by value |
| 56-59 | Memory, addresses, references |
| 60-64 | Pointers, const, object lifetime |
| 65-69 | Structs, enums, sorting, summary report exercise |
| 70 | Links to official Python, GCC, C++ and CMake references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
