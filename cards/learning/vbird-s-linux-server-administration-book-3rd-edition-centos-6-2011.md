# VBird's Linux Server Administration Book, 3rd Edition (CentOS 6, 2011)

<!-- source: https://bbs.robomaster.com/article/2318 -->
<!-- section: learning/books -->
<!-- about: A 945-page Chinese Linux networking and server textbook from 2011, based on CentOS 6; the network basics and fault-finding chapters are still useful. -->

A 945-page general Linux server textbook by VBird (Taiwan, 2011), shared on a RoboMaster forum in 2016. It is not about robots. It uses CentOS 6, so many commands and paths differ on current Ubuntu. This note covers about the first 264 pages; later chapters cover firewalls, DNS, web, FTP and mail servers.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201603/14/202643ucvz08eitjiplpo4.attach/%E9%B8%9F%E5%93%A5%E7%9A%84Linux%E7%A7%81%E6%88%BF%E8%8F%9C%E6%9C%8D%E5%8A%A1%E5%99%A8%E6%9E%B6%E8%AE%BE%E7%AF%87%28%E7%AC%AC%E4%B8%89%E7%89%88%29.pdf) · [Forum post](https://bbs.robomaster.com/article/2318) · 945 pages

## Key points

- Most useful to a robot team for its networking half: IP addressing, routing, packet capture and step-by-step fault finding. These ideas still apply to an onboard computer, a LiDAR on Ethernet or a pit network.
- It assumes you already know basic Linux: file permissions, processes, the bash shell and vim. The author tells readers who cannot do the chapter 1 exercises to go back to his separate basics book first.
- Subnets are explained with worked examples. A /24 network has netmask 255.255.255.0; a /28 has netmask 255.255.255.240 and 14 usable addresses. Two devices in different subnets need a router to talk.
- TCP confirms delivery with a three-way handshake but is slower. UDP skips confirmation and has a smaller header, so the book recommends it for real-time streams such as live video.
- Static IP setup comes with five checks, including the interface address, the routing table, DNS lookup and whether the hostname resolves. A hostname with no matching IP can make startup very slow.
- Set only one default gateway. Giving a gateway to two network interfaces is a common mistake that breaks outside access, which matters for a computer with both a sensor port and an internet port.
- Fault finding goes from near to far: network card, local cables and switch, IP settings, routing, DNS, then firewall or remote server. A flow chart sums it up. A lit switch lamp does not prove that the cable is good.
- The command chapter covers ifconfig, route, ip, ping, traceroute, netstat, host, nslookup, tcpdump, Wireshark and nc. The ip command and the capture tools are the parts that have aged best.
- Security advice: run few network services, keep software updated, use strong passwords and block root login over SSH. The book says a firewall alone cannot protect a service you have opened to the network.
- Dated parts: ifcfg files, chkconfig, /etc/init.d scripts, yum on CentOS 6, ADSL dial-up and MSN chat. On Ubuntu, use netplan or NetworkManager, systemctl and apt instead.

## Where to look

| Pages | Topic |
|---|---|
| 6-36 | Skills needed to run a server, with disk, account and quota exercises |
| 37-93 | Network basics: Ethernet, IP, subnets, routing, TCP and UDP |
| 94-109 | Small local network layouts and Windows client setup |
| 110-144 | Linux network setup: static IP, DHCP, ADSL, wireless |
| 145-181 | Network commands: ifconfig, ip, ping, netstat, links, wget |
| 182-193 | Packet capture with tcpdump and Wireshark, plus nc |
| 194-205 | Network fault finding step by step, with flow chart |
| 206-217 | How packets enter a host, common attacks and defenses |
| 218-232 | Software updates with yum |
| 232-242 | Finding and closing open ports and services |
| 243-260 | SELinux modes, rules and error logs |
| 261-264 | Host protection and recovery after a break-in |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
