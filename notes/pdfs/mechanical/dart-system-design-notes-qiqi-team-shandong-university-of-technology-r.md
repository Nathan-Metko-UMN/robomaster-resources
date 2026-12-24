# Dart system design notes, Qiqi team, Shandong University of Technology (RM2024)

<!-- source: https://bbs.robomaster.com/article/60842 -->
<!-- section: mechanical/dart -->
<!-- about: How an award-winning RM2024 dart system uses springs, a ball-screw preload, a revolver-style reload ring and ring-tailed TPU darts. -->

Short design write-up of the spring-powered dart launcher and darts that won a RoboMaster 2024 best creative design award, by the Qiqi team of Shandong University of Technology. It explains choices and reasons, but gives no test data or spring figures.

[Chinese Word file](https://bbs-web-static.robomaster.com/bbs-prod/6e77f9adb89f46e3ad660ba9ebb4ddc8/%E5%B1%B1%E4%B8%9C%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E9%BD%90%E5%A5%87%E6%88%98%E9%98%9F%E9%A3%9E%E9%95%96%E7%B3%BB%E7%BB%9F%E5%88%9B%E6%96%B0%E6%80%A7%E8%AE%BE%E8%AE%A1%E5%BF%83%E5%BE%97.docx) · [Forum post](https://bbs.robomaster.com/article/60842) · Qiqi, Shandong University of Technology · 2024

## Key points

- The team dropped friction wheels for spring launch because the wheels' behavior drifted over time, so launch energy and accuracy varied. They report much steadier launches with springs, but give no spread or hit-rate numbers.
- Charging: a 3508 motor pulls the launch slide back to its lock position through a timing belt. An elastic lever latch holds the slide, and a servo releases it.
- Energy store: four high-strength steel springs in parallel. One end is fixed to a motor-driven ball screw, so preload, and with it launch energy, can be adjusted continuously.
- A 4x-speed pulley set of braided steel cable and V-groove bearings links the springs to the slide. It was chosen for low stretch, low weight and a long acceleration stroke.
- Reloading uses a large ring around the launch rail, modeled on a revolver cylinder. A friction wheel turns it and a push-pull solenoid stops it in position. The team finds it simpler to control than linkage reloaders.
- The launcher's yaw axis uses a ball screw for axial stiffness, less play and resistance to launch shock. A timing belt drives the screw to save chassis space and improve accuracy.
- Dart: X-shaped front wings for attitude control and a ring tail for stabilizing moment with low drag and weight, which helps move the center of mass forward.
- Dart materials: 3D-printed TPU body, carbon fiber plate X-wings and a carbon tube to the tail. Front and rear sections are separate and join with locating pins for quick, repeated disassembly.
- Problems solved: a driven magazine retainer would have been cramped and hard to control, so rubber bands hold the magazines. The reload ring was too big to machine whole, so it was made in segments.
- The ring tail was hard to print accurately in TPU and took repeated tests and shape changes. The final print settings are not given.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
