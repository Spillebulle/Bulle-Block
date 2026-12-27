<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="docs/images/banner-paper.png">
    <img src="docs/images/banner.png" alt="Bulle Block" width="800">
  </picture>
</p>

<p align="center">A browser extension that <b>blocks ads, trackers and malware</b> on every site, with your own block lists.</p>

<p align="center"><img src="docs/images/popup.png" alt="The Bulle Block popup in the dark theme: the master switch, Block on this site, Hide ad spaces, YouTube video ads, Facebook sponsored posts, Close ad pop-ups, Stop redirects to, Report a problem, and the nine block lists with their rule and domain counts" width="320"></p>

## Download

**Bulle Block 0.1.11** · [All files and checksums](https://github.com/Spillebulle/Bulle-Block/releases/latest)

| Browser | Package |
|---|---|
| Vivaldi, Chrome, Edge, Brave | [`.zip`](https://github.com/Spillebulle/Bulle-Block/releases/download/v0.1.11/bulle-block-0.1.11-chrome.zip) |
| Firefox 140 or later | [`.zip`](https://github.com/Spillebulle/Bulle-Block/releases/download/v0.1.11/bulle-block-0.1.11-firefox.zip) |

## Install

1. Unzip the Chromium `.zip`, then open `chrome://extensions` (or `vivaldi://extensions`).
2. Turn on **Developer mode**.
3. Choose **Load unpacked** and pick the unzipped folder.

In Firefox, open `about:debugging`, choose **This Firefox**, then **Load Temporary Add-on** and pick the Firefox
`.zip`; it stays until Firefox restarts. To build it yourself, see [`docs/building.md`](docs/building.md).

## Ads and trackers

Network rules from EasyList and EasyPrivacy, Dandelion Sprout's Nordic filters on Norwegian and Danish sites, and
Bulle Block's own fixes for ads the lists miss, written from reports.

## The lists a Pi-hole uses

Ad, tracking and malware domains from StevenBlack, OISD big and HaGeZi Ultimate. HaGeZi Threat Intelligence and
Gambling also stop you visiting dangerous and gambling sites, not only loading from them.

## Your own block lists

Every list can be switched off in the popup, and any hosts file, DNS list or EasyList-style list can be added to
`tools/lists.json`; [`docs/building.md`](docs/building.md) says how. Each release ships that day's lists.

## The spaces ads leave behind

Empty boxes, banners and placeholders are hidden at a priority pages cannot override, and the gap an ad held closes up.

## YouTube video ads

The ads before and during videos are taken out, also in players embedded in other sites. YouTube changes often to get
around ad blockers, so expect the odd one through; please report it.

## Facebook sponsored posts

Paid posts are taken out of the feed and the right column. Suggested posts and Reels are left alone.

## Pop-ups and redirects

New tabs opened by ads are closed straight away. A page cannot send you to a site on your **Stop redirects to** list,
or to any site the block lists block; links you click still work.

## Report a problem

Choose **Ad got through** and click the ad, or **Site broken**, in the popup. Bulle Block copies a report, without
query strings, to paste into the [new issue](https://github.com/Spillebulle/Bulle-Block/issues/new) that opens. If a
site breaks, turn off **Block on this site** for it.

## Credits

| What | By | Licence |
|---|---|---|
| [Archivo](https://github.com/Omnibus-Type/Archivo), the typeface | Omnibus-Type | SIL Open Font License 1.1 |
| [Lucide](https://lucide.dev), the icon geometry | Lucide Contributors | ISC |
| [EasyList and EasyPrivacy](https://easylist.to/) | The EasyList authors | [GPL-3.0 or CC BY-SA 3.0](https://easylist.to/pages/licence.html) |
| [Nordic filters](https://github.com/DandelionSprout/adfilt) | Dandelion Sprout | [Dandelicence](https://github.com/DandelionSprout/adfilt/blob/master/LICENSE.md) |
| [StevenBlack hosts](https://github.com/StevenBlack/hosts) | Steven Black | MIT |
| [OISD big](https://oisd.nl) | sjhgvr | [GPL-3.0](https://github.com/sjhgvr/oisd/blob/main/LICENSE) |
| [HaGeZi Ultimate, Threat Intelligence and Gambling](https://github.com/hagezi/dns-blocklists) | HaGeZi | GPL-3.0 |

## Licence

GNU General Public License v3.0. See [LICENSE](LICENSE).
