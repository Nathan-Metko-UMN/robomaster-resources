# Wuhan Univ. of Science and Technology Chongshi Team: RM2021 Season Summary (Engineer Mining)

<!-- source: https://bbs.robomaster.com/article/8443 -->
<!-- section: team-admin/knowledge -->
<!-- about: RM2021 season review from a new team that built ore mining engineer robots, with match lessons, group retrospectives, training plans and team rules. -->

Season review by the Chongshi team, a small and mostly second-year group that built engineer robots for the 2021 single-event ore mining challenge. It took first at its regional and second at the national technical exchange. The rules it describes are for the 2021 season only, so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/22/201655wouiii2oiilzucoi.attach/%E6%AD%A6%E6%B1%89%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%E5%B4%87%E5%AE%9E%E6%88%98%E9%98%9F%E8%B5%9B%E5%AD%A3%E6%80%BB%E7%BB%93%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8443) · 41 pages · Chongshi Team, Wuhan University of Science and Technology · 2021

## Key points

- Regional rules dropped 2 ores 10 s after the start and 3 more at 1 min. The team concluded that carrying 3 ores at once was essential, since the score came down to how fast the second batch was grabbed, moved and exchanged.
- The national version placed 5 ores in the resource island slots from the start, so the whole run became a speed test. The team judged that the ideal robot carries all 5 and exchanges them in one trip.
- Practice runs for nationals were steady at about 35 s, but the official run took 50-odd seconds and cost them first place. The venue field was slightly taller than their homemade one and there was no time to retune parameters.
- At the regional, their practice field lacked a 20 degree raised section at the exchange station because they had not read the updated rule manual closely. No ore could be exchanged in the adaptation session, so they rewrote the program overnight beside a makeshift field.
- The regional robot was fully pneumatic, which made it heavy and meant frequent refilling of the air supply. Their planned fix was to convert some mechanisms to electric drive.
- Vision-assisted ore alignment missed the regional because the link to embedded control and the operating logic were not ready. A proper protocol that blended vision and operator commands made it work at nationals.
- The vision group reached 30 FPS by running OpenCV and the RealSense SDK on the GPU, with multithreading and buffer queues for ore localization. They advise choosing algorithms for the onboard computer, not for a developer's own PC.
- Embedded control advice: write modules in parallel, agree on one code style, and reserve a long period for whole-robot testing, because driving one part is easy and integration is where hidden problems appear.
- About 90% of funding came from the college. Members still advanced roughly 3,000 to 4,000 yuan each, travel included, and waited a long time for reimbursement. The team also advises logging every purchase as it happens, because the paperwork is unmanageable if left to the end.
- Some of their own rules failed in practice: weekly meetings lapsed near exams and matches, the formal sign-in and leave rules were dropped as too rigid, and lab cleaning was poor. They found a sense of belonging worked better than fixed hours.
- With no dedicated project manager, the competitors shared admin work. For the next season they want to recruit mainly second-year students, with third-years leading, because third-years are busy with coursework and graduate exam preparation.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Goals and results |
| 6-7 | Regional rules and the 3-ore strategy |
| 7-9 | Regional timeline, module problems, field-building mistake |
| 10-12 | National rules, timeline and lessons |
| 12-14 | Lessons from embedded control, mechanical and vision groups |
| 14-15 | Management lessons and code repository link |
| 16-18 | Team structure and recruiting criteria |
| 18-21 | Team building and knowledge handover, planned versus actual |
| 21-22 | Equipment list and funding sources |
| 23-26 | Collaboration tools, Gantt chart, attendance |
| 27-29 | Expected skills and training plans by group |
| 29-30 | Cost control |
| 30-33 | Publicity and sponsorship plan |
| 34-39 | Team charter, rules, reimbursement and review process |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
