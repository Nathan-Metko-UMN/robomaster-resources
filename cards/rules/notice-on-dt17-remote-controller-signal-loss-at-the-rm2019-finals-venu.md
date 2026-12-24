# Notice on DT17 remote controller signal loss at the RM2019 finals venue

<!-- source: https://bbs.robomaster.com/article/6238 -->
<!-- section: rules/announcements -->
<!-- about: RM2019 event notice listing likely causes of DT17 remote signal loss: unfiltered data, antenna damage or placement, and drone Lightbridge interference. -->

One-page event notice dated 2 July 2019, from the information pack for the RM2019 finals, revival round and international regional. It lists likely causes of DT17 remote dropouts reported by teams. Its check-in steps applied to that event only; the wiring and software advice is general.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201908/09/131115fbth977ha7s8zsnt.attach/%E5%85%B3%E4%BA%8E%20DT17%20%E9%81%A5%E6%8E%A7%E5%99%A8%E5%A4%B1%E6%8E%A7%E7%9A%84%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/article/6238) · 1 page · 2019

## Key points

- Software cause: robot code that does not filter out corrupted (dirty) receiver data can make the robot lose control. Validate remote data before acting on it.
- Receiver antenna placement: keep it away from motor CAN wires and high-current power cables, and do not let large conductive parts cover it.
- A damaged antenna on the remote is another listed cause, so check it when control drops out.
- Strong, high-bandwidth radios on the same band can disturb the DT17. The organizers found that the Lightbridge link on drones tends to make DT17 data less stable.
- Teams using Lightbridge had to register at check-in and have its band changed with equipment there. They were told not to change the "HD" settings in the app, and a Lightbridge band check was being added to check-in.
- The organizers said they had ruled out interfering wireless devices at the venue and had technicians checking daily. The notice gives no frequencies, channel numbers or test data.

## Where to look

| Pages | Topic |
|---|---|
| 1 | All content: possible causes, Lightbridge check-in procedure, receiver antenna placement |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
