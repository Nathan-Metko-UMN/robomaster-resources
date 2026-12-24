# Development Board Type A (STM32F427) embedded tutorial, first draft, August 2022

<!-- source: https://github.com/liujiada2001-12/RM-CONTROL-DEVELOPMENT-A -->
<!-- section: embedded/tutorials -->
<!-- about: Draft beginner firmware tutorial for the RoboMaster Type A board (STM32F427), from cubeMX setup to remote control, IMU, CAN motors and FreeRTOS. -->

A 63-page beginner tutorial, dated August 2022, that adapts DJI's official Type C board tutorial to the Type A board (STM32F427IIH6). It comes from a personal GitHub repository; no team is named. It is a draft: the contents page is a placeholder and some sections are unfinished.

[Chinese PDF](https://raw.githubusercontent.com/liujiada2001-12/RM-CONTROL-DEVELOPMENT-A/master/A%E6%9D%BF%E6%95%99%E7%A8%8B%EF%BC%88%E5%88%9D%E7%A8%BF%EF%BC%89.pdf) · [Repo](https://github.com/liujiada2001-12/RM-CONTROL-DEVELOPMENT-A) · 63 pages · 2022

## Key points

- Its main value is the Type A pin and clock settings. For background theory it sends readers to DJI's Type C embedded tutorial, so keep that open alongside.
- Clock setup in cubeMX: 12 MHz crystal, /M 6, *N 180, /P 2, APB1 prescaler 4, APB2 prescaler 2. This gives 180 MHz APB2 timer clocks and 90 MHz APB1 timer clocks. The toolchain is Keil MDK-ARM V5.32.
- Type A pins used: red LED PE11, green LED PF14, buzzer PH6 (timer 12 channel 1), user button PB2 (external interrupt, pull-up), servo output PI0 (timer 5 channel 4).
- Servo PWM: timer 5 with prescaler 90-1 and reload 20000-1 gives 50 Hz, so one compare count is 1 microsecond. The demo steps from 500 to 2500 counts, 2 s apart.
- Remote control input: USART1 with DMA at 100,000 baud and 18-byte frames. The author sets 9 data bits and no parity, warning that 8 bits may fail. DBUS itself is 8 bits plus even parity, with inverted signal levels.
- Known weakness of the 18-byte DMA receive: if one frame loses a byte, the next frame's first byte fills the gap and all later data is misaligned. The text gives no fix.
- On this board the IST8310 magnetometer hangs off the IMU's auxiliary I2C lines, with reset on PE2 and data-ready on PE3. Initialize the IMU first, then the magnetometer. The IMU is called MPU6600 in the text but mpu6500 in the code.
- Motor control over CAN at 1 Mbit/s: ID 0x200 carries current commands for C620 ESCs 1-4, and feedback arrives on 0x201-0x204. Gimbal and shooter motors are commanded on 0x1FF. Send and decode code is included.
- Also covers PID with position and incremental modes, IMU temperature control to limit zero drift, Mahony attitude fusion at 1000 Hz, and FreeRTOS tasks through CMSIS_V1.
- Check values before copying: the sensor data-reading section is left blank, the buzzer reload is given as both 20999 and 22500-1, and the LED fading chapter configures timer 1 while its code uses timer 3.

## Where to look

| Pages | Topic |
|---|---|
| 4 | cubeMX project and clock setup |
| 5-10 | LEDs, delays and timer interrupts |
| 11-16 | PWM for LED brightness and buzzer |
| 17-20 | Servo PWM |
| 21-24 | Button, external interrupt, debouncing |
| 25-29 | UART receive and idle interrupts |
| 30-34 | Remote control: DMA, DBUS decoding, printf |
| 35-42 | I2C, SPI, IMU and magnetometer setup |
| 43-45 | IMU temperature control and PID code |
| 46-48 | Mahony attitude estimation |
| 49-56 | CAN motor control and feedback |
| 57-63 | FreeRTOS configuration and tasks |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
