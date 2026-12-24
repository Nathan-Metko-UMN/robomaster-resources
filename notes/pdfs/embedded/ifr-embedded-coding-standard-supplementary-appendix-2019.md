# IFR Embedded Coding Standard, Supplementary Appendix (2019)

<!-- source: https://github.com/Code-Cats/Armor_ImitationControl -->
<!-- section: embedded/tutorials -->
<!-- about: Short 2019 C style guide for STM32 robot firmware: folder layout, naming, struct arrays with enums, and portable function parameters. -->

A 6-page C style guide for STM32 robot firmware, dated August 2019, by an author who cites three years of learning from mistakes. It is shared in the Armor_ImitationControl repository and covers project folders, function design and code reuse. It does not depend on season rules; the library advice is for the older STM32 firmware library.

[Chinese PDF](https://raw.githubusercontent.com/Code-Cats/Armor_ImitationControl/master/IFR%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%BC%96%E7%A8%8B%E8%A7%84%E8%8C%83%E8%A1%A5%E5%85%85%E9%99%84%E5%BD%95.pdf) · [Repo](https://github.com/Code-Cats/Armor_ImitationControl) · 6 pages

## Key points

- Project layout has six groups: USER (main.c), APP (robot logic), BSP (peripheral setup), ALGO (general algorithms such as PID and CRC), ANALYSIS (protocol decoding) and FWLIB (STM32 library files).
- APP and ANALYSIS stay strictly apart. APP decides what data to use or send; ANALYSIS packs and unpacks the bytes. Chassis, gimbal and pickup logic belongs in APP.
- BSP files are named by peripheral and number, then function, for example usart1_remote.c or pwm_buzzer.c. Multi-purpose peripherals such as can.c are exempt.
- The reuse test: could two robots with the same chassis but different motors, or two auto-aim gimbals with different feedback, share at least 80% of the code with no edits inside functions?
- For repeated logic, put one item's variables in a struct, make an array of structs, and index it with an enum. A last enum entry such as KEY_NUMS sizes the array automatically when items are added or removed.
- The bad example debounces the sensor switches used for climbing the resource island with a copied if/else block per sensor, dozens of lines in all. The fix is one filter function called in a loop over a struct array.
- Naming advice: end raw GPIO readings with _value or _rawdata and counters with _count, so the name shows what the variable is as well as its role in the logic.
- Pass a function only the values it needs. A yaw error function that takes the whole vision struct breaks when the struct changes; passing just the target pixel value keeps it portable.
- If a function only reads a value, pass it by value instead of by pointer, so it cannot change data by accident.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Folder layout, file naming, one function per job |
| 1-3 | Struct array and enum pattern, keyboard key example |
| 3-4 | Bad example: copied switch debounce code |
| 4-6 | Suggested fix: naming, filter function, struct array |
| 6 | Function parameters and portability, yaw error example |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
