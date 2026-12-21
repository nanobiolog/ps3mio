<a id="readme-top"></a>

<div align="center">
  <b>English</b> &nbsp;|&nbsp; <a href="README.ar.md">العربية</a>
</div>

<!-- PROJECT SHIELDS -->
<div align="center">

<a href="https://github.com/akram-vzx/ps3mio/stargazers"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/stars/akram-vzx/ps3mio?style=for-the-badge&labelColor=0d1117&color=0e75b6"><img alt="Stars" src="https://img.shields.io/github/stars/akram-vzx/ps3mio?style=for-the-badge&labelColor=ffffff&color=0e75b6"></picture></a> <a href="https://github.com/akram-vzx/ps3mio/network/members"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/forks/akram-vzx/ps3mio?style=for-the-badge&labelColor=0d1117&color=6f42c1"><img alt="Forks" src="https://img.shields.io/github/forks/akram-vzx/ps3mio?style=for-the-badge&labelColor=ffffff&color=6f42c1"></picture></a> <a href="https://github.com/akram-vzx/ps3mio/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fakram-vzx%2Fps3mio%2Fmain%2F.github%2Fbadges%2Fdownloads.json&style=for-the-badge&labelColor=0d1117&color=44bb00"><img alt="Downloads" src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fakram-vzx%2Fps3mio%2Fmain%2F.github%2Fbadges%2Fdownloads.json&style=for-the-badge&labelColor=ffffff&color=44bb00"></picture></a> <a href="https://github.com/akram-vzx/ps3mio/blob/main/LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/license/akram-vzx/ps3mio?style=for-the-badge&labelColor=0d1117&color=e8743b"><img alt="License" src="https://img.shields.io/github/license/akram-vzx/ps3mio?style=for-the-badge&labelColor=ffffff&color=e8743b"></picture></a>

</div>

<!-- PROJECT LOGO -->
<br />
<div align="center">
  <a href="https://github.com/akram-vzx/ps3mio">
    <img src="docs/images/logo.png" alt="ps3mio logo" width="200" height="200">
  </a>

  <h3 align="center">Stremio for PS3</h3>

  <p align="center">
    Community fork of <a href="https://github.com/akram-vzx/ps3mio">ps3mio</a> by Akram AHED.
    <br />
    <br />
    <a href="https://github.com/nanobiolog/ps3mio/actions/workflows/engine-ps3.yml">Builds</a>
    &middot;
    <a href="https://github.com/akram-vzx/ps3mio/issues">Report Bug</a>
    &middot;
    <a href="https://github.com/akram-vzx/ps3mio/issues">Request Feature</a>
  </p>
</div>

## PS3 update 0.9.9

The XMB shows **Stremio**. This unofficial update uses the same title ID as ps3mio, `PS3M00001`, and raises the package version to `01.03`. Leave the existing installation in place.

1. Copy `Stremio-0.9.9.pkg` to `/dev_hdd0/packages/`.
2. Open **Game → Package Manager → Install Package Files → PS3 System Storage** and select the package.
3. Open **Stremio** and select **Discover**. Use Left and Right to choose a filter and X to cycle it. Press Down to browse the posters and X to open a title. Press Up from the first row to return to the filters.

Discover and Library use six columns on widescreen displays and four on 4:3 displays. The interface fills the PS3 output. Movies keep their original aspect ratio.

### Playback

Only sources labeled both 1080p and H.264, x264 or AVC are shown. Unlabeled streams are hidden. The PS3 player checks the actual video again before playback and blocks incompatible codecs, profiles, interlaced video and frame rates over 30 fps. Encodes cropped from 1920×1080 for widescreen movies can still play. The default video buffer is 6 MiB (range 4–8 MiB, 5 s pre-buffer) with reduced PS3 TLSF / thread-stack / torrent piece memory footprints to preserve GameOS RAM under HEN. On a Cell video decoder timeout the app attempts to return to XMB. These precautions cannot guarantee recovery from a console lockup.

### Turkish metadata and subtitles

