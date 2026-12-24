# Supercapacitors and power: common problems

Batteries, power wiring, converters and supercapacitor boards. If power cuts out at switch-on, check inrush current first: newer packs trip at about 85 A. Discharge supercapacitors before you touch a board.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Battery cuts out or voltage drops](#battery-cuts-out-or-voltage-drops) · [Battery care and mounting](#battery-care-and-mounting) · [Chassis power and the referee system](#chassis-power-and-the-referee-system) · [Voltage converters](#voltage-converters) · [Supercapacitor board design](#supercapacitor-board-design) · [Supercapacitor board faults](#supercapacitor-board-faults)

## Battery cuts out or voltage drops

**Newer battery (Matrice 4D) shuts off the moment it powers the robot or drone, with LED4 flashing fast. Why?**  
Add a soft-start stage that keeps inrush below 35 A, and reduce input capacitance on the supercapacitor board. The pack trips at 85 A +/-10 A (TB48: 200 A), and empty ESC or supercapacitor-board input capacitors look like a short. One user also measured a slow trip at about 40 A after about 10 s. Repeated trips can damage the battery MOSFETs. If a pack still gives output when switched off, stop using it. <sub>tested, staff; 2022 to 2026 · threads [1](https://bbs.robomaster.com/article/715739), [2](https://bbs.robomaster.com/article/713040), [3](https://bbs.robomaster.com/article/713234), [4](https://bbs.robomaster.com/article/445445)</sub>

**Which parts work for a soft-start board?**  
Use a hot-swap chip with a controlled voltage ramp. TI LM5069 at 2.5 V/ms: 8 A peak measured on a 48 V drone. Another team used TPS2491DGSR with four parallel NTMFS5C628NLT1G; its v2 added 22 pF gate to source, two parallel SS58 flyback diodes and 100 nF at the input. MX5069HD is discontinued. Bench-test first, as some parts burned out. <sub>tested; 2025 to 2026 · threads [1](https://bbs.robomaster.com/article/715739), [2](https://bbs.robomaster.com/article/713234)</sub>

**Two newer batteries in series: the second will not turn on, LED2 and LED4 flash three times.**  
Keep the load disconnected until both packs are on. One active pack already puts voltage on the string, so the other sees load current as a short. Fit a relay, air switch or anti-spark plug (XT90S, AS120, AS150) on the bus, or a soft-start module with undervoltage lockout. Pair packs with matching batch, cycle count, health, voltage and internal resistance. <sub>tested, staff; 2025 · threads [1](https://bbs.robomaster.com/article/445445), [2](https://bbs.robomaster.com/article/715739), [3](https://bbs.robomaster.com/article/713040)</sub>

**Voltage is normal with no load but collapses under load, or the robot reboots when bumped.**  
Push the battery in until the latch clicks. Then remove it and measure across the closed switch of the battery rack: a faulty one read about 2 ohms and must be replaced. Next, check the wiring and each board for a short; that was the suspect when 24.8 V fell to 3.5 V under load. Do not count on the battery's protection to cut off. <sub>tested; 2015 to 2021 · threads [1](https://bbs.robomaster.com/article/7841), [2](https://bbs.robomaster.com/article/844), [3](https://bbs.robomaster.com/article/512)</sub>

**Control boards die when the battery is switched on, but work on a bench supply.**  
Put a soft-start stage after the battery switch, before any control board. A poor rocker switch can cause voltage spikes at power-on: one team lost two type C boards with a homemade holder, then added soft start. Also check that the 24 V and GND traces are wide enough. A bench supply test does not prove that a board survives battery power-on. <sub>tested; 2017 to 2025 · threads [1](https://bbs.robomaster.com/article/1316386), [2](https://bbs.robomaster.com/article/3163)</sub>

## Battery care and mounting

**Batteries swell, or get over-discharged in long tuning sessions. How do we prevent it?**  
Add a low-voltage alarm. One team's buzzer sounds below 22.5 V; this is approximate, as some packs trigger it with two charge bars left. Keep cells between 2.75 V and 4.2 V, and do not store packs full, because gas builds up. Check stored packs. Take swollen ones out of use and never puncture them. <sub>tested; 2015 to 2025 · threads [1](https://bbs.robomaster.com/article/803658), [2](https://bbs.robomaster.com/article/1062)</sub>

**How do we build our own battery holder?**  
TB47/TB48: use copper contact blades in an anodized block, fiberglass (not carbon fiber) beside the latch, and a 30 mm hook-and-loop strap. Household plug blades are thicker and may deform the battery socket. Matrice 4D: a DJI Air 3 battery connector (search MF168) carried 400 W for about 10 minutes with little heating. Print in black: a green holder was stopped at inspection. <sub>tested; 2019 to 2026 · threads [1](https://bbs.robomaster.com/article/1889405), [2](https://bbs.robomaster.com/article/714504), [3](https://bbs.robomaster.com/article/354231), [4](https://bbs.robomaster.com/article/6091)</sub>

**Can we connect two batteries in parallel?**  
Avoid it. The fuller pack charges the other, and paralleling weakens short-circuit protection. On a ground robot, give each pack its own loads, with both still routed through the referee system. If a drone must run TB48 packs in parallel, connect them only at equal voltage, ideally both full. Check the current rules on battery count and total energy. <sub>tested; 2018 · threads [1](https://bbs.robomaster.com/article/4557), [2](https://bbs.robomaster.com/article/4552), [3](https://bbs.robomaster.com/article/4257)</sub>

**Where can we still get TB47/TB48 batteries, and how do we judge used ones?**  
TB47/TB48 were reported out of production in October 2024. Ask a DJI enterprise dealer for packs retired from Matrice 600 drones, or buy second-hand, and check their condition. Forum thread 9289 has a manual in Chinese (V2.4, June 2024) on refused charging, used packs and disposal. Do not open a pack: a short inside can start a fire. <sub>tested; 2017 to 2024; older gear · threads [1](https://bbs.robomaster.com/article/9289), [2](https://bbs.robomaster.com/article/55538), [3](https://bbs.robomaster.com/article/8227), [4](https://bbs.robomaster.com/article/3292)</sub>

## Chassis power and the referee system

**The referee system shows more chassis power than we measure. What is wrong?**  
Look for a ground path first. Unplug signal cables and test continuity from chassis load ground to gimbal, shooter, mini PC and frame; there must be none. Link boards by CAN without a ground wire, or put a resistor in the signal ground (0.5 ohm and 10 ohm were suggested). Then swap the power control board: one bad board added about 20 W. A gap of 3 to 4 W is normal. <sub>tested; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/8263), [2](https://bbs.robomaster.com/article/8397), [3](https://bbs.robomaster.com/article/5850), [4](https://bbs.robomaster.com/article/5407)</sub>

**Should power limiting use referee system data or our own sensor?**  
Measure voltage and current on your own board, and calculate chassis power and buffer energy there. Use referee data only as a correction, because it arrives with a delay and can be wrong. Keep a margin of a few watts or some tens of joules of buffer energy instead of controlling exactly to the limit. <sub>2018 to 2024 · threads [1](https://bbs.robomaster.com/article/18505), [2](https://bbs.robomaster.com/article/5407), [3](https://bbs.robomaster.com/article/4121)</sub>

**What counts toward the chassis power limit, and may a motor have its own battery?**  
The limit applies to power leaving the chassis output (2017-2019 answers). Supercapacitor charging counts; energy the capacitors add behind that output does not. Gimbal and friction wheel motors on the gimbal output did not count. Separate batteries were refused in 2015: all power had to pass through the referee system, with a DC-DC converter for 12 V. Check the current manual. <sub>staff; 2015 to 2018; older gear · threads [1](https://bbs.robomaster.com/article/4895), [2](https://bbs.robomaster.com/article/3526), [3](https://bbs.robomaster.com/article/621), [4](https://bbs.robomaster.com/article/271)</sub>

**How do we measure and log power on a moving robot?**  
The simplest way is a ready-made power meter; one is enough if it feeds all four chassis motors. For logging, one team used CC6920SO-30A Hall sensors (30 A max) and a BT04A Bluetooth module streaming to VOFA+ with JustFloat. Another put sensing on a distribution board of the official size, covering the XT60 and four XT30 ports and reporting over CAN. <sub>staff; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/761376), [2](https://bbs.robomaster.com/article/5597)</sub>

## Voltage converters

**Onboard computer reboots when the robot accelerates, or burns out on hard braking or landing.**  
Replace the 19 V buck module with a buck-boost supply. A worn TB47S sagged to about 21 V, too little headroom for a buck, and motor back-EMF probably caused the burnouts. An open MP2980 design held 19 V at 16 V input and gives 12.5 A continuous. HIT Weihai's 8 A version is in thread 43211; use the files corrected on 22 Oct 2024. <sub>tested, staff; 2019 to 2025 · threads [1](https://bbs.robomaster.com/article/557308), [2](https://bbs.robomaster.com/article/43211), [3](https://bbs.robomaster.com/article/6073)</sub>

**Motors hit undervoltage protection on a low battery. Boost converter or capacitors?**  
Use a capacitor board if battery current is the problem: it supplies the peaks (one measured about 1300 W). An LM5122 boost to 29.2 V with about 2 mF raises the voltage, but does not relieve the battery, since motor current is fixed at a given torque. A passive capacitor bank stopped joint motor trips on a wheel-legged robot, but shortens battery and capacitor life. <sub>2026 · threads [1](https://bbs.robomaster.com/article/1936347), [2](https://bbs.robomaster.com/article/1884440)</sub>

**How do we get 24 V for the gimbal and referee system on a 48 V drone?**  
Use a 48 V to 24 V buck converter. HIT Shenzhen's open design uses an LM5145: 36-60 V in, 24 V 15 A out. They later recommended LM5148, or LTC7820 for less weight. Tapping the 24 V midpoint loads the lower battery more. The open MP9931 module needs FCCM mode and an added diode between BST and Vdrv, and is not proven at an event. <sub>2024 to 2026 · threads [1](https://bbs.robomaster.com/article/1882851), [2](https://bbs.robomaster.com/article/29524)</sub>

**What should step the supply down to 5 V for control boards?**  
Use a buck converter such as the TPS5430, or a small ready-made BEC module from a reputable seller. Do not use a linear regulator such as the AMS1117 for a large drop or high current: 12 V to 5 V at 2 A wastes 14 W as heat. First check whether the 5 V output on your official hardware has enough capacity. <sub>2017 · threads [1](https://bbs.robomaster.com/article/3572), [2](https://bbs.robomaster.com/article/3159)</sub>

## Supercapacitor board design

**We have no supercapacitor experience. Which design should we start from?**  
Start with HKUST ENTERPRIZE's 2024 board: github.com/hkustenterprize/RM2024-SuperCapacitorController (STM32F334RBT6, up to 500 W). The team advises against starting with its 2025 version, which is harder to debug. Do not build Guilin University of Technology's RM2024 Lite; its authors report hardware flaws and point to RM2025 PLUS. Plan several revisions and get experienced supervision. <sub>2019 to 2025 · threads [1](https://bbs.robomaster.com/article/761385), [2](https://bbs.robomaster.com/article/54930), [3](https://bbs.robomaster.com/article/54127), [4](https://bbs.robomaster.com/article/9452)</sub>

**Which converter topology should a supercapacitor board use?**  
Use a bidirectional buck-boost: one team reports using the bank down to below 1 V. A half bridge is simpler but charges only up to battery voltage. A single boost stage cannot discharge the bank below the ESCs' minimum start voltage. In a four-switch board with side A above B, keep half bridge B on and switch A; with B above A, do the reverse. A reader says HKUST's RM2024 report V1.1 swaps this. <sub>2021 to 2025 · threads [1](https://bbs.robomaster.com/article/9487), [2](https://bbs.robomaster.com/article/54127), [3](https://bbs.robomaster.com/article/8435)</sub>

**How do we choose the capacitor bank and calculate its energy?**  
Keep every cell below its rated voltage. Two designs use ten 2.7 V cells in series; twelve give more margin but less capacitance (twelve 100 F cells make about 8.3 F). Keep bank resistance low, because it limits power. Energy = 1/2 x C x U^2, with C the series capacitance. The 2020 manual counted rated voltage, not actual voltage, so check the current method and limit. <sub>2019 to 2025 · threads [1](https://bbs.robomaster.com/article/716372), [2](https://bbs.robomaster.com/article/17423), [3](https://bbs.robomaster.com/article/5701), [4](https://bbs.robomaster.com/article/6578)</sub>

**Current readings on our supercapacitor board are noisy or wrong. What should we change?**  
Sense on the high side: low-side sensing shifts ground against the referee system. Pick an amplifier with bandwidth at least about 5 times the switching frequency; an INA240 (about 400 kHz) was too slow at 180 kHz. Time the ADC sampling to the PWM. An RC filter cuts noise but slows the current loop. Keep excess solder off the shunt, or each board needs its own calibration. <sub>2022 to 2025 · threads [1](https://bbs.robomaster.com/article/803768), [2](https://bbs.robomaster.com/article/714471), [3](https://bbs.robomaster.com/article/8435)</sub>

**Supercapacitor charging pushes the chassis over the power limit on sudden acceleration.**  
Lower the charging power, or stop charging, before moves that need high chassis power, and keep a margin: the charging loop reacts too slowly to a load jump. One team put a battery-current loop with current feedforward between the buffer-energy and inductor-current loops and held 30 J +/-3 J, after a dip to about 18 J. As a fallback, cut your limit when the referee system reports an over-power penalty. <sub>2019 to 2025 · threads [1](https://bbs.robomaster.com/article/716372), [2](https://bbs.robomaster.com/article/5407)</sub>

## Supercapacitor board faults

**Our supercapacitor board burns out or stops working on the robot. What should we check?**  
Discharge the capacitors, then look for dropped screws, loose connectors and broken wires: these were the only failures on Zhejiang University's 2026 board. Next check for cold joints (worst on current-sense pads) and wrong or fake parts. If MOSFETs keep failing, check gate voltage, not just the current rating. Match exact part suffixes: a 1473L fitted instead of a 1473 blew up. Cover the board. <sub>2019 to 2026 · threads [1](https://bbs.robomaster.com/article/1936347), [2](https://bbs.robomaster.com/article/18505), [3](https://bbs.robomaster.com/article/5701)</sub>

**What is a safe order for testing a newly soldered supercapacitor board?**  
For the Guilin Lite/Plus boards: 1) Check rails to GND for shorts. 2) Feed the battery port 24 V limited to 0.5 A; hitting the limit means a soldering fault. 3) Check the 10 V and 4 V rails. 4) Flash the ADC_Fitting code, set 24 V 5 A and put a 5 A load on the capacitor port. Unloaded output should be about 21 V (Lite) or 15 V (Plus), with under 0.1 A input. Below 5 V under load means a fault. <sub>2025 · thread [1](https://bbs.robomaster.com/article/714471)</sub>

**A rail on the supercapacitor board is shorted to ground. Which parts are likely?**  
From the Guilin Lite/Plus maintenance guide: 24 V short: TVS diode, both half-bridge MOSFETs or the auxiliary supply. 10 V short: gate driver, possibly the MOSFETs too. 4 V short: TVS, LDO or a failure on the 3.3 V side. If it cannot carry a 5 A load, check half-bridge soldering, the 10 V rail, MOSFETs and drivers. <sub>2025 · thread [1](https://bbs.robomaster.com/article/714471)</sub>

**An empty supercapacitor bank will not charge, or burns the diode or charger.**  
Charge with controlled current or power from 0 V up. An empty bank looks almost like a short, so never connect it straight to a battery or through a plain boost converter, where 24 V flows through the inductor and diode. If you drive a cheap constant-current module from an STM32 DAC, add separate current protection: one user's modified modules repeatedly stopped limiting current. <sub>staff; 2019 to 2021 · threads [1](https://bbs.robomaster.com/article/8145), [2](https://bbs.robomaster.com/article/5575), [3](https://bbs.robomaster.com/article/6739), [4](https://bbs.robomaster.com/article/5407)</sub>

**What are the CAN frames and known bugs of the HITSZ open-source supercapacitor board?**  
Feedback is ID 0x211, 8 bytes, low byte first: input voltage, capacitor voltage, input current, target power. The command is ID 0x210, 2 bytes, high byte first: target power. Firmware V1.4 (July 2025) has a bug: go back to the earlier version, or set the HRTIM ADC trigger to Timer A compare unit 3. Reduce chassis power when capacitor voltage is low. <sub>2025 · thread [1](https://bbs.robomaster.com/article/17423)</sub>

**Wireless charging pushes current into the battery, or detects a receiver that is not there.**  
Backflow: enable CAN on the receiver so it runs only when the supercapacitor board is on and the bank is not full (SUSTech ARTINX design, 120 W, within 1 cm). False detection: use single-point grounding, add bst resistors to the gate drivers and test with a noisy supply. One team mistook ripple on the venue supply for a receiver and did not charge in matches. <sub>2026 · threads [1](https://bbs.robomaster.com/article/1942375), [2](https://bbs.robomaster.com/article/1890297)</sub>
