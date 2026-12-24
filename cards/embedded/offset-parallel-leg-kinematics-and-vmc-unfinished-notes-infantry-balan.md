# Offset Parallel Leg Kinematics and VMC, unfinished notes (infantry_balance_test repo)

<!-- source: https://github.com/jeffrey070318/infantry_balance_test -->
<!-- section: embedded/balance-control -->
<!-- about: Unfinished 4-page derivation of offset parallel leg kinematics and the VMC Jacobian for a balancing infantry, with symbol tables and reference dimensions. -->

A 4-page, self-declared unfinished derivation of leg kinematics and virtual model control (VMC) for a balancing infantry with an offset parallel leg. It sits in the GitHub repo jeffrey070318/infantry_balance_test; the file is dated 2026-08-19 and no team is stated.

[Chinese PDF](https://raw.githubusercontent.com/jeffrey070318/infantry_balance_test/main/%E9%87%8D%E8%A6%81%E5%8F%82%E8%80%83%E8%B5%84%E6%96%99/%E5%81%8F%E7%BD%AE%E5%B9%B6%E8%81%94%E7%BB%93%E6%9E%84%E8%BF%90%E5%8A%A8%E5%AD%A6%E8%A7%A3%E7%AE%97%E4%B8%8EVMC.pdf) · [Repo](https://github.com/jeffrey070318/infantry_balance_test) · 4 pages

## Key points

- Goal: reduce the offset parallel leg to one virtual leg, described by a leg length L and a swing angle, with a VMC Jacobian matrix for that simplified leg. It starts from a comparison with the classic five-bar parallel leg.
- Two links, AD and AH, are each driven by a joint motor. The motor encoders give angles OAD and OAE, and the author warns you to find each motor's zero position relative to its link before mapping the readings.
- Sign convention: counterclockwise is positive when solving a single leg. For the right leg, the thigh and shank labels of the two driven links swap, so check this before reusing the formulas on both sides.
- Reference geometry: driven link a (called the shank) is 0.098 m and driven link b (called the thigh) is 0.1176 m. The hard stops limit the simplified leg length to 0.14-0.35 m.
- The math uses two half-angle variables: M, half the angle between the driven links, and N, half the sum of their rotations. M runs from 1.704 to 3.142 rad within the hard stops; opening the links wider shortens the leg.
- Check the numbers before use: the table gives the ratio K = a/b as 0.4558, but the listed lengths give about 0.833. At least one of these values must be wrong or belong to a different geometry.
- The equations did not survive the text extraction used for this note, so they are not checked here. Open the PDF for the formulas and the figure. The detailed section stops right after the parameter definitions.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Summary and comparison with the classic five-bar parallel leg |
| 2 | VMC Jacobian matrix, simplified leg length and swing angle |
| 3-4 | Symbol tables: link lengths, angles, units, reference values and limits |
| 4 | Mechanism definition, encoder angles and sign convention |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
