# Tips for everyday RMYC software: RoboMaster app, match engine, simulator (August 2022)

<!-- source: https://bbs.robomaster.com/article/9061 -->
<!-- section: s1-ep/teaching -->
<!-- about: Short 2022 tip sheet on the DJI apps used for RMYC: block and Python coding pitfalls, match engine testing, updates and simulator limits. -->

A 3-page tip sheet from a forum post dated 2022-08-26 on the DJI programs used to code and test robots for RMYC, the youth competition. The author's team is not stated. Software versions and download locations may have changed since. Some app names are missing from the extracted text.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202208/26/173132hvbov41szmta2mru.attach/RMYC.pdf) · [Forum post](https://bbs.robomaster.com/article/9061) · 3 pages · 2022

## Key points

- Block mode in the RoboMaster app can show the Python version of a block program, but Python code cannot be turned back into blocks.
- In Python mode, lists that hold data returned by DJI functions must be created with RmList(), and their index starts at 1, not 0. Other variables have no special requirement.
- Declare global variables at the top of each function that uses them. The note writes the keyword as "globe"; Python's keyword is "global".
- Run every finished program in the match engine before an event. The author's example of a surprise on the field is a gimbal that has not returned to center when shooting the power rune.
- Update the two main programs (coding and match) through the application center of DJI's education platform. Get RoboMaster Assistant 2 from DJI's official website instead; it is used to update the base and the power rune.
- The simulator gives new users a one-month trial that covers the competition field. It only accepts .dsp files exported from block mode, so Python programs cannot be tested there.
- The app's lab section includes developer documentation and a programming guide, which the author found very helpful.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Which programs to install first |
| 2 | RoboMaster app settings, block and Python modes, Python pitfalls |
| 3 | Match engine, updates, RoboMaster Assistant 2, simulator limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
