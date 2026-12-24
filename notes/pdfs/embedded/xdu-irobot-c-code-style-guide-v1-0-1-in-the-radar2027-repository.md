# XDU IRobot C++ code style guide (v1.0.1, in the Radar2027 repository)

<!-- source: https://github.com/XDU-IRobot/Radar2027 -->
<!-- section: embedded/tutorials -->
<!-- about: Short C and C++ style guide from XDU IRobot, based on Google's, with naming rules, a shared clang-format setup and Doxygen comment examples. -->

A 6-page C and C++ style guide from the XDU IRobot team, kept in its Radar2027 code repository. It condenses Google's C++ style guide into naming, formatting and comment rules. First drafted in April 2024; version 1.0.1 dates from November 2025. Its examples come from robot firmware.

[Chinese PDF](https://raw.githubusercontent.com/XDU-IRobot/Radar2027/main/rules/%E4%BB%A3%E7%A0%81%E9%A3%8E%E6%A0%BC%E8%A7%84%E8%8C%83.pdf) · [Repo](https://github.com/XDU-IRobot/Radar2027) · 6 pages · IRobot, Xidian University (XDU) · 2027

## Key points

- Naming: types and most functions use MyGoodName; files, variables and namespaces use my_good_name. Necessary abbreviations count as one word, such as Uart or Pwm.
- Class members end in an underscore (my_member_), but members of structs without functions do not. Constants and enum values start with k, as in kMyConstant.
- Simple getters and setters are the exception to function naming: they follow the name style of the variable they read or set.
- File endings separate the languages: .c and .h for C, .cc and .hpp for C++. The .hpp rule was the change in version 1.0.1.
- Everyone formats with clang-format, using one .clang-format file in the project root: Google base style, 120-column limit, C++17, pointer star aligned right, include sorting off. Setup steps cover VSCode and CLion.
- Macros are discouraged, because a function or constexpr constant can usually do the same job.
- Comments follow Doxygen: a header for each file, a purpose note above each class, and parameter and return notes for each function. Variables and enum values get a same-line ///< comment.
- The sample comments show some firmware design: a CAN device base class whose devices register the message IDs they want and get a callback, and tinyfsm state machines for chassis and gimbal with 3 modes each.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Version history and file naming |
| 1-3 | Naming rules for types, variables, functions, namespaces and macros |
| 3-4 | clang-format settings, VSCode and CLion setup |
| 4-5 | File comment example: chassis and gimbal state machines |
| 5-6 | Class and function comment examples: CAN device base class, CRC8 |
| 6 | Variable, enum and in-code comments |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
