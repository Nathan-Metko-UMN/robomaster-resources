# WS2812B-2020 addressable RGB LED datasheet, V1.5 (from the Damiao DM-MC02 board repository)

<!-- source: https://github.com/yssickjgd/damiao_mc02_bsp -->
<!-- section: electrical/main-boards -->
<!-- about: Datasheet for the WS2812B-2020 RGB LED: bit timing, data order, supply limits, current and soldering rules, from a Damiao DM-MC02 firmware repository. -->

Manufacturer datasheet (V1.5, August 2022) for the WS2812B-2020, a 2020-size RGB LED with a built-in driver chip. It is stored in a firmware library for the Damiao DM-MC02 H7 controller board. It is a general component document, not a RoboMaster team report.

[Chinese PDF](https://raw.githubusercontent.com/yssickjgd/damiao_mc02_bsp/main/ref/%E8%BE%BE%E5%A6%99%E6%9D%BF%E8%BD%BD%E6%A8%A1%E5%9D%97%E6%96%87%E6%A1%A3/WS2812.PDF) · [Repo](https://github.com/yssickjgd/damiao_mc02_bsp) · 8 pages

## Key points

- Bit timing: a 0 is high for 220-380 ns, then low for 580 ns to 1 us. A 1 is high for 580 ns to 1 us, then low for 580 ns to 1 us. Each full bit must last at least 1.25 us, which matches the 800 kbps maximum rate.
- Hold the data line low for at least 280 us to end a frame. Driver code that uses a shorter reset gap does not meet this datasheet.
- Each LED takes 24 bits in green, red, blue order, most significant bit first. It keeps the first 24 bits it receives, then reshapes and forwards the rest to the next LED.
- The rated supply is 3.7-5.3 V. The feature list also says up to 7 V while driving and 12 V with no data signal, so treat those as fault tolerance and design for 5 V.
- A logic high needs at least 0.65 x VDD, which is 3.25 V on a 5 V supply. A 3.3 V microcontroller pin therefore has almost no margin; a level shifter or a slightly lower LED supply helps.
- Optical figures are given at 12 mA per color and 36 mA for white, so budget about 36 mA per LED at full white. Idle current is at most 0.6 mA per LED.
- The maker says no external parts are needed, not even a capacitor, and that reversed supply polarity does not damage the LED.
- The LED is very moisture sensitive (MSL 5a, 24 h floor life). The maker advises baking full reels at 70-75 C for at least 24 h before assembly, then finishing all soldering within 24 h of leaving the oven. Bake loose parts that sat in open air at 120 C for 4 h.
- Reflow peaks at 245 C, with 45-90 s in the reflow stage. Do not clean the LED with acetone or similar solvents; isopropyl cleaners are suggested after a test.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Features and product overview |
| 2 | Package drawing, solder pads, pinout, supply and input limits |
| 3 | Electrical data, brightness, wavelength and color bins |
| 4 | Bit timing, daisy-chain wiring, 24-bit data order, application circuit |
| 5 | Tape and reel packaging |
| 6-7 | Cleaning, moisture control, baking, reflow profile and handling |
| 8 | Revision history, V1.0 (2018) to V1.5 (2022) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
