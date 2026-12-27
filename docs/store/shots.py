"""Chrome Web Store pictures: four 1280 x 800 screenshots and two promo tiles.

    python docs/store/shots.py

Serves the repository on localhost, loads docs/store/demo.html (a made-up
local paper) once without the extension and once with it unpacked, and
drives the report picker. The popup is docs/images/popup.png, the README's
picture. Compile the rules first (tools/build_rules.py). Needs Pillow and
Playwright (`pip install playwright pillow`, `playwright install chromium`).
"""
import asyncio, functools, http.server, io, pathlib, tempfile, threading
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "store"
PORT = 8766
URL = f"http://localhost:{PORT}/docs/store/demo.html"
W, H = 1280, 800

# tokens.css, dark theme: --backdrop, --chrome, --line, --text-strong, --text-muted, accent.
BACKDROP, CHROME, LINE = "#0D0E10", "#17181A", "#26282B"
STRONG, MUTED, ACCENT = "#E6E7E9", "#9A9DA2", "#5E9DD1"
CAPTION = 56  # px, the label strip over each half of the first picture


def font(size, weight=700):
    f = ImageFont.truetype(str(ROOT / "fonts" / "Archivo.ttf"), size)
    try:
        f.set_variation_by_axes([weight, 100])
    except Exception:
        pass
    return f


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def png(data):
    return Image.open(io.BytesIO(data)).convert("RGB")


