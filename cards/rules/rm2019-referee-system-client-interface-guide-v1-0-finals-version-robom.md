# RM2019 Referee System Client Interface Guide V1.0 (Finals Version), RoboMaster

<!-- source: https://bbs.robomaster.com/article/5475 -->
<!-- section: rules/referee-system -->
<!-- about: Official guide to the 2019 finals referee client screen: HUD elements, alerts, Tab and P-key panels, custom UI and the drone energy bar. -->

Official 20-page guide to the operator screen of the 2019 referee client, finals version, posted with the 20 August software update. It is old: later seasons changed the client and rules. The PDF's text layer is damaged, so this note covers only what could be decoded.

[Chinese PDF](https://rm-static.djicdn.com/documents/19806/572a35f2d2cb41563960250346761942.pdf) · [Forum post](https://bbs.robomaster.com/article/5475) · 20 pages · 2019

## Key points

- The finals update added a base virtual shield display, remaining projectile counts, drone status for both sides, damage statistics on the Tab panel, and hide and clear functions for the custom UI on the P-key panel.
- Event messages are color coded: red for bad news for your side, green for good news, and yellow for news that favors the opponent. They cover events such as shield removal, penalty cards and power rune activation.
- The chassis display pairs a power readout with an energy buffer bar. Going over the power limit drains the buffer. The bar flashes red when low, and the robot loses HP once it is empty. A successful ramp jump raises the buffer and turns the bar green.
- The ramp jump buff icon follows RFID cards on the highway. Reading the entry cards makes it flash with a countdown. Reading the exit cards in time turns the icon and energy bar green; otherwise the icon disappears.
- Teams can draw a custom UI in a marked screen area: lines, rectangles, circles, ellipses, arcs and ASCII text. The guide points to RoboMaster's referee_serial_port_protocol repository on GitHub for the format.
- The minimap shows only your own side's robots. Your current robot has a green marker and teammates appear in the team color.
- The Tab panel breaks HP loss down by cause, including barrel heat, chassis power, muzzle speed, offline modules, collisions and penalties. It also shows the connection state of referee modules, with red meaning a fault.
- The P-key panel sets mouse sensitivity, headset volume and whether the crosshair and custom data appear. Hero operators can choose which barrel's data is shown. It can also hide or clear custom UI left by the previous user of that client.
- The drone screen has its own energy bar. When it is full, the operator presses H to release the skill and fire. The skill ends when the allowed projectiles or the time run out.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Changes in this version |
| 3-5 | Main screen: top bar, base and robot status |
| 6-7 | Status messages, colors and alerts |
| 8-9 | Barrel heat and HP displays |
| 10 | Chassis power, energy buffer and ramp jump buff icon |
| 11 | Minimap, custom data and custom UI |
| 12 | Warning messages |
| 13-14 | Defeated-robot screens: normal, and penalty with no revival |
| 15 | Results screen |
| 16-17 | Tab panel: HP loss and module status |
| 18 | P-key settings and cautions |
| 19-20 | Drone screen and energy bar |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
