# Kael Vanguard custom client season review: hero lob-shot video, 2026

<!-- source: https://bbs.robomaster.com/wiki//1884584 -->
<!-- section: embedded/referee-ui -->
<!-- about: Brief 2026 review of a custom client that streams camera video for hero lob shots, with its frame rate limits, dropped frames and lessons. -->

Short end-of-season review by team Kael Vanguard, dated June 2026, of the custom operator client they built to help the hero robot aim lob shots in deployment mode. It is a filled-in template with brief answers and no code or protocol details.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/aa2218435f6941f3a40ba8f29e28f0401782635159070/%E8%87%AA%E5%AE%9A%E4%B9%89%E5%AE%A2%E6%88%B7%E7%AB%AF%E8%B5%9B%E5%AD%A3%E6%80%BB%E7%BB%93.docx) · [Forum post](https://bbs.robomaster.com/wiki//1884584) · Kael Vanguard · 2026

## Key points

- Purpose: a camera feed handled by the onboard computer is passed to the embedded controller and shown in the custom client, so the operator can see where the hero's large glowing projectiles come down.
- Match result: the fall of the projectile was roughly visible when it glowed properly. Low frame rate and poor image quality limited the client to coarse aiming help. The team blames the channel's limited data capacity compared with the normal video link.
- The link between onboard computer and embedded controller was stable and no match failures were recorded. However, dropped frames after more than 20 minutes of running are listed as an unsolved problem.
- Failed attempt: adding keyframes lowered the frame rate, so the team sends the full data directly instead. They already fill the allowed data rate, yet think about 10 more frames per second is possible.
- Effort: about 14 person-days on the algorithm side, going from nothing to a usable state in two weeks. The team admits it lacked communication software experience, left the code rough and needs more people on the job.
- Lessons and advice: settle the tactical design fully before building, look for a better way to do hero lob shots, and treat the custom client as a channel for other kinds of data and information.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
