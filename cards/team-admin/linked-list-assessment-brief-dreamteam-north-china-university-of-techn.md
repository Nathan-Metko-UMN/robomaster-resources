# Linked list assessment brief, DreamTeam (North China University of Technology), Nov 2025

<!-- source: https://bbs.robomaster.com/article/857264 -->
<!-- section: team-admin/training -->
<!-- about: Two-page C assignment on doubly linked lists used by DreamTeam to assess embedded control trainees, with pass criteria and a function header example. -->

Two-page C programming assignment that DreamTeam gives to embedded control trainees. It belongs to the team's open-source course, which claims to take beginners to chassis control in three months. It covers a doubly linked list only, with no robot hardware or solution code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/034415e94b0e4e8397f116e761485c1f1764522203847/%E9%93%BE%E8%A1%A8%E8%80%83%E6%A0%B8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/article/857264) · 2 pages · DreamTeam, North China University of Technology · 2026

## Key points

- Purpose: practice structs, pointers and modular C. The stated aims cover both array-based and linked storage, but only a doubly linked list is accepted at check-off.
- Input task: read 10 numbers from the keyboard into the list, with -1 ending the input and not being stored.
- Other tasks: insert an element at a given position, delete every negative value, and reverse the list. Print the list after each one.
- Check-off needs five functions: CreateList, AddtoList, DelListData, ReviseList and OutputList. The task text calls the reversal function InvertList, while the checklist and sample main use ReviseList, so pick one name if you reuse this.
- Robustness is graded: unexpected input must not hang the program and must produce a message to the user.
- Key statements need comments, and each function needs a header stating its purpose, inputs and outputs. The sample AddtoList header returns 0 on success and suggests -1 for position not found, -2 for bad input format and -3 for lack of space.
- The sample code is only a main function that calls each operation and prints after it, plus an empty AddtoList body. Trainees write everything else.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Goals, the list operations to write, pass criteria, start of the sample main function |
| 2 | End of the sample main function, AddtoList comment header with error codes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
