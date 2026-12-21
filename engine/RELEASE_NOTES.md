# Stremio 0.9.8 for PS3

XMB version 01.02 updates PS3M00001. This community build uses a smaller XMB icon and cyan controller focus.

* Stream lists require explicit 1080p and H.264, x264 or AVC labels. The player checks the actual video before starting and declines incompatible profiles, interlaced sources and frame rates over 30 fps. HEVC is disabled.
* The player uses a smaller buffer and attempts to exit to the XMB on a Cell decoder timeout. These changes need testing on hardware.
* Turkish movie and series metadata comes from the public TMDB addon at ElfHosted. Change Settings → Interface → Movie and series metadata to use your own addons. Roboto Condensed covers Turkish subtitles.
* The optional local guide uses a 2023 snapshot. S marks Moderate or Severe Sex & Nudity. An absent badge can mean missing data. Certificates show their country of origin.
