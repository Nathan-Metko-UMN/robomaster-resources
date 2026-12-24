# RMLiveCache: router cache for the official RoboMaster live stream, 2026 season

<!-- source: https://github.com/ZhichuCen/RMLiveCache -->
<!-- section: tools/other -->
<!-- about: OpenWrt router cache that shares one copy of the official 720p RoboMaster match stream across a venue LAN, with a plain player and a Chrome/Edge extension. -->

Runs on a GL.iNet Slate 7 (OpenWrt) router and shares one cached copy of the official 720p main-view match stream with all devices on the venue LAN, to cut internet use. Includes a plain web player and a Chrome/Edge extension. It is not robot code. Published by GitHub user ZhichuCen; no team is named.

[Repository](https://github.com/ZhichuCen/RMLiveCache) · Python · 2026 · license: not stated · last change 2026-08-09

## What you need

- GL.iNet Slate 7, or a device with the same OpenWrt component layout
- Root SSH access to the router
- LAN bridge named `br-lan`, router at `192.168.8.1/24`
- `192.168.8.2` unused on the LAN
- On the router: `python3`, `nginx`, `nft`, `dnsmasq`, `curl`
- Chrome or Edge for the optional Manifest V3 extension
- Optional: OpenClash with its transparent TCP port on `7892`, only for official sites or CDN hosts that are hard to reach directly

## Build and run

1. Clone it: `git clone https://github.com/ZhichuCen/RMLiveCache.git`, then `cd RMLiveCache`.
2. Create the upload folder: `ssh root@ROUTER_IP 'mkdir -p /tmp/rm-live-cache-install'`.
3. Upload: `scp -r router packaging extension rm-live-cache-extension.zip root@ROUTER_IP:/tmp/rm-live-cache-install/`.
4. On the router, as root, run `sh /tmp/rm-live-cache-install/packaging/install.sh /tmp/rm-live-cache-install`. The upload folder can be deleted afterwards.
5. Check health with `curl -fsS http://rm.lan/health`. See source, cache hits and internet savings with `curl -fsS http://rm.lan/api/status`. Logs: `logread -e rm-live-cache`.
6. Watch the plain player at `http://rm.lan/`, or open `http://rm.lan/live.m3u8` as the HLS source.
7. Optional extension: download the ZIP from `http://rm.lan/extension/`, unzip it, turn on developer mode in `chrome://extensions/` or `edge://extensions/`, and load the unpacked folder.
8. For the extension, allow insecure content for the official RoboMaster live site in the browser's site permissions, then refresh the page.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZhichuCen/RMLiveCache/blob/main/README.md) | Chinese guide: setup, addresses, settings, removal |
| [`packaging/`](https://github.com/ZhichuCen/RMLiveCache/tree/main/packaging) | Install and uninstall scripts; review before running as root |
| `router/etc/rm-live-cache/config.json` | Stream choice, cache size and timing settings |
| `router/etc/` | NGINX, nftables, init and configuration files |
| `router/usr/lib/rm-live-cache/` | Python cache coordination service and firewall script |
| `router/www/rm-live-cache/` | Plain player and local extension download page |
| [`extension/`](https://github.com/ZhichuCen/RMLiveCache/tree/main/extension) | Chrome/Edge extension source |
| [`rm-live-cache-extension.zip`](https://github.com/ZhichuCen/RMLiveCache/blob/main/rm-live-cache-extension.zip) | Packaged extension, ready to share |
| [`tests/`](https://github.com/ZhichuCen/RMLiveCache/tree/main/tests) | Tests for live source selection |

## Good to know

- A Python service finds the stream, rewrites the HLS playlist and merges simultaneous requests for the same segment into one download. NGINX serves the segments from `/tmp`.
- Default limits: 32 MiB of cache, 300 s segment retention, 0.8 s playlist refresh, 10 s source refresh, 12 s upstream timeout. The cache is cleared on reboot or service stop.
- It accepts only the main view marked `middle` and `720p`, and never falls back to 1080p. These labels are set by `source_resolution` and `source_label`; after editing, upload the file again and restart the service.
- Built around one specific router and the `192.168.8.0/24` network. The README gives no steps for adapting it to another subnet or router model.
- Firewall rules block LAN clients from reaching `rtmp.djicdn.com` directly on TCP/UDP 443, so viewers cannot bypass the cache. The router itself can still fetch from it.
- The extension keeps login, watch-time rewards, on-screen comments and chat on the official page; that traffic goes straight to the official service, not through the cache.
- The local site is plain HTTP and meant only for a trusted venue LAN. `rm.local` also works but may conflict with mDNS, so `rm.lan` is preferred.
- The installer backs up related configuration first. `/usr/sbin/rm-live-cache-uninstall` removes the service, rules and pages and restores that configuration.
- No license is stated. The README text gives no measured bandwidth savings or client counts, and its screenshots show an earlier 1080p setup. The repository was created and last changed on 2026-08-09.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
