# Changelog

## 0.1.11

- Blocks the ads before and during YouTube videos, including YouTube players embedded in other sites, and the ads between Shorts.
- When an ad is taken out, YouTube makes the video wait as long as the ad would have. Bulle Block asks for the video again, so it usually starts within a few seconds instead of about twenty.
- If an ad starts anyway, it is skipped.
- A new switch in the popup, YouTube video ads, turns this off. Pausing YouTube does too.
- "Ad got through" reports on YouTube now say what the filter did, without naming the video.

## 0.1.10

- Tabs that were already open when Bulle Block was installed, updated or reloaded now have their ad spaces hidden straight away, without reloading the page.
- The same goes for tabs the browser restores at startup before Bulle Block is ready.

## 0.1.9

- Closes the empty space Google AdSense ads leave once they are hidden, such as a blank cell in a grid of thumbnails.
- The rule follows AdSense's own markup rather than the site, so it works on any site that uses AdSense.
- Sites that refuse to work without their AdSense box are left alone, as the lists already do.

## 0.1.8

- Closes the gap Pornhub's header kept for its "please disable Adblock" notice once the notice itself was hidden.
- Hides the "Join the Pornhub Model Program" button in the profile and side menus.
- The upgrade-button rule from 0.1.7 is narrower: it no longer hides a translator badge on video thumbnails.
- Lists can now restyle an element as well as hide it (uBlock's `:style()` rules), which is what closes spaces a page keeps reserved for an ad. The Nordic filters' rules of this kind now take effect too.

## 0.1.7

- Hides the banner ads Pornhub draws into its own pages: in the video grid, under the header, and beside and under the player.
- The space those ads held closes up, with no empty band left under the player.
- Hides the promotion strip under Pornhub's header, the notice asking you to switch off your ad blocker, the orange upgrade button and the sister-site tabs in the top bar.
- The rule follows the ad network's own label rather than the site, so it covers other sites that use the same network.
- These ads are played from inside the page, so there was no request for the block lists to stop.

## 0.1.6

- Stop redirects to now covers everything the block lists block, about 2.6 million domains, as well as the ones you add yourself.
- A page that tries to send you to an ad, tracker, scam or gambling site keeps you where you are instead.
- New tabs a page opens on those domains are closed too, as with your own list.
- Only lists you have switched on count, and pausing a site still lets everything through. Links you click still work.
- Redirects the website's server makes before a page loads still cannot be stopped.

## 0.1.5

- Stop redirects to now covers new tabs as well. A tab a page opens on a domain from your list is closed straight away.
- Before, the list only stopped the tab you were in from being sent away, so an ad opened in a second tab got through.
- This works even with Close ad pop-ups switched off, since the list is your own. Pausing a site still lets everything through.
- A link to a listed domain that you open in a new tab yourself is closed too. Remove the domain from the list to visit it that way.

## 0.1.4

- New tabs opened by ads are now closed straight away, using about 3,000 pop-up rules from EasyList and the Nordic filters.
- It follows the ad through its redirects, so a pop-up that starts blank or hops between addresses is caught too.
- Pop-ups to sites the threat and gambling lists stop close too, instead of leaving an error tab.
- Only tabs opened by a page are affected. Turn it off with Close ad pop-ups in the popup, or pause the site.

## 0.1.3

- New in the popup: Stop redirects to. Add a domain and pages can no longer send you there, so you stay on the page you were reading.
- Links you click yourself still work, and pausing a site lets its redirects through.
- Redirects made by a site's server cannot be stopped this way, only those made by the page.

## 0.1.2

- The empty boxes left by ads on VG, Stavanger Aftenblad and other Schibsted sites are removed, so the page closes up.
- New list: Nordic filters by Dandelion Sprout, for ads on Norwegian and Danish sites.
- New list: Bulle Block fixes, our own rules for ads the other lists miss, written from your reports.

## 0.1.1

- Facebook: sponsored posts in the feed are hidden where they appear, by their "Open ad link" label. English Facebook only for now.
- Facebook: the Sponsored box in the right column is hidden.
- Facebook: sponsored posts written into the page when it first loads are filtered out too.
- Ad reports from Facebook say what the filter saw, without naming other people's profiles.
- Ad reports no longer list inline images as addresses.

## 0.1.0

- Blocks ads, trackers and malware on every site with EasyList, EasyPrivacy and five DNS block lists, over three million domains in all.
- Hides the empty boxes and banners ads leave behind, at a priority pages cannot override.
- Removes paid sponsored posts from the Facebook feed. Suggestions and Reels stay.
- Turn blocking off for one site from the popup when it breaks, or switch any list off.
- The toolbar icon counts what was blocked on the page.
- Report a problem from the popup: click an ad that got through, or report a broken site, and paste the copied report into a GitHub issue.
