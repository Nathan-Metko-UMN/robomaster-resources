# XJTLU GMaster balancing infantry technical report (RMUC 2022): coaxial four-mecanum chassis

<!-- source: https://bbs.robomaster.com/article/9097 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: Full 2022 report on a balancing infantry with four coaxial mecanum wheels: suspension, balance control, buck-boost supercapacitor, auto-aim and power rune. -->

111-page 2022 report by GMaster (Xi'an Jiaotong-Liverpool University) on a balancing infantry with four mecanum wheels on one axis, covering mechanics, supercapacitor, control and vision. Many numbers and part names are missing from the extracted text used for this note. Rules cited are from 2022.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202209/21/171508xmjjmmm7citm7qou.attach/%E8%A5%BF%E4%BA%A4%E5%88%A9%E7%89%A9%E6%B5%A6%E5%A4%A7%E5%AD%A6%20%E5%8A%A8%E4%BA%91%E7%A7%91%E6%8A%80GMaster%20%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9097) · 111 pages · GMaster, Xi'an Jiaotong-Liverpool University · 2022

## Key points

- Why four mecanum wheels on one axis: two-wheel balancing robots cannot move sideways. This layout can translate and spin while balancing. The team found one wheel order creates a yaw torque during sideways motion, so it chose the order that cancels it (diagram on p. 15).
- Suspension: a parallel double-crank linkage joins the two wheels on each side, so all four stay on the ground with equal load. Independent suspension was rejected because uneven wheel loads make balance tuning hard. Springs on steel shafts with linear bearings were added later for the bumpy road.
- Single-sided wheel mounts bent under load and the wheels splayed outward on the test chassis. Bracing the motor plate, checked with FEA, reduced this. The frame is aluminum square tube and plate with no welding, with carbon-and-printed inserts at the highest-stress joints.
- Control: velocity, pitch angle and pitch rate loops run in series for forward motion. Sideways motion and rotation go straight through mecanum inverse kinematics to wheel speed loops, with no chassis heading loop. Gearbox backlash still causes a slight sway at rest.
- Unexplained loss of balance was traced to the balance task having too low a priority; sensor and chassis tasks were raised to real-time. Loss of control at high speed came from a weak pitch-rate loop and was fixed by retuning.
- Supercapacitor: a bidirectional buck-boost stage sits beside the battery-to-chassis line, so chassis voltage stays at battery level and the capacitors can be drained deeply. The inductor examples give 22.6 uH for buck (25 V in, 4.8 A out, 288 kHz, 20% ripple) and 21.7 uH for boost (10 A out).
- Power control: a buffer-energy loop sets chassis input power and a second loop scales motor current to hold a capacitor target. Fixed targets nearly took control from the operator during recharge, so the target now freezes at the present charge while the operator is driving.
- Power rune: detection moved from thresholding and contours to a five-keypoint network, deployed only after the regional because computing power was short. Speed is fitted to a sine curve, first by gradient descent, then by least squares that fits four parameters once and then only the phase. RMSE checks reject bad fits.
- Trajectory compensation moved from closed-form equations to fourth-order Runge-Kutta with air drag. Drag coefficients used are 0.47 for small and 0.275 for large projectiles, with air density 1.169 kg/m3.
- Limits the team admits: not suited to ramp jumps or going down steps, short damper travel, riveted tubes that build up alignment error, and difficult repairs because assembly order is fixed. Spinning on the bumpy road shakes the gimbal too much for longer shots.

## Where to look

| Pages | Topic |
|---|---|
| 5-7 | Comparison of other schools' balancing robots |
| 8-12 | Target functions and robot parameters |
| 13-23 | Chassis, suspension, wheel modules, frame |
| 23-27 | Gimbal, shooter, double-barrel switching |
| 28-47 | Supercapacitor design, algorithms, boards |
| 49-57 | Software structure, operator UI and simulator |
| 57-59 | Omnidirectional balance control |
| 60-63 | Gimbal feedforward and chassis power control |
| 63-66 | Test methods and results |
| 66-74 | Neural network armor detection |
| 75-82 | Power rune detection and sine fitting |
| 82-88 | Trajectory model, Kalman filter, Runge-Kutta |
| 88-95 | Least-squares fitting and particle filter |
| 95-98 | Rejected methods, pros and cons |
| 99-106 | Version history and problem log |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