The [TMDB community addon](https://tmdb.elfhosted.com/) supplies Turkish movies and series, with existing addons as fallback. No personal API key is included. Select **Settings → Interface → Movie and series metadata → My addons** to disable this source. The default subtitle font includes Turkish letters. Styled subtitles with their own fonts may look different.

This product uses the TMDB API but is not endorsed or certified by TMDB.

### Optional offline parental guide

The orange **S** badge indicates Moderate or Severe in the IMDb Sex & Nudity category. Missing data also results in no badge. Details show five categories and the country of the certificate where available. This historical snapshot has limited coverage of titles released after 2022.

To build your own local index, download [Barry Haworth’s 2023 dataset](https://www.kaggle.com/datasets/barryhaworth/imdb-parental-guide) and run the converter against the ZIP.

```sh
python3 engine/tools/parent_guide.py /path/to/archive.zip parents-2023.dat
```

Quit Stremio and place `parents-2023.dat` in `/dev_hdd0/game/PS3M00001/USRDIR/settings/plugins/stremio/`. The app creates this folder on first use. The GitHub build contains no guide dataset.

<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li><a href="#about-the-project">About The Project</a>
      <ul><li><a href="#built-with">Built With</a></li></ul>
    </li>
    <li><a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#builds">Builds</a></li>
        <li><a href="#project-layout">Project layout</a></li>
      </ul>
    </li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#support">Support</a></li>
    <li><a href="#star-history">Star History</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

<!-- ABOUT THE PROJECT -->
## About The Project

[![ps3mio screenshot][product-screenshot]](#about-the-project)

ps3mio brings the Stremio experience to the PlayStation 3. The app is built on the
[Movian](https://github.com/andoma/movian) engine, which is light enough for the old PS3 hardware: Movian provides
the video player (with the PS3 hardware decoder), BitTorrent streaming and networking, while everything you see is Stremio:

* A Stremio-style interface: Board, Discover, Library, Search, Addons and Settings
* Log in with your Stremio account (link code or e-mail) and use your own addons
* Continue Watching, seasons and episodes, and a list of streams with seeders and file size
* Subtitles from your addons, including WebVTT
* A loading screen with the title logo that fills in as the stream buffers

The interface, the Stremio logic and the addon support are built into the app. They are developed and built together
as one project.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Built With

* [![Movian][Movian-badge]][Movian-url]
* [![JavaScript][JS-badge]][JS-url]
* [![GitHub Actions][GHA-badge]][GHA-url]

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- GETTING STARTED -->
## Getting Started

### Builds

Open the [PS3 workflow](https://github.com/nanobiolog/ps3mio/actions/workflows/engine-ps3.yml) and download the **Stremio-PS3** artifact from a successful run. It contains the package, `SHA256SUMS`, `ICON0.PNG` and the package metadata in `PARAM.SFO`. After extraction, run `shasum -a 256 -c SHA256SUMS` in that folder on macOS.

The workflow builds a pinned revision of [PS3-Movian-Next](https://github.com/Cruslan/PS3-Movian-Next/tree/8725d885974269808401407debf9a7fff24d77d5). It runs on PS3 source changes and can also be started manually. To test the plugin locally, run the following commands from the repository root.

```sh
node engine/tools/build.js
node engine/test/mock-test.js
```

### Project layout

* `engine/skin/` - the ps3mio interface (navigation bar, Board, Discover, Library, title page, loading screen)
* `engine/plugin/` - the built-in Stremio logic (API, addons, settings)
* `engine/ps3mio_patch.py` - turns a Movian source tree into ps3mio
* `docs/` - architecture notes

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- ROADMAP -->
## Roadmap

- [x] Stremio interface on top of the Movian engine
- [x] Stremio account login and addon sync
- [x] WebVTT subtitles from addons
- [x] Arabic and English text font, with Arabic letter joining and right-to-left order
- [x] 10 second buffer before playback starts and after every stall
- [x] Player layout and icons redesigned to match Stremio
- [x] Subtitle options inside the player: offset, size, white or yellow, outline, shadow
- [x] Enable log switch in Settings
- [x] Preferred subtitle languages (set in the app settings)
- [x] Circular buffering indicator
- [x] Continue Watching with progress bars, watched check on episodes
- [x] Rounded posters and highlights
- [ ] Testing on a real PS3

See the [open issues](https://github.com/akram-vzx/ps3mio/issues) for known problems.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- SUPPORT -->
## Support

If ps3mio is useful to you, you can support its development:

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/Q8K02BPH43)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- STAR HISTORY -->
## Star History

<a href="https://star-history.com/#akram-vzx/ps3mio&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=akram-vzx/ps3mio&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=akram-vzx/ps3mio&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=akram-vzx/ps3mio&type=Date" />
  </picture>
</a>

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- LICENSE -->
## License

Copyright (C) 2026 Akram AHED.

ps3mio is free software, distributed under the GNU General Public License v3.0 (see [LICENSE](LICENSE)). It is built on Movian, which is GPL-3.0 as well.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- ACKNOWLEDGMENTS -->
## Acknowledgments

* [Movian](https://github.com/andoma/movian) by Andreas Öman and contributors
* [Stremio](https://www.stremio.com) - the interface and addon protocol that ps3mio follows
* [Best-README-Template](https://github.com/othneildrew/Best-README-Template)
* [Img Shields](https://shields.io) and [Star History](https://star-history.com)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS & IMAGES -->
[product-screenshot]: docs/images/screenshot.png
[Movian-badge]: https://img.shields.io/badge/Movian-engine-7b5bf5?style=for-the-badge
[Movian-url]: https://github.com/andoma/movian
[JS-badge]: https://img.shields.io/badge/JavaScript-222222?style=for-the-badge&logo=javascript&logoColor=F7DF1E
[JS-url]: https://developer.mozilla.org/docs/Web/JavaScript
[GHA-badge]: https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white
[GHA-url]: https://github.com/features/actions
