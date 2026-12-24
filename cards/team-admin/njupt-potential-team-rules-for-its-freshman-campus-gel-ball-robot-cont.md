# NJUPT Potential team: rules for its freshman campus gel-ball robot contest (autumn 2025)

<!-- source: https://github.com/njupt-robomasters/SmallMaster -->
<!-- section: team-admin/recruiting -->
<!-- about: Campus contest rulebook for first-year students building gel-ball cars, with schedule, scoring, robot limits, armor mounting and the organizers' own referee system. -->

Rulebook dated September 2025 by the Potential team at Nanjing University of Posts and Telecommunications for its on-campus contest. First-year teams of 3 build a small car that fires water gel balls. These are local rules, not official RoboMaster rules; prize counts and amounts are left as "x".

[Chinese PDF](https://raw.githubusercontent.com/njupt-robomasters/SmallMaster/master/%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99/RoboMaster%E6%A0%A1%E5%86%85%E8%B5%9B%E6%AF%94%E8%B5%9B%E8%A7%84%E5%88%99.pdf) · [Repo](https://github.com/njupt-robomasters/SmallMaster) · 23 pages · Potential, Nanjing University of Posts and Telecommunications (NJUPT) · 2026

## Key points

- Timeline to copy: sign-up opens 14 Sept, complete-form review 1 Nov, reports due before 7 Nov, design review 8 Nov, practice matches 9 Nov, finals 15 Nov. That is about nine weeks from sign-up to finals.
- The complete-form review has six 15-point tests: drive 5 m in a narrow lane, spin in place 10 s, move in all directions, pitch over 30°, fire 10 s without a jam, and hit a fixed target 5 times in 30 s. Extra useful functions earn up to 10 more.
- An online rules quiz with unlimited tries (best score kept) is added to the review score. The top 16 teams advance and may borrow the referee system; the next 2 get third prize.
- Teams start from a supplied open-source car: acrylic and 3D-printed parts, stepper motors with A4988 drivers, mecanum wheels, and an ESP32-based MKS TinyBee board. It has pitch but no yaw axis.
- To stop plain copying, a design review caps the prize. First prize needs a real redesign, such as a new wheel type, drive, gimbal axis or own code; changes to size, paint or better material cap at second; trivial swaps cap at third.
- Robot limits: 30 V maximum, 350 mm cube at start, 400 mm cube extended, one gel-ball shooter, four armor plates and one video link. Power is battery only; pneumatics and hydraulics are banned.
- Armor mounting: the plate's normal sits 75° from vertical, one plate faces each chassis axis within 5°, tilt may change at most 5° under a 20 N upward push, and the lower edge stays 30-200 mm off the ground. Balancing cars need only two plates.
- The organizers supply their own referee system: one main and three secondary armor plates on 5 V. It checks for hits at 10 Hz, ignores all plates for 100 ms after a hit, and sends keyboard and mouse commands over UART. Homemade copies are not allowed.
- The video link module has its own battery or takes external 3.3 V; the rules warn that 5 V can destroy it. Operators must drive from the screen, not by looking at the field.
- Matches have 2 min setup and 3 min play, with no reloading during play. The 16-team bracket is double elimination in best of 3 down to 4 teams, then single elimination in best of 5.
- Support for beginners: each team may have up to 2 senior student mentors, who advise but may not do the whole build. Referee kits are lent for a deposit, with repair costs deducted, and can be bought at a discount after the event.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Eligibility, dates and sign-up |
| 7-8 | Reference car and suggested parts |
| 9 | Rules quiz and complete-form review scoring |
| 9-10 | Report contents and design review |
| 10-13 | Match format, inspection and bracket |
| 13-15 | Prize rules and awards |
| 16-17 | Power, control, optical, appearance and size limits |
| 17-19 | Armor plate mounting and transforming robots |
| 20 | Mentor scheme |
| 20-21 | Redesign levels with examples |
| 21 | Referee system loan terms |
| 22-23 | Armor plate and video link specs, mounting holes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
