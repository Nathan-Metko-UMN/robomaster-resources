# Materials and machining: common problems

This page covers materials, machining, 3D printing, screws, welding and CAD files for robot parts. First check that through holes are larger than the screws and that the drawing states the fit of every shaft and bearing.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [Parts do not fit](#parts-do-not-fit) · [Loose or stuck screws](#loose-or-stuck-screws) · [Material choice](#material-choice) · [Cutting and drilling](#cutting-and-drilling) · [3D printing](#3d-printing) · [Covers and shells](#covers-and-shells) · [Welding](#welding) · [CAD files and ordering](#cad-files-and-ordering)

## Parts do not fit

**The screw holes in two bolted plates do not line up. What hole size should we draw?**  
Draw the through hole larger than the screw: one design guide adds 0.2 mm, or use the clearance hole size from a standards table. A 3 mm hole leaves an M3 screw no clearance, so on a four-hole pattern often only one hole lines up. <sub>2015 to 2018 · threads [1](https://bbs.robomaster.com/article/1655), [2](https://bbs.robomaster.com/article/5166)</sub>

**Parts are within tolerance or match the drawing but still do not fit together. What should we change?**  
Send the mating part to the shop with the drawing so the machinist can check the fit. In the design, leave one place in the dimension chain adjustable, or finish one feature after assembly, because small errors add up. Do not drill dowel pin holes in separate parts beforehand; they will not line up at assembly. Do not tighten every tolerance, since cost climbs steeply. <sub>2016 to 2019 · threads [1](https://bbs.robomaster.com/article/5279), [2](https://bbs.robomaster.com/article/2092), [3](https://bbs.robomaster.com/article/2168)</sub>

**A bearing slides off its shaft, or a shaft seizes in its coupling. How do we get the fit right?**  
Write the shaft tolerance on the drawing; without it the shop cannot know the fit. Pick the bearing or coupling from standard sizes first, then size the shaft to it. For couplings, use hole-basis tolerances with a clearance or transition fit, a smooth finish and grease. To glue a bearing in its bore, use an anaerobic retaining compound such as type 638. <sub>tested; 2015 to 2021 · threads [1](https://bbs.robomaster.com/article/1655), [2](https://bbs.robomaster.com/article/4396), [3](https://bbs.robomaster.com/article/8580)</sub>

**Interlocking plates do not slot together to full depth. Why?**  
Add a small relief hole at each inside corner of the slot; 2.6 mm is one example. The milling cutter is round and leaves a radius in the corner, so the mating plate cannot seat fully. <sub>2019 · thread [1](https://bbs.robomaster.com/article/6388)</sub>

## Loose or stuck screws

**Screws keep coming loose during matches. How do we lock them?**  
Use threadlocker type 222 or 243: first 1 to 3 threads dry, then a bit more than 1/3 of the thread length. Plastic-insert nuts keep a loose bolt from falling off; sources disagree on how well they lock. Draw a marker line across screw head and part; a broken line shows movement. Nord-Lock washers and double nuts also help. Sources split on spring washers; vibration tests cited in one show no locking. <sub>2018 to 2019 · threads [1](https://bbs.robomaster.com/article/4396), [2](https://bbs.robomaster.com/article/5152), [3](https://bbs.robomaster.com/article/5312)</sub>

**A screw snapped off or is glued in solid. How do we get it out?**  
For a snapped screw, use a left-hand drill bit; one builder cleared a yaw shaft this way. Another team's grub screws, set in a large blob of strong threadlocker, came out only with the shaft clamped in a lathe chuck. Use a small amount, and no high-strength type on small grub screws or joints you will open again. <sub>tested; 2017 · threads [1](https://bbs.robomaster.com/article/2975), [2](https://bbs.robomaster.com/article/3367)</sub>

**Is a set screw enough to fix a smooth round shaft to a flange or coupling?**  
Not reliably. The set screw needs a flat to press on, so machine part of the shaft to a D shape. Other options are a key or a keyless locking bushing (expansion sleeve). <sub>2022 · thread [1](https://bbs.robomaster.com/article/9072)</sub>

## Material choice

**Which plate and tube should we use: carbon fiber, fiberglass, aluminum or plastic?**  
Most teams use aluminum square tube plus carbon fiber or fiberglass plate. Carbon fiber is light, stiff and tougher than fiberglass of the same thickness, but expensive and weaker in twisting. On a tight budget use FR-4 fiberglass, or aluminum plate, which is strong enough but heavier. Nylon suits protective panels, not load-bearing parts. POM is a cheap engineering plastic. <sub>2018 to 2022 · threads [1](https://bbs.robomaster.com/article/3527), [2](https://bbs.robomaster.com/article/4094), [3](https://bbs.robomaster.com/article/8990), [4](https://bbs.robomaster.com/article/7042)</sub>

**Which aluminum alloy should we use, and why do pin holes in 6061 parts turn oval?**  
Use 6061 for most parts: it is strong enough and cheap. Use 7075 for highly loaded parts, such as gearbox parts that hold pins. One team's 6061 hub gearbox had stretched pin holes after a season, because acceleration and braking load the pins back and forth. 7-series is close to twice as strong for a bit over 2 times the price, but ordinary processes cannot bend or weld it. <sub>2015 to 2026 · threads [1](https://bbs.robomaster.com/article/1587), [2](https://bbs.robomaster.com/article/6494), [3](https://bbs.robomaster.com/article/1882601)</sub>

## Cutting and drilling

**Can our laser cutter cut carbon fiber or fiberglass plate?**  
No, not an ordinary laser cutter. Send the plate to an outside shop or cut it on a CNC router. A laser suits acrylic, wood and fabric. For 5 mm acrylic, one team's starting point on a Zhengtian laser is power 30 to 35 and speed about 6. Settings depend on the machine, so test on scrap. <sub>2017 to 2020 · threads [1](https://bbs.robomaster.com/article/7635), [2](https://bbs.robomaster.com/article/3694)</sub>

**Which machine should our team buy first for robot parts?**  
A CNC router: it cuts wood, aluminum, fiberglass and carbon fiber plate accurately enough for most parts. Small gear teeth are hard for it; wire cutting can make those. Avoid hand-sized lathes and mills: one 2015 team got half an axle from a whole night of work, and the lathe burned out the next day. If you are short of people, send parts out instead. <sub>2015 to 2019 · threads [1](https://bbs.robomaster.com/article/5637), [2](https://bbs.robomaster.com/article/3694), [3](https://bbs.robomaster.com/article/1095), [4](https://bbs.robomaster.com/article/1755)</sub>

**How do we avoid broken cutters and flying plates on a CNC router?**  
Check the plate thickness and the final depth in the toolpath before you start. In one accident the thickness was entered wrong, so the tool made an extra pass after cutting through; the loose plate flew off and the cutter broke. Keep a trained person at the machine. Resurface or replace a pitted backing board, because the pits affect later jobs. <sub>tested; 2017 to 2019 · threads [1](https://bbs.robomaster.com/article/3072), [2](https://bbs.robomaster.com/article/5637)</sub>

**We must drill or cut on an assembled robot. How do we protect the electronics?**  
Take the part off if you can; otherwise cover wiring and boards first. Metal chips and carbon fiber dust conduct electricity, and one user reports that drilling debris burned out a board. Afterwards blow the chips off, use a small soft brush, then wipe with alcohol. Before power-up, check that no cable was knocked loose or damaged. <sub>2018 · threads [1](https://bbs.robomaster.com/article/4396), [2](https://bbs.robomaster.com/article/4094)</sub>

**How do we drill accurate, centered holes in aluminum or carbon fiber tube?**  
Use a 3D-printed drill guide that clamps on the tube; one reply suggests a bushing in the guide hole. A team that builds frames from 15 x 15 mm aluminum tube works three to four times faster this way. For carbon fiber tube, use a guide sleeve that fits the tube, or have the supplier drill it. In aluminum extrusion, drill a little, lift the bit and repeat. <sub>2018 to 2021 · threads [1](https://bbs.robomaster.com/article/4795), [2](https://bbs.robomaster.com/article/7796), [3](https://bbs.robomaster.com/article/8447)</sub>

**How can we make M3508 couplings cheaply without a proper CNC mill?**  
Cut the profile on a plate engraver with a single-flute tungsten carbide cutter. Without coolant, spray water about every 10 minutes. For side holes, hold the part in a 3D-printed jig on a lathe or drill press, then tap. Put a locating plate in the jig, since heat can melt the print and shift the part. Or order 6061 parts and drill and tap only the side holes yourself. <sub>2025 · thread [1](https://bbs.robomaster.com/article/377257)</sub>

## 3D printing

**Holes in our FDM prints come out too small for shafts. How do we fix this?**  
Set Horizontal Expansion in Cura (a hidden setting) to about -0.1 mm, then adjust for your printer. The separate hole compensation setting works only on closed holes. Or enlarge holes in the model by about 0.3 mm. To calibrate, keep -0.1 and print a 50 x 50 mm block with a 20 x 20 mm hole: if inner and outer sizes are both too large, lower steps-per-mm; if both are too small, raise it. <sub>2020 · thread [1](https://bbs.robomaster.com/article/7087)</sub>

**Printed parts near hot components soften and deform. What should we use?**  
Replace PLA with ABS, PC or PETG. One user reports that an ABS part stayed rigid on a printer bed at 100 C. Do not print barrels: PLA and ABS are imprecise, rough and weak and deform with heat, so use metal. When you buy a printer, check that it prints ABS or similar material well; good PLA prints prove little. <sub>2017 to 2019 · threads [1](https://bbs.robomaster.com/article/6376), [2](https://bbs.robomaster.com/article/5166), [3](https://bbs.robomaster.com/article/3619)</sub>

**Threads in printed parts do not hold. How do we bolt into them?**  
Model a hexagonal pocket the size of the nut at each bolt position, press the nut in and glue it. The bolt then threads into metal and nothing sticks out to hit other parts. To hold a small compression spring, add a boss or ring that the spring end fits over or into. <sub>tested; 2015 to 2024 · threads [1](https://bbs.robomaster.com/article/259), [2](https://bbs.robomaster.com/article/9632)</sub>

**Are printed parts strong enough for a gimbal or for places that projectiles hit?**  
For low loads, yes: teams have used printed gimbal parts. Precision is the weak point, so adapt the design to the printer and plan to sand; resin printing costs more. For exposed parts, print in PC and cover them with sponge or foam. Nobody gave a tested minimum thickness, so shoot at a sample first. <sub>tested; 2015 to 2020 · threads [1](https://bbs.robomaster.com/article/294), [2](https://bbs.robomaster.com/article/259), [3](https://bbs.robomaster.com/article/7054)</sub>

**Cast polyurethane rollers for omni or mecanum wheels stick in the printed mold. What helps?**  
Coat the mold evenly with petroleum jelly and use release spray only in corners it cannot reach. With spray alone, layer lines made parts hard to remove and easy to tear. One team used two-part 60A polyurethane mixed 1.4:1, as its seller stated, and removed bubbles with a centrifuge, then vacuum. Printed TPU 95A was too hard and had low grip. <sub>tested; 2025 · thread [1](https://bbs.robomaster.com/article/1316018)</sub>

## Covers and shells

**Is acrylic strong enough for protective covers?**  
No. Use polycarbonate (PC): it resists impact better, is light and can be bent. One 42 mm shot at point-blank range destroyed 5 mm acrylic, and another team broke 5 mm acrylic with a ramp jump. Mount PC flexibly at the fixing points so that hits do not crack it. If you must keep acrylic, put it where it is rarely hit and add foam. <sub>tested; 2019 to 2020 · threads [1](https://bbs.robomaster.com/article/5669), [2](https://bbs.robomaster.com/article/7054), [3](https://bbs.robomaster.com/article/7441)</sub>

**How do we attach shells so they survive hits but come off fast for repairs?**  
Use hook-and-loop tape. Two users say projectile hits and collisions should not pull it off, and it peels away in a moment. Zip ties also hold well but must be cut every time. <sub>2019 · thread [1](https://bbs.robomaster.com/article/5746)</sub>

**How do we bend and paint polycarbonate covers cleanly?**  
Use 2 mm PC and keep the protective film on as the mask. Laser cut the outline, then cut the pattern at high speed and low power so only the film is cut. Peel the film at the bend lines, heat and bend by hand, with the pattern on the inner face. Then peel and spray one color at a time and let each dry. Paint does not stick well to POM. <sub>tested; 2021 · thread [1](https://bbs.robomaster.com/article/8428)</sub>

## Welding

**Our welder burns holes in aluminum. Which welding method works?**  
Use AC TIG with high-purity argon; the alternating current breaks up the oxide film on aluminum. Equipment set up only for steel is not suitable as it is, and one team suspected that too much current burned the holes. Brazing with a torch and aluminum filler is cheapest and can be reworked, but it is weak. MIG needs a spool gun for steady wire feed. <sub>2017 to 2019 · threads [1](https://bbs.robomaster.com/article/6445), [2](https://bbs.robomaster.com/article/3844)</sub>

**Our welded aluminum frame comes out too far off dimension to fit the robot. How do we prevent it?**  
Fix the whole frame rigidly before any welding. Cut tubes to exact length and angle, clamp each corner with a right-angle fixture, and weld one corner at a time. Bolted connecting plates can also hold the frame, but keep fiberglass plate and other heat-sensitive material away from the weld. <sub>2019 · thread [1](https://bbs.robomaster.com/article/6204)</sub>

## CAD files and ordering

**A shared or official CAD model will not open, loads very slowly or has missing parts. Why?**  
Check the version first: SolidWorks cannot open files from a newer version, so use the one in the readme or later, or a STEP file. When you share an assembly, use File > Pack and Go so the part files are included. Official field STEP files can take 10 minutes to load. If import stops at the empty-template prompt, set default part and assembly templates in the options. <sub>tested; 2015 to 2022 · threads [1](https://bbs.robomaster.com/article/7487), [2](https://bbs.robomaster.com/article/7490), [3](https://bbs.robomaster.com/article/497), [4](https://bbs.robomaster.com/article/9096)</sub>

**Where do we get CAD models of referee modules, DJI motors and standard parts?**  
Forum thread 772526 collects referee system modules, motors, ESCs and battery holders with masses entered; the files need SolidWorks 2024 or 2025. Its referee interference zones are from 2025, so check them against the current build manual. For cylinders, bearings and other standard parts, use the MISUMI library or the part libraries of makers such as SMC and AirTAC. <sub>tested; 2018 to 2025 · threads [1](https://bbs.robomaster.com/article/772526), [2](https://bbs.robomaster.com/article/5076), [3](https://bbs.robomaster.com/article/4819)</sub>

**Where can we get custom parts made, and how do we keep the cost down?**  
Ask your university's engineering training center or an outside factory; many shops refuse single pieces. Use standard parts where you can, fillets only where needed and moderate tolerances. Split a shape that can be neither milled nor turned into simple parts. Write the exact alloy grade, not just "Al". Check the design before you order, because every revision costs money. <sub>2015 to 2019 · threads [1](https://bbs.robomaster.com/article/19), [2](https://bbs.robomaster.com/article/186), [3](https://bbs.robomaster.com/article/188), [4](https://bbs.robomaster.com/article/5279)</sub>

**How do we get a BOM and screw list from an assembly without counting by hand?**  
The tool SCALE (v0.6.9 in 2026) reads parts and quantities from a SolidWorks assembly and exports folders sorted by process, with drawings that mark threads. A user confirmed it with SolidWorks 2025. Check the output, since it is still changing. If you list screws by hand, find the tapped holes first and list each screw by its thread, not the drilled diameter. <sub>tested; 2015 to 2026 · threads [1](https://bbs.robomaster.com/article/2004432), [2](https://bbs.robomaster.com/article/1095)</sub>
