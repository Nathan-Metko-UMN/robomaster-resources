# RPS 2026: team handover, training and quality-control process

<!-- source: https://bbs.robomaster.com/article/1942978 -->
<!-- section: team-admin/knowledge -->
<!-- about: How the RPS team handles leadership handover, knowledge transfer, recruit training and robot quality checks, with lessons from the 2026 season. -->

Chapter 4 of the RPS team's 2026 season open-source report, posted September 2026 in a series from top-16 teams. It covers how the team picks leaders, passes on skills, trains recruits, manages projects and controls robot quality.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/61d6cf350a2346b68cf79bc7b2dc976f1789571633851/RM26%E8%83%BD%E7%89%B9%E5%BC%82RPS%E6%88%98%E9%98%9F%E5%9B%A2%E9%98%9F%E4%BC%A0%E6%89%BF%E4%B8%8E%E6%B5%81%E7%A8%8B%E6%9C%BA%E5%88%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/1942978) · 8 pages · RoboPioneers (RPS), China University of Petroleum (East China) · 2026

## Key points

- Management is split three ways to limit the load: captain (overall), project manager (schedule) and vice-captain (finance and documents). Successors are watched from the day they join the reserves and told after nationals.
- Leadership changes in late August to early September, with a 3 to 8 week handover. Former leaders stay on as advisors. The main risk is a gap between generations, since strong members often leave for study or jobs.
- The 2026 reserve squad had 12 people: 11 first-years and one demoted full member. Reserves make parts, test and handle logistics, and people can move up or down during the season.
- What failed to pass on: tuning feel, hardware debugging, system-level fault finding, and simulation. Documents recorded values but not why they were chosen or how to troubleshoot.
- Their fix is to write for a complete beginner: design reasoning, parameter choices and troubleshooting steps per module. Documentation counts in member reviews, and the successor signs off a leaver's handover list.
- Recruiting plays down awards and looks for shared motivation, after 2025 recruits quit after one season. The intramural contest copies the real field and rules; only two new members left, both for health reasons.
- New features pass three checks before work starts: tactical need, technical risk, then people and schedule. The goal is that over 90% of developed functions get used in matches.
- In March 2026 the complete-form review and University League clashed, with late outsourced parts. They secured the review first, cut the League robots to shooting and moving, split management, and won the League event.
- The radar station's anti-drone laser project, staffed only by newcomers, stalled because nobody owned the whole system. Naming one owner and testing in a fixed order traced the fault that day to mechanical resonance plus mismatched control parameters.
- Fixed test order: single module, no-load, full-load, then whole-system calibration. Modules need numeric pass limits before integration, and at least 30% of development time is reserved for integration.
- Reliability floor: at most 1 major failure per match and 3 per season. Two or more in one match triggers a root-cause report within 48 hours, and the robot is benched until fixed.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Choosing leaders, handover timing, member turnover, reserve squad |
| 2-3 | Which technical skills pass on, which do not, and the fixes |
| 3-5 | Recruiting, training camp, intramural contest and results |
| 5-6 | Project management, Feishu task tracking, March deadline clash |
| 6-7 | Quality rules, past mistakes, failure limits and accountability |
| 7-8 | Radar station anti-drone case and its responsibility matrix |

*Short notes in our own words, written and checked by AI. The original is under CC BY-NC-ND 4.0, which does not allow sharing changed versions, so these are notes instead of a full translation.*
