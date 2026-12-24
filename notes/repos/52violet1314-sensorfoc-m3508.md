# Sensor_FOC: custom FOC motor driver firmware for the DJI M3508 (STM32F405, STM32G431)

<!-- source: https://github.com/52Violet1314/SensorFOC_M3508 -->
<!-- section: electrical/motor-drivers -->
<!-- about: Custom FOC firmware for the DJI M3508 on an STM32F405 with CAN control and fault codes, plus a Simulink model; the main STM32G431 version is described but its folder does not open. -->

Field-oriented control firmware that drives a DJI M3508 motor on a 24 V bus using a magnetic encoder, plus a Simulink model. The author presents it as an experimental project; current and speed loops are marked done, sensorless control is not. No team or robot is named.

[Repository](https://github.com/52Violet1314/SensorFOC_M3508) · C · license: not stated · last change 2026-10-12

## What you need

- Motor: DJI M3508, 7 pole pairs, 24 V bus
- Driver board with STM32F405 at 168 MHz (first version) or STM32G431 at 168 MHz (main version); no board design is mentioned
- Magnetic encoder with SIN/COS outputs: the F405 samples it with its ADC, the G431 receives externally sampled values over UART4. The G431 also has reserved drivers for AS5600, MT6701 and Hall sensors
- CMake 3.20+, Ninja and the `arm-none-eabi-gcc` toolchain
- STM32CubeMX, only to regenerate code after changing the `.ioc` file
- Keil MDK-ARM, optional, for the G431 project
- MATLAB/Simulink with Simscape Electrical or Specialized Power Systems, for the simulation
- CAN bus at 1 Mbps to command the F405 version

## Build and run

1. Before power-up, check bus voltage, current-sensor zero offsets, encoder direction and power-stage protection.
2. Build the F405 firmware: `cd F405_M3508_FOC`, then `cmake --preset Debug`, then `cmake --build --preset Debug`. Output goes to `build/Debug`.
3. The G431 build uses the same two CMake commands in `G431_M3508FOC`, or `MDK-ARM/FOC.uvprojx` in Keil, but that folder does not open in this repository.
4. Command the F405 with CAN standard frame `0x91`, DLC 8: byte 0 is the mode, bytes 1-2 a signed big-endian int16 value, the rest 0.
5. Modes: `0x01` iq current (value / 1000 A), `0x02` speed (value in rpm), `0x03` single-turn position (value * pi / 30000 rad).
6. Read feedback frame `0x78`, sent every 10 ms: iq in mA, speed, position (2 bytes each, high byte first), then temperature and error code.
7. Error codes in `0x78`: `0x01` undervoltage, `0x02` overvoltage, `0x03` invalid encoder, `0x04` overtemperature.
8. For the simulation, open `FOC_Simulation/FOC.slx` in Simulink.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/52Violet1314/SensorFOC_M3508/blob/main/README.md) | Overview, CAN protocol, motor parameters, build commands and to-do list (Chinese) |
| [`F405_M3508_FOC/`](https://github.com/52Violet1314/SensorFOC_M3508/tree/main/F405_M3508_FOC) | STM32F405 firmware: CMake and CubeMX project with FreeRTOS, USB CDC and CAN1 |
| `F405_M3508_FOC/CAN_Control_Commands.xlsx` | Example CAN frames ready to copy |
| `FOC_Simulation/FOC.slx` | Simulink model of motor, inverter, current and speed loops, SVPWM, Hall angle estimate and sliding mode observer |
| [`G474EtherCAT_FOC/`](https://github.com/52Violet1314/SensorFOC_M3508/tree/main/G474EtherCAT_FOC) | STM32G474 EtherCAT project; not described in the README |
| [`iRDT_Driver_BareMetal_EtherCAT_V1.2.0/`](https://github.com/52Violet1314/SensorFOC_M3508/tree/main/iRDT_Driver_BareMetal_EtherCAT_V1.2.0) | By its name, a bare-metal EtherCAT driver, V1.2.0; not described in the README |
| [`G431_M3508FOC`](https://github.com/52Violet1314/SensorFOC_M3508/blob/main/G431_M3508FOC) | Entry for the main STM32G431 version; does not open as a folder |
| [`G431_3505`](https://github.com/52Violet1314/SensorFOC_M3508/blob/main/G431_3505) | Not listed as a folder and not described in the README |
| [`F405_v11_baseline`](https://github.com/52Violet1314/SensorFOC_M3508/blob/main/F405_v11_baseline) | By its name, an earlier F405 baseline; not listed as a folder and not described in the README |
| [`Video/`](https://github.com/52Violet1314/SensorFOC_M3508/tree/main/Video) | Experiment records |
| [`filter_dump.txt`](https://github.com/52Violet1314/SensorFOC_M3508/blob/main/filter_dump.txt) | Experiment log or intermediate analysis data |

## Good to know

- The README calls the STM32G431 version the main one, but its folder does not open here. Its features below may therefore not be available as source code.
- G431 control: 10 kHz current loop (incremental PI on iq and id, output limited to +/-13 V) inside a 1 kHz speed loop. Startup is 500 ms alignment, 1 s ramp, then 300 ms blend to the encoder angle.
- F405 control: 10 kHz center-aligned PWM, open-loop V/F start at 100 RPM, and current, speed and position target modes. It samples phase voltages and currents, bus voltage, encoder SIN/COS and temperature.
- Motor values the author measured: Rs = 0.194 ohm, Ls = 0.097 mH, flux linkage about 0.005 Wb. Recheck these and the loop gains for a different motor or board.
- Open problem: iq and id still carry a residual AC component. Encoder amplitude and ellipse compensation is listed as the planned fix.
- The sliding mode observer with PLL (sensorless angle estimate) is written but disabled in firmware, because no-load current was too small to extract back-EMF. It still needs testing under load.
- Debugging: the G431 prints VOFA+ format data over USART2 at 1 kHz; the F405 prints diagnostics over USB CDC.
- The README gives no flashing steps, schematic, PCB files or wiring, and warns against using the parameters on untested hardware. It does not explain the two EtherCAT folders.
- No license is stated. The README asks people to get the author's permission before redistributing the code or using it commercially.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
