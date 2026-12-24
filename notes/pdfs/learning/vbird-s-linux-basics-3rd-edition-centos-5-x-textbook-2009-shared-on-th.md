# Vbird's Linux Basics, 3rd edition (CentOS 5.x textbook, 2009), shared on the RoboMaster forum

<!-- source: https://bbs.robomaster.com/article/2318 -->
<!-- section: learning/books -->
<!-- about: General Chinese Linux textbook from 2009 based on CentOS 5.x; good on commands and permissions, dated on installation and services, with no robot content. -->

A 940-page general Linux textbook by the Taiwanese author known as Vbird, posted to the RoboMaster forum in 2016. It has no robot content. Chapters are dated August 2009 and use CentOS 5.x, so install, service and boot steps are outdated. This note is based on the first 260 pages and the command index.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201603/14/202613gf8itzkpr1dapd8p.attach/%5B%E9%B8%9F%E5%93%A5%E7%9A%84Linux%E7%A7%81%E6%88%BF%E8%8F%9C%5D%E5%9F%BA%E7%A1%80%E5%AD%A6%E4%B9%A0%E7%AF%87%28%E7%AC%AC%E4%B8%89%E7%89%88%29.pdf) · [Forum post](https://bbs.robomaster.com/article/2318) · 940 pages

## Key points

- Worth opening mainly if a teammate reads Chinese and wants a slow, beginner-level Linux course. English readers lose little by using a current English Linux guide, since nothing here is specific to RoboMaster.
- Still valid: file permissions, paths, find, links, shell use and the inode/block idea. Dated: the CentOS 5.3 installer, runlevels in /etc/inittab, ext2/ext3 as the main file systems, and 2009 PC hardware advice.
- Pages 1-10 are an A-Z command index that points to chapter and section, not page number. The command names are in English, so it is usable without Chinese.
- Permissions add up as r=4, w=2, x=1 for owner, group and others. On a directory, x is what lets a user enter it; r alone only lists names. The advice is to be careful about granting w on directories.
- Copying a file as root into another user's home can leave that user unable to edit it, because root still owns the copy. Check ownership afterwards and fix it with chown; cp -a keeps the original attributes.
- umask lists the permissions to remove from new files and directories. With umask 003, a new file gets rw-rw-r-- and a new directory gets rwxrwxr--.
- locate searches a database that CentOS 5.x refreshes once a day, so it misses new files until updatedb is run. find searches the disk itself and can run a command on each match with -exec.
- Do not just cut the power on a Linux machine: data may still be in memory and the disk can be corrupted. Run sync, then shutdown. This habit also applies to a robot's onboard computer.
- Learning advice from the author: start on the command line rather than the desktop, read error messages before asking for help, and use a normal account instead of root for daily work.
- The practice install uses four partitions: /, /boot, /home and swap, with 10 GB for / and 1 GB of swap. The book repeats the old rule of swap at 1.5 to 2 times RAM, but says it can be skipped with 4 GB or more.

## Where to look

| Pages | Topic |
|---|---|
| 1-10 | A-Z command index by chapter and section |
| 12-37 | Chapter 0: computer hardware basics |
| 38-61 | Chapter 1: what Linux is, history and licenses |
| 62-75 | Chapter 2: how to learn Linux |
| 76-98 | Chapter 3: host planning, disk partitions, boot record |
| 99-136 | Chapter 4: installing CentOS 5.x and multi-boot |
| 137-174 | Chapter 5: first login, basic commands, man and info, nano, shutdown |
| 175-199 | Chapter 6: file permissions and directory layout |
| 200-241 | Chapter 7: file and directory commands, umask, SUID/SGID, find |
| 242-260 | Chapter 8 (start): ext2/ext3 file systems, df, du, links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
