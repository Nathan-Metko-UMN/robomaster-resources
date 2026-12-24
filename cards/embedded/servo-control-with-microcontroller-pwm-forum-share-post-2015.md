# Servo Control with Microcontroller PWM (forum share post, 2015)

<!-- source: https://bbs.robomaster.com/article/1244 -->
<!-- section: embedded/drivers -->
<!-- about: Short 2015 article on generating 50 Hz servo PWM with an 8051, for one, three or eight servos, with timing logic and sample code. -->

A 5-page general article on driving hobby servos with PWM from an 8051 microcontroller, shared on a forum in November 2015. No team or robot is named. The timing ideas still apply, but the 8051 and 8253 hardware is dated; a modern controller's timers can output this PWM directly.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/03/132939jaane05t5gx55esw.attach/%E8%88%B5%E6%9C%BA%E6%8E%A7%E5%88%B6.pdf) · [Forum post](https://bbs.robomaster.com/article/1244) · 5 pages

## Key points

- Signal basics: the servo expects a pulse every 20 ms (50 Hz), and pulse width sets the angle. The servo compares it with an internal 1.5 ms reference and turns until its potentiometer cancels the voltage difference.
- Reported range: pulses of 0.5 to 2.5 ms map to -90 to +90 degrees with fairly good linearity. No test data is given. The single-servo example uses 2 ms for the left limit, so check the range of your own servo.
- Why digital PWM: the author says control voltage changes above 5 mV already make a servo jitter, and onboard electrical noise is far larger. Filtered analog control is therefore rejected, and FPGAs are called costly and complex.
- One servo, one timer: set the pin high and interrupt after the pulse width (for example 2 ms), then set it low and interrupt after the remainder (18 ms). Reload the timer each time.
- Put sensor reading and other slow code in the long interrupt only. It then runs once per 20 ms and is less likely to overrun into the next interrupt.
- Several servos with an external chip: an 8253 or 8254 counter has 3 channels, so it drives 3 servos. With a 1 MHz clock, the author estimates error within 0.3% and no accumulated drift. Short 8051 interrupt code is included.
- Eight servos without extra chips: split the 20 ms period into eight 2.5 ms slots and pulse one output per slot. Timer T0 sets the pulse edges over 16 interrupts, and T1 keeps the 20 ms base.
- Limit of the eight-servo method: each pulse must be shorter than its slot, and the run time of other interrupt code must be tightly controlled.

## Where to look

| Pages | Topic |
|---|---|
| 1 | How a servo works, signal requirements, why a microcontroller is used |
| 2 | Single-servo PWM with one timer interrupt |
| 2-3 | Multi-servo PWM with an 8253/8254 counter, accuracy estimate, code |
| 4 | Eight servos from 8051 internal timers, test remarks |
| 4-5 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
