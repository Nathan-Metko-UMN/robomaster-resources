# Basic Linux Commands Tutorial, Deluxe Edition (Honglian Linux Forum, 2007-2008)

<!-- source: https://bbs.robomaster.com/article/2318 -->
<!-- section: learning/embedded-courses -->
<!-- about: Chinese beginner guide to Linux shell commands and vi from 2007-2008, based on old Red Hat systems; basics still apply, admin steps are outdated. -->

A general beginner's Linux command guide, not RoboMaster-specific, compiled by the Honglian Linux forum in 2007-2008 and shared with a 2016 post. It joins two booklets (31 and 48 pages) based on Red Hat Enterprise Linux 4 and 5, so its system administration parts are outdated for Ubuntu.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201603/14/202615fx0xxx022lhhj2xe.attach/Linux%E5%9F%BA%E7%A1%80%E5%91%BD%E4%BB%A4%E6%95%99%E7%A8%8B%E8%B1%AA%E5%8D%8E%E7%89%88.pdf) · [Forum post](https://bbs.robomaster.com/article/2318) · 79 pages

## Key points

- Low priority for English readers: the content is standard shell basics, with nothing about ROS, cameras, serial ports or robots. Any current English Ubuntu command-line tutorial covers the same ground.
- Booklet 1 teaches by worked terminal sessions: ls, mkdir, rmdir, cd, cp, mv, touch, rm, wildcards, pwd, useradd, passwd, locate, cat, more, less, head and tail. The commands and output are mostly readable without Chinese.
- Still valid beginner traps: cp skips a directory unless you add -r, rmdir only removes empty directories, and rm cannot be undone. It advises daily work under a normal user, because a wrong rm -rf as root can wipe the system.
- locate searches a database, which the guide says refreshes every 7 days, so new files do not show up until you run updatedb. find searches the disk directly but is slow, so the guide suggests trying other commands first.
- The vi section is the most reusable part: three modes (command, insert, last-line), cursor movement, delete, copy, undo, search and replace, and recovering unsaved work from a .swp file with vi -r.
- USB drive steps: run fdisk to find the device name, since it changes with the number of attached disks, then mount the partition (for example /dev/sdb1) on /mnt with type vfat for FAT16 or FAT32.
- Do not copy the network and service steps onto a modern Ubuntu machine. They rely on old Red Hat tools: netconfig, service network restart, chkconfig, xinetd, kudzu and files under /etc/sysconfig.
- Errors in booklet 2: many option dashes appear as a capital C on a new line, so 'ls' then 'Cl' means ls -l, and 'metmask' means netmask. The vi half-page keys on page 63 are swapped: Ctrl+D moves down, Ctrl+U moves up. The upward search example on page 65 shows / but needs ?.

## Where to look

| Pages | Topic |
|---|---|
| 3-6 | What a shell is, login, logout, shutdown and reboot |
| 7-13 | Listing, creating, removing and changing directories |
| 14-21 | Copying, moving, creating and deleting files; wildcards |
| 22-24 | pwd, adding users and passwords, locate |
| 25-28 | Viewing files: cat, more, less, head, tail |
| 34-37 | Booklet 2: root directory layout, disk usage with df and du |
| 38-43 | Network setup on old Red Hat systems |
| 44-51 | Language settings, hardware detection, startup services |
| 52-61 | Command format and basic file commands again |
| 62-65 | vi editor: modes, movement, editing, search and replace, recovery |
| 66-70 | File viewing commands in more detail |
| 71-72 | find options, which, whereis |
| 72-76 | Mounting and unmounting CDs and USB drives |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