async def shoot():
    """Returns the raw page pictures as PIL images."""
    shots = {}
    async with async_playwright() as p:
        # Without the extension: the half on the left.
        browser = await p.chromium.launch(args=["--hide-scrollbars"])
        pg = await browser.new_page(viewport={"width": W // 2, "height": H - CAPTION})
        await pg.goto(URL, wait_until="networkidle")
        shots["before"] = png(await pg.screenshot())
        await browser.close()

        ctx = await p.chromium.launch_persistent_context(
            tempfile.mkdtemp(), headless=False, channel="chromium",
            viewport={"width": W // 2, "height": H - CAPTION}, color_scheme="dark",
            args=[f"--disable-extensions-except={ROOT}", f"--load-extension={ROOT}",
                  "--headless=new", "--hide-scrollbars"])
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event("serviceworker")
        await ctx.grant_permissions(["clipboard-read", "clipboard-write"])
        pg = await ctx.new_page()
        await pg.wait_for_timeout(1500)  # the worker turns the rulesets on
        await pg.goto(URL, wait_until="networkidle")
        await pg.wait_for_timeout(1500)
        shots["after"] = png(await pg.screenshot())

        await pg.set_viewport_size({"width": W, "height": H})
        await pg.wait_for_timeout(600)
        shots["page"] = png(await pg.screenshot())

        # The picker, as the popup's "Ad got through" starts it.
        await sw.evaluate("""async () => {
            const [tab] = (await chrome.tabs.query({})).filter(t => t.url && t.url.startsWith('http://localhost'));
            const v = chrome.runtime.getManifest().version;
            const header = ['### Ad got through', '', `Bulle Block ${v} on Chrome`,
              'Lists on: EasyList, EasyPrivacy, Nordic filters, Bulle Block fixes, StevenBlack hosts, OISD big, HaGeZi Ultimate, HaGeZi Threat Intelligence, HaGeZi Gambling',
              'Hide ad spaces: on. YouTube video ads: on. Facebook sponsored posts: on. Close ad pop-ups: on.',
              'Blocking on this site: on.', 'Domains with redirects stopped: 0.'].join('\\n');
            await chrome.scripting.executeScript({ target: { tabId: tab.id },
              func: c => { window.__bulleblock_pickContext = c; },
              args: [{ header, issuesUrl: 'https://github.com/Spillebulle/Bulle-Block/issues' }] });
            await chrome.scripting.executeScript({ target: { tabId: tab.id }, files: ['content/picker.js'] });
        }""")
        await pg.wait_for_timeout(400)
        b = await pg.locator(".partner-box").bounding_box()
        x, y = b["x"] + 40, b["y"] + b["height"] - 22  # bare ground, so the whole ad is picked
        for dx in (0, 4):
            await pg.mouse.move(x + dx, y)
            await pg.wait_for_timeout(300)
        shots["pick"] = png(await pg.screenshot())
        # Clicking would open the issue page only from the panel's button.
        await pg.mouse.click(x, y)
        await pg.wait_for_timeout(700)
        shots["report"] = png(await pg.screenshot())
        await ctx.close()
    return shots


def before_after(before, after):
    img = Image.new("RGB", (W, H), BACKDROP)
    d = ImageDraw.Draw(img)
    f = font(22, 650)
    for i, (label, shot) in enumerate((("Without Bulle Block", before), ("With Bulle Block", after))):
        x0 = i * W // 2
        d.rectangle([x0, 0, x0 + W // 2, CAPTION - 1], fill=CHROME)
        d.text((x0 + W // 4, CAPTION // 2), label, font=f, fill=ACCENT if i else MUTED, anchor="mm")
        img.paste(shot, (x0, CAPTION))
    d.line([(0, CAPTION - 1), (W, CAPTION - 1)], fill=LINE)
    d.rectangle([W // 2 - 1, 0, W // 2, H], fill=LINE)
    return img


def with_popup(page):
    """The page with the popup open under the toolbar, as the browser shows it."""
    pop = Image.open(ROOT / "docs" / "images" / "popup.png").convert("RGB")
    pop = pop.resize((pop.width // 2, pop.height // 2), Image.LANCZOS)
    pop = pop.crop((0, 0, pop.width, H - 40))
    img = page.copy()
    x, y = W - pop.width - 16, 8
    shadow = Image.new("L", img.size, 0)
    ImageDraw.Draw(shadow).rounded_rectangle([x, y + 6, x + pop.width, y + pop.height + 6], 10, fill=140)
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    img.paste(Image.new("RGB", img.size, "#000"), (0, 0), shadow)
    mask = Image.new("L", pop.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pop.width - 1, pop.height - 1], 8, fill=255)
    img.paste(pop, (x, y), mask)
    ImageDraw.Draw(img).rounded_rectangle([x - 1, y - 1, x + pop.width, y + pop.height], 8, outline=LINE)
    return img


def tiles():
    """Promo tiles from the README banner: mark over word (small), banner group (marquee)."""
    banner = Image.open(ROOT / "docs" / "images" / "banner.png").convert("RGB")
    ground = banner.getpixel((0, 0))
    ink = Image.eval(banner.convert("L"), lambda v: 255 if abs(v - sum(ground) // 3) > 24 else 0)
    group = banner.crop(ink.getbbox())
    # The mark is the first run of inked columns; the word starts after the gap.
    cols = [any(ink.crop(ink.getbbox()).getpixel((c, r)) for r in range(0, group.height, 2)) for c in range(group.width)]
    end = cols.index(False)
    start = end + cols[end:].index(True)
    mark, word = group.crop((0, 0, end, group.height)), group.crop((start, 0, group.width, group.height))
    mark, word = mark.crop(Image.eval(mark.convert("L"), lambda v: 255 if abs(v - sum(ground) // 3) > 24 else 0).getbbox()), \
                 word.crop(Image.eval(word.convert("L"), lambda v: 255 if abs(v - sum(ground) // 3) > 24 else 0).getbbox())

    small = Image.new("RGB", (440, 280), ground)
    m = mark.resize((96, 96), Image.LANCZOS)
    wd = word.resize((340, round(word.height * 340 / word.width)), Image.LANCZOS)
    top = (280 - (96 + 28 + wd.height)) // 2
    small.paste(m, ((440 - 96) // 2, top))
    small.paste(wd, ((440 - wd.width) // 2, top + 96 + 28))
    small.save(OUT / "promo-small-440x280.png")

    marquee = Image.new("RGB", (1400, 560), ground)
    scale = min(1, 1400 * 0.8 / group.width)
    g = group.resize((round(group.width * scale), round(group.height * scale)), Image.LANCZOS)
    marquee.paste(g, ((1400 - g.width) // 2, (560 - g.height) // 2))
    marquee.save(OUT / "promo-marquee-1400x560.png")


def main():
    srv = serve()
    try:
        s = asyncio.run(shoot())
    finally:
        srv.shutdown()
    before_after(s["before"], s["after"]).save(OUT / "1-before-after.png")
    with_popup(s["page"]).save(OUT / "2-popup.png")
    s["pick"].save(OUT / "3-pick.png")
    s["report"].save(OUT / "4-report.png")
    tiles()


if __name__ == "__main__":
    main()
