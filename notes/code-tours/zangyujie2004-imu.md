# Code tour: IMU: raw BMI088 and IST8310 reading on an STM32F407, by Yujie Zang (November 2024)

<!-- source: https://github.com/zangyujie2004/IMU -->
<!-- section: embedded/drivers -->
<!-- about: STM32F407 HAL demo that polls the BMI088 accelerometer and gyro over SPI and the IST8310 magnetometer over I2C, storing scaled values with no fusion or output. -->

Bare-metal STM32 HAL program for the STM32F407IGHx (indexed as the DJI C board). It polls the BMI088 accelerometer and gyro over SPI1 and the IST8310 magnetometer over I2C3, and stores scaled values in global variables. It is a learning demo: no attitude fusion, calibration or data output.

[Repository](https://github.com/zangyujie2004/IMU) · 2025 · license: not stated · commit `811d580` of 2024-11-09

## How it runs

1. `Core/Src/main.c`: `main()` calls `HAL_Init()` and `SystemClock_Config()` (external oscillator, PLL M=6, N=168, P=2; 168 MHz if the crystal is 12 MHz), then `MX_GPIO_Init()`, `MX_SPI1_Init()` and `MX_I2C3_Init()`. There is no RTOS.
2. `Core/Src/gpio.c`: sets three outputs: accelerometer chip select PA4 (starts low), gyro chip select PB0 (starts low) and magnetometer reset PG6 (starts high).
3. `Core/Src/spi.c` and `Core/Src/i2c.c`: SPI1 is an 8-bit master, clock polarity high, second edge, prescaler 256. I2C3 runs at 400 kHz with 7-bit addressing.
4. `Core/Src/imu.c`: `BMI088_Init()` writes 0xB6 to accelerometer register 0x7E and to gyro register 0x14 (soft resets), waits 30 ms after the gyro reset, then writes 0x04 to 0x7D to turn the accelerometer on.
5. `Core/Src/imu.c`: `BMI088_UserInit()` reads gyro register 0x00 into `return_data`, writes 0x02 to accelerometer register 0x41 (12 g range), waits 10 ms and reads it back into `range`.
6. `Core/Src/ist8310.c`: `IST8310_INIT()` holds PG6 low 50 ms, then high 50 ms, disables interrupts, sets 4-sample averaging and continuous mode (200 Hz per the comment), then `VerifyMegId()` expects chip ID 0x10.
7. `Core/Src/main.c`: sets `InitCheck` to true if the magnetometer ID matched, then enters the endless loop whether it matched or not.
8. `Core/Src/imu.c`: each loop, `BMI088_ReadAccelData()` reads 6 bytes from 0x12 and the range from 0x41, giving `accelValue` in g. `BMI088_ReadGyroData()` reads 6 bytes from 0x02, giving `gyroValue` in rad/s.
9. `Core/Src/ist8310.c`: `ReadIST8310Data()` reads 6 bytes from 0x03 and multiplies by `MAG_SEN` (0.3) to fill `meg_data` in uT.
10. `Core/Src/main.c`: the loop ends with `HAL_Delay(100)`, so it runs at just under 10 Hz. Results stay in globals; the code shown sends nothing over UART, USB or CAN, so view them in a debugger.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/README.md) | English notes on how IMUs, SPI and I2C work. Only the first part was available for this tour. The index notes that it says MPU6500 in places, but the code is for BMI088. |
| [`Core/Src/main.c`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/Core/Src/main.c) | Start-up order, global result variables, clock setup and the polling loop. |
| [`Core/Src/imu.c`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/Core/Src/imu.c) | BMI088 driver: chip select helpers, register read and write, reset, range setup, scaling. |
| [`Core/Inc/imu.h`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/Core/Inc/imu.h) | Prototypes for the BMI088 functions. |
| [`Core/Src/ist8310.c`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/Core/Src/ist8310.c) | IST8310 driver: reset, configuration, ID check, reading. Header credits Minghang Li, 2022. |
| [`Core/Inc/ist8310.h`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/Core/Inc/ist8310.h) | IST8310 data types, I2C address 0x0E, bus handle, reset pin and `MAG_SEN` scale. |
| [`Core/Inc/ist8310reg.h`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/Core/Inc/ist8310reg.h) | Named IST8310 register addresses and configuration values. |
| [`Core/Inc/main.h`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/Core/Inc/main.h) | Pin names: `Acc_Pin` PA4, `Gyro_Pin` PB0, `Mag_Pin` PG6. |
| [`Core/Src/spi.c`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/Core/Src/spi.c) | CubeMX SPI1 setup: PB3 clock, PB4 MISO, PA7 MOSI. |
| [`Core/Src/i2c.c`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/Core/Src/i2c.c) | CubeMX I2C3 setup: PA8 clock, PC9 data. |
| [`Core/Src/gpio.c`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/Core/Src/gpio.c) | CubeMX setup of the two chip selects and the magnetometer reset pin. |
| [`IMU.ioc`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/IMU.ioc) | CubeMX project file, used to change pins, clocks or peripherals. Contents not shown for this tour. |
| [`STM32F407IGHX_FLASH.ld`](https://github.com/zangyujie2004/IMU/blob/811d580a710ddbf40281d50308d408a0938662f1/STM32F407IGHX_FLASH.ld) | Linker script for running from flash. Contents not shown for this tour. |

## To run it on your robot

- Chip selects and magnetometer reset: change `Acc_Pin`, `Gyro_Pin` and `Mag_Pin` in `Core/Inc/main.h`, preferably through `IMU.ioc` so that `gpio.c` stays in step.
- The IST8310 reset pin is defined a second time as `IST8310_GPIOx` and `IST8310_GPIOp` in `Core/Inc/ist8310.h`. Change both places.
- SPI bus: `Core/Src/imu.c` uses `hspi1` directly in every read and write function. Replace it there if the BMI088 is on another SPI port, and update the pins in `Core/Src/spi.c`.
- I2C bus and address: set `IST8310_I2C` (now `hi2c3`) and `IST8310_I2C_ADDR` (0x0E) in `Core/Inc/ist8310.h`. Pins are in `Core/Src/i2c.c`.
- Clock: PLL values are in `SystemClock_Config()` in `Core/Src/main.c`. Recalculate them if the board has a different crystal.
- Accelerometer range: change the 0x02 written to register 0x41 in `BMI088_UserInit()`. The scale follows the range read back: 0x00 to 0x03 mean 3, 6, 12 and 24 g.
- Loop rate: replace `HAL_Delay(100)` in `Core/Src/main.c` with a timer or task for control use, and raise the SPI speed (prescaler 256 in `Core/Src/spi.c`).
- Mounting direction: no axis remapping exists. Add any sign changes or rotation to the robot frame after the read calls.

## Worth reusing

- `ist8310.c`, `ist8310.h` and `ist8310reg.h`: small IST8310 driver with an ID check. Needs STM32 HAL, an I2C handle, one reset pin and `i2c.h`.
- `BMI088_ReadReg_ACCEL()` and `BMI088_ReadReg_GYRO()` in `imu.c`: show that accelerometer reads need one extra dummy byte and gyro reads do not. Need `hspi1` and the pin names in `main.h`.
- `BMI088_ReadAccelData()` and `BMI088_ReadGyroData()` in `imu.c`: byte joining and scaling to g and rad/s. Depend on the register read functions above.
- `IMU.ioc` with `spi.c`, `i2c.c` and `gpio.c`: a starting pin setup for these sensors on this STM32F407 board.

## Watch out

- `BMI088_WriteReg()` always drives the accelerometer chip select. The gyro reset works around this by also holding the gyro select low, so both chips are selected at once. Write a separate gyro write function before setting gyro registers.
- Gyro range is never written. `BMI088_ReadGyroData()` assumes 2000 degrees per second, so changing the range register without changing the scale gives wrong values.
- The BMI088 IDs are never checked. The gyro ID is only stored in `return_data`, the accelerometer ID is not read, and `InitCheck` covers only the magnetometer and is not used afterwards.
- HAL return values are ignored in both drivers. A failed SPI or I2C transfer can leave old or undefined bytes that are scaled as real data. SPI calls block for up to 1000 ms.
- If accelerometer register 0x41 reads back as anything but 0x00 to 0x03, the scale stays 0 and all three `accelValue` entries become 0 with no error.
- `BMI088_Init()` writes the accelerometer power control register 0x7D but never 0x7C. Compare the start-up sequence with the BMI088 datasheet if readings stay at zero.
- No gyro bias removal, magnetometer calibration, filtering, temperature reading or fusion. The slow polling loop is not suitable for gimbal or chassis control as it stands.
- No license is stated, and the IST8310 files carry a Minghang Li copyright notice. Ask the authors before copying code into a published project.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
