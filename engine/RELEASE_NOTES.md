# Stremio 0.9.9 for PS3

XMB version 01.03 updates PS3M00001.

* **PS3 memory & playback stability:** Lowered TLSF heap reservation to 72 MB, halved PPU thread stacks (256 KB), capped video ring buffer to 4–8 MB (6 MB default) with 5 s prebuffering, and trimmed BitTorrent / texture stash / file buffer footprints to preserve GameOS memory headroom under HEN.
* **XMB icon fix:** Generated 320x176 RGBA `ICON0.PNG` strictly with `IHDR`, `IDAT`, and `IEND` chunks so VSH never hangs at launch.
* **Turkish UI localization:** Full Turkish interface by default (including navigation sidebar, login QR screen, buffering caption, parental guide, settings, and Turkish subtitles preferred first / English second), switchable back to English in Settings → Interface → Interface language.
* **Intelligent playback UX:** Continue Watching posters launch straight into playback with fallback, movie details offer one-press *Watch (Best Source)* plus manual source list, series details offer smart *Resume / Next Episode* using watched history and remember previous release group/addon affinity while hiding dead 0-seeder torrents and sorting by seeders.
