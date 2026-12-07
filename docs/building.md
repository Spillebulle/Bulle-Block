# Building from source

The block lists are compiled, not committed, so build them once first (Python 3, no packages needed):

```sh
python tools/build_rules.py
```

Then load the repository folder unpacked in Vivaldi, Chrome, Edge or Brave (`chrome://extensions`, **Developer mode**,
**Load unpacked**).

For Firefox 140 or later, run `python tools/package.py --no-zip`, open `about:debugging`, choose **This Firefox**,
then **Load Temporary Add-on** and pick `dist/firefox/manifest.json`. Firefox removes it when it restarts.

`python tools/package.py` without `--no-zip` also writes the two zips a release ships.

## Your own block lists

Each list in `tools/lists.json` becomes one ruleset that can be switched on and off in the popup. Add an entry with a
`url` (or a `path` to a file in the repository) and a `format`: `hosts` (StevenBlack style), `domains` (adblock syntax
holding only `||domain^` lines, as DNS lists use) or `adblock` (full EasyList syntax). Set `"documents": true` to also
stop visiting the listed sites. Then run `tools/build_rules.py` again.

Manifest V3 lets an extension add only a few thousand rules while it runs, so the lists are compiled into the package:
each release ships that day's lists.
