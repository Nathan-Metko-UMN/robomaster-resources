# Shanghai University SRM: Four-Switch Buck-Boost Supercapacitor Controller Report, 2024 Season

<!-- source: https://github.com/piecesnsn/SRM_RoboMaster_Entropia -->
<!-- section: electrical/supercapacitors -->
<!-- about: Design report for Shanghai University SRM's supercapacitor controller: four-switch buck-boost circuit, part sizing, STM32F334 firmware, PID loops and fault checks. -->

A 43-page hardware and firmware report by the SRM team of Shanghai University on the supercapacitor controller it used in the 2022-2024 seasons. It covers part choices, sizing math, sensing, control loops and fault handling. It gives no measured efficiency or power results.

[Chinese PDF](https://raw.githubusercontent.com/piecesnsn/SRM_RoboMaster_Entropia/main/%E3%80%90%20Shanghai%20University%20SRM%20Team%2023-24%20season%20%E3%80%91%20Based%20on%20four-switch%20BUCK-BOOST%20intelligent%20power%20regulation%20control%20system%20_%20Supercapacitor.pdf) · [Repo](https://github.com/piecesnsn/SRM_RoboMaster_Entropia) · 43 pages · SRM, Shanghai University · 2024

## Key points

- Power stage: a four-switch buck-boost with one inductor, CSD19534Q5A 100 V MOSFETs and UCC27211D half-bridge drivers. The sizing math uses 100 kHz switching. The design limits are 26 V maximum and 12 A peak current.
- Sizing: the math asks for about 10 uH in buck and 11.2 uH in boost, so they chose 22 uH. Ripple math asks for 83.3 uF; each side gets two 220 uF electrolytics plus three 47 uF chip capacitors.
- Energy storage: nine 2.7 V, 60 F cells in series, about 1968 J in theory. Each cell has a BW6101 protection chip, an external MOSFET and a 10 ohm bleed resistor that starts to discharge the cell above 2.65 V.
- Sensing: an OPA2350 differential stage scales voltage by about 0.1375, so 24 V reads near 3.28 V. INA240A2 amplifiers (50 V/V) on 10 mOhm shunts use a mid-supply offset to read current in both directions.
- Backfeed protection: the battery and the capacitor bank can both feed the load, so LM5050 controllers with external MOSFETs act as ideal diodes.
- Control: an STM32F334C8 chip runs cascaded PID, with an outer power loop and parallel inner current and voltage loops. The bank charges at constant current, holds at constant voltage when full, and discharges at constant current.
- Bootstrap gate drive cannot hold the high side on at 100%, so one half-bridge stays at about 95% duty while the other regulates. The code constant is 0.96, with an HRTIM period of 1440.
- ADC readings are corrected with a two-point linear fit for gain and offset. A sliding window then sorts the samples, drops the highest and lowest values and averages the rest.
- Six fault checks can stop or restart PWM, each with an LED blink pattern. Triggers include supply above 40 V or below 18 V, abnormal capacitor current, and no CAN data from the load side for 4 s.
- The board sends capacitor voltage over CAN about every 5 ms. The load-side controller disconnects the bank below 12 V to avoid over-discharge.
- Check before copying: 9 x 2.7 V is 24.3 V, not the 23.6 V printed. The inductor part number ends in 221, which normally means 220 uH, not 22 uH. The buck and boost descriptions on pages 33-35 also seem to conflict.

## Where to look

| Pages | Topic |
|---|---|
| 6-7 | System layout and TB48 battery data |
| 7-10 | Power stage parts, inductor and capacitor sizing |
| 11-12 | Gate drivers, MOSFET margins, dead time |
| 12-14 | Voltage and current sensing circuits |
| 14-15 | Ideal-diode backfeed protection |
| 15-16 | Step-down supplies: 12 V, 5 V, 3.3 V |
| 17-18 | STM32F334 circuit and pin assignment |
| 19-20 | Capacitor bank and cell protection |
| 21-22 | Firmware flow and three power modes |
| 23-25 | ADC calibration and filter code |
| 26-28 | Six fault checks with code |
| 29-33 | Power calculation and PID code |
| 33-35 | Buck/boost switching and duty limits |
| 36 | CAN reporting and 12 V cutoff |
| 40-42 | Photos of the bank, board, test load and full setup |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
