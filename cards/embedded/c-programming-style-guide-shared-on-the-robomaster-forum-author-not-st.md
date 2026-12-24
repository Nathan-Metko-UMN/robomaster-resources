# C Programming Style Guide shared on the RoboMaster forum (author not stated, 2017)

<!-- source: https://bbs.robomaster.com/article/3573 -->
<!-- section: embedded/tutorials -->
<!-- about: Short 2017 C style guide from the RoboMaster forum covering Hungarian naming, comment headers, include guards and code layout. -->

A 5-page C coding standard dated October 2017, shared in a RoboMaster forum post; no team is named. It covers naming, comment headers, header files and layout. It is generic C advice with no robot-specific content, and its Hungarian naming is an older convention.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201710/14/104939fz3ztw5w8wkvizkn.attach/%E7%A8%8B%E5%BA%8F%E7%BC%96%E5%86%99%E8%A7%84%E8%8C%83.pdf) · [Forum post](https://bbs.robomaster.com/article/3573) · 5 pages

## Key points

- Function names describe the job and capitalize each word, with full words for the key parts and abbreviations only for long secondary parts. Examples: ShowPoints, SendResetMsg.
- Variables use Hungarian notation: one or two lowercase letters for the data type, then capitalized words, as in iCurrentValue. Custom types need their own suitable prefix.
- Every struct needs a type name. The name after the struct keyword takes a "tag" prefix, custom struct names are in capitals, and commonly used structs should be given a typedef.
- Every module starts with a comment block: project, creation date, author, purpose, modification date, reference documents and special notes such as compiler switches. Anyone who edits the code later adds a comment with their name at the changed spot.
- Every function gets a similar block that also lists each input, each output and the return value. Callers, called procedures and messages sent or received are optional.
- Header files hold data structure definitions, prototypes and macros, never function bodies or variable instances. They use the .h extension and an #ifndef include guard.
- Layout: indent with tabs set to 4 characters, never spaces, and put the opening brace on its own line. Always write the return type, even when it is the default.
- Expressions with two or more operators need parentheses to show the order, with a space on each side of operators. Constants are usually uppercase macros with underscores, such as MAX_LINE, and heavy use of bare numbers in code is discouraged.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Naming rules for functions, variables and structs |
| 2 | Comment templates for modules and functions |
| 3 | Header file rules and include guard |
| 4 | Layout, braces, expressions and constants |
| 5 | Appendix on lower and upper camel case |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
