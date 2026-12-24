# Inspection guide for the 17 mm fluorescent projectile charger, V1.0 (August 2024)

<!-- source: https://github.com/Meta-Team/Datasheets -->
<!-- section: rules/robot-spec -->
<!-- about: How to self-test 17 mm fluorescent projectile brightness, what official inspection checks, and how to position the charger light board. -->

Six-page guide dated 2024-08-14, apparently from the RoboMaster organizers, on testing whether a robot's charger light makes 17 mm fluorescent projectiles glow brightly enough to pass inspection. It covers ground robots, sentry and drone. Check the current season's rules before relying on it.

[Chinese PDF](https://raw.githubusercontent.com/Meta-Team/Datasheets/master/%E7%B4%AB%E5%A4%96%E7%81%AF%E5%85%85%E8%83%BD%E8%A3%85%E7%BD%AE/17mm%E5%85%85%E8%83%BD%E8%A3%85%E7%BD%AE%E6%A3%80%E5%BD%95%E6%A0%87%E5%87%86/17mm%E8%8D%A7%E5%85%89%E5%BC%B9%E4%B8%B8%E5%85%85%E8%83%BD%E8%A3%85%E7%BD%AE%E6%A3%80%E5%BD%95%E8%AF%B4%E6%98%8EV1.0.pdf) · [Repo](https://github.com/Meta-Team/Datasheets) · 6 pages

## Key points

- Self-check idea: film shots in slow motion in a dark room, then compare the glow of the projectile streak with the green side light bar of the speed measuring module in the same frame.
- Pass estimate: a streak-to-light-bar brightness ratio above 0.85 should roughly meet the official limit. The method has error, so the guide advises adjusting the charger until the ratio is 0.95 or more.
- Camera: iPhone XS or XS Max at 1080p, 240 fps, focus and exposure locked on the light bar. Green LEDs that look white mean the bar is overexposed. Ratios from other phones are not comparable. With no iPhone, a streak that looks far brighter than the bar to the naked eye is good enough.
- Robot setup: main controller firmware newer than 5.0.1.14. Long-press its confirm button to enter debug mode and choose Bullet_test, which turns the speed module's light bar green.
- Test at 12 m/s muzzle speed, at both 1 Hz and 20 Hz. If the shooter cannot reach 20 Hz, use its highest rate.
- Crop only the brightest pixels of the streak, but nearly the whole light bar without its black border. Including the border lowers the bar's average and makes the ratio look better than it is. A small RGB brightness tool computes the ratio.
- Official check: a device fitted over the speed module's outlet logs the lowest and highest brightness of all shots. The lowest must reach the limit at both 1 and 20 rounds per second, within the rule's speed limit. The guide does not state the limit's value.
- Single shots bright but bursts dim: the charger light board is probably too far forward. Move it back slightly so scattered light charges each projectile for longer, while the waiting projectile is still lit.
- Bursts bright but single shots dim: the board is probably too far back. Move it forward until the waiting projectile glows. A good start is the board edge flush with the edge of the waiting projectile, then fine-tune.
- Sentries and drones get no exemption from the single-shot test, because without it the first rounds of a burst, and bursts at lower fire rates, might be too dim. A robot that fails cannot play until fixed, and changing the structure is hard, so test early.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Equipment, robot setup, filming steps |
| 3 | Cropping screenshots and running the brightness tool |
| 4 | Ratio thresholds, official test method and pass criteria, phone questions |
| 5 | Where to place the charger light board; fixes for dim bursts or single shots |
| 6 | Sentry and drone requirement, what happens after a failed inspection |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
