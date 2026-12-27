# Chrome Web Store listing

Everything the Developer Dashboard asks for that the API cannot set. Paste
field by field. The pictures in this folder are made by `shots.py` (compile
the rules first); `demo.html` is the made-up page they show.

## Store listing tab

**Description**

```
Bulle Block blocks ads, trackers and malware on every site, and closes up the empty spaces ads leave behind.

It is built from the lists people already trust:
• EasyList and EasyPrivacy, for ads and trackers
• Dandelion Sprout's Nordic filters, on Norwegian and Danish sites
• StevenBlack hosts, OISD big and HaGeZi Ultimate, the domain lists a Pi-hole uses
• HaGeZi Threat Intelligence and Gambling, which also stop you visiting dangerous and gambling sites

Every list can be switched off in the popup. Each release ships that day's lists.

What else it does:
• Hides empty boxes, banners and placeholders at a priority pages cannot override, so the gap an ad held closes up
• Removes the ads before and during YouTube videos
• Removes Facebook's sponsored posts from the feed and the right column. Suggested posts and Reels are left alone
• Closes new tabs that ads open
• Stops a page sending you to a site you have listed, or to any site the block lists block. Links you click still work
• Pause it on any site that breaks with one switch

If an ad gets through, choose "Ad got through" in the popup and click it. Bulle Block copies a report, without query strings, to paste into a GitHub issue, and the fix reaches every site built the same way.

No account, no analytics, no server. The lists are inside the extension, and it never sends anything anywhere.

Open source under GPL-3.0: https://github.com/Spillebulle/Bulle-Block
```

**Category**: Privacy & Security (Tools if the dashboard does not offer it).

**Language**: English (United Kingdom).

**Store icon** (128 × 128): `icons/icon128.png`.

**Screenshots** (1280 × 800, in this order):

1. `1-before-after.png`: the same page without and with Bulle Block.
2. `2-popup.png`: the popup open over a clean page.
3. `3-pick.png`: picking an ad that got through.
4. `4-report.png`: the report, ready to paste into an issue.

**Small promo tile** (440 × 280): `promo-small-440x280.png`.

**Marquee promo tile** (1400 × 560): `promo-marquee-1400x560.png`.

**Official URL**: none (it needs a verified domain). **Homepage URL**:
`https://github.com/Spillebulle/Bulle-Block`. **Support URL**:
`https://github.com/Spillebulle/Bulle-Block/issues`.

**Mature content**: no.

## Privacy tab

**Single purpose**

```
Blocks ads, trackers and malware on web pages, and hides the spaces ads leave behind.
```

**Permission justifications**

| Permission | Justification |
| :--- | :--- |
| `declarativeNetRequest` | Blocks requests to ad, tracker and malware addresses with the rule lists built into the extension, and lets the user pause blocking on a site. |
| `activeTab` | The popup shows the current site's name and how many requests were blocked on it, and starts the "Ad got through" picker on that tab when the user asks. |
| `storage` | Saves the user's settings (which lists are on, paused sites, domains whose redirects are stopped) and syncs them between their browsers. |
| `scripting` | Inserts the element-hiding style sheet into each page so empty ad spaces are hidden, runs the extension's own content script in tabs already open when it is installed, registers its YouTube script only while that switch is on, and injects the report picker when the user chooses "Ad got through". |
| `webNavigation` | Notices a new tab that a page opened and where it lands, so an ad pop-up can be closed. |
| Host permission `<all_urls>` | Ads appear on every site, so ad spaces must be hidden in every page and frame, the ads taken out of YouTube videos, including players embedded in other sites, and Facebook's sponsored posts removed on facebook.com. Nothing about the pages is sent anywhere. |

**Remote code**: No, I am not using remote code. All JavaScript and every
block list is in the package.

**Data usage**: tick nothing; it collects none of the listed kinds of data.
Then tick all three certifications (not sold, not used for unrelated
purposes, not used for creditworthiness).

**Privacy policy URL**:
`https://github.com/Spillebulle/Bulle-Block/blob/main/docs/privacy.md`

## Distribution tab

**Payments**: free. **Visibility**: public. **Regions**: all.
