# Making high-quality double-sided PCBs at home by toner transfer (shared 2015)

<!-- source: https://bbs.robomaster.com/article/161 -->
<!-- section: electrical/design-skills -->
<!-- about: Step-by-step home method for double-sided PCBs using toner transfer, bag etching, dry-film solder mask and rivet or wire vias. -->

A 23-page photo walkthrough, dated 2015-03-04, of making a near-professional double-sided PCB at home with a laser printer, laminator and ferric chloride. No team or author is stated and it is not RoboMaster-specific. Most suppliers named are American, and the prices are old.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/04/155045yhzh0y0hqy1r0qjf.attach/%E5%9C%A8%E5%AE%B6%E5%88%B6%E4%BD%9C%E9%AB%98%E8%B4%A8%E9%87%8F%E5%8F%8C%E9%9D%A2PCB%E6%9D%BF%E7%9A%84%E5%85%A8%E8%BF%87%E7%A8%8B.pdf) · [Forum post](https://bbs.robomaster.com/article/161) · 23 pages

## Key points

- Why bother: a commercial board took 1 to 4 weeks at the time, while a home board took the author about 4 hours in total. Large, sparse boards also cost a lot commercially because pricing follows area.
- Toner transfer is preferred over UV-exposed photoresist at home, since laser toner is full of pinholes that leak UV. The author reports 5 mil traces with toner transfer.
- The printer matters most. Print a 5 mil line/space test pattern on several printers and check it under a microscope: an expensive office HP did badly, while a print shop's Xerox WorkCentre 5775 did well at 10 cents a page.
- Supplies: release-coated transfer paper at about $1 a sheet and a laminator at about $90, which gives more consistent heat and pressure than a clothes iron.
- Alignment: cut the FR-4 at least half an inch oversize, drill at least 3 tiny holes (#80 bit) along the edges, and pin both prints through them. Laminate both sides together, because paper and board expand differently.
- Run the board through a fully hot laminator (about 15 min warm-up) 8 times: from all 4 edges, then flipped and repeated. Mist with water to release the paper, then rinse for minutes to clear the release agent.
- Laminate a green sealing film over the toner to fill its pores, or the copper gets pitted. Excess sealant can look like shorted traces; pressing on 3M masking tape and peeling it off removes it.
- Etch in a sealed, double-bagged plastic bag with ferric chloride, flipping it every minute and spreading the liquid with a roller. A hair dryer speeds it up. Collect the spent etchant as waste; never pour it down a drain.
- Strip toner by soaking the whole board in acetone for 2 to 3 min and brushing while submerged. Wiping with an acetone cloth smears toner permanently into the board.
- Solder mask is Dynamask 5000 dry film, which the author says is not sold in the US. Laminate once at 93 C, expose 5 min under a 2 mW/cm2 UV lamp and rest 30 min in the dark. Develop about 5 min in cool 1% pure sodium carbonate, then re-expose, laminate hot and bake about 30 min at 100 C.
- Vias are the weak point, as there is no easy home through-hole plating. Soldered wire is the most reliable but leaves bumps that block parts on top.
- Hollow copper rivets (0.6 mm outer, 0.4 mm inner, 25 mil hole, 75 mil pad) sit flatter, but many were open circuit, probably from oxidation. Adding flux and reflowing fixed all of them.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Why make boards at home, toner transfer versus UV, choosing a printer |
| 3-4 | Board preparation, alignment holes, lamination |
| 5-9 | Sealing film and tape cleanup, with microscope comparisons |
| 10 | Repairing breaks and pinholes with a marker |
| 11 | Etching in a sealed bag |
| 12 | Removing toner with acetone |
| 13 | Silkscreen by toner transfer |
| 14-16 | Solder mask: lamination, UV exposure, developing, curing |
| 17-21 | Drilling, wire vias and rivet vias |
| 22 | Edge finishing and total time |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
