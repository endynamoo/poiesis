"""The page is self-contained, semantic, and its local links resolve.

A static site has no compiler to catch a typo in an asset path or a missing alt
attribute, so this suite reads index.html the way a browser would and checks the
things that break quietly in production.
"""
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"

RESOURCE_TAGS = {"img", "script", "source", "link", "video", "audio", "iframe"}
EXTERNAL_OK = {"http", "https", "mailto"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []          # (tag, attrs dict)
        self.ids = set()
        self.anchors = []       # href="#..." targets

    def handle_starttag(self, tag, attrs):
        attr = {k: (v if v is not None else "") for k, v in attrs}
        self.tags.append((tag, attr))
        if "id" in attr:
            self.ids.add(attr["id"])
        if tag == "a" and attr.get("href", "").startswith("#"):
            self.anchors.append(attr["href"][1:])


def parse():
    page = Page()
    page.feed(INDEX.read_text(encoding="utf-8"))
    return page


def resources(page):
    """Every local resource reference, as (tag, attribute, path)."""
    for tag, attr in page.tags:
        for key in ("src", "href"):
            value = attr.get(key, "")
            if not value or value.startswith(("#", "data:", "//")):
                continue
            parsed = urlparse(value)
            if parsed.scheme in EXTERNAL_OK:
                continue
            yield tag, key, parsed.path


class SiteTests(unittest.TestCase):
    def setUp(self):
        self.page = parse()

    def test_document_metadata(self):
        html = [a for t, a in self.page.tags if t == "html"]
        self.assertTrue(html and html[0].get("lang") == "en")
        source = INDEX.read_text(encoding="utf-8")
        self.assertRegex(source, r"<title>\s*\S.*?</title>")
        meta = {(a.get("name") or a.get("property")): a.get("content") for t, a in self.page.tags if t == "meta"}
        for key in ("description", "viewport", "og:title", "og:image", "og:description"):
            self.assertTrue(meta.get(key), "missing meta %s" % key)

    def test_one_h1(self):
        h1s = [t for t, _ in self.page.tags if t == "h1"]
        self.assertEqual(len(h1s), 1, "the page should have exactly one h1")

    def test_every_image_has_an_alt_attribute(self):
        for tag, attr in self.page.tags:
            if tag == "img":
                self.assertIn("alt", attr, "img without alt: %s" % attr.get("src"))

    def test_local_resources_exist(self):
        for tag, key, path in resources(self.page):
            self.assertTrue(
                (ROOT / path).is_file() or (ROOT / path / "index.html").is_file(),
                "%s %s points at missing file %s" % (tag, key, path),
            )

    def test_resources_stay_on_this_origin(self):
        for tag, attr in self.page.tags:
            if tag not in RESOURCE_TAGS:
                continue
            if tag == "link" and attr.get("rel") == "canonical":
                continue  # the page's own address; nothing is loaded from it
            for key in ("src", "href"):
                value = attr.get(key, "")
                if not value:
                    continue
                scheme = urlparse(value).scheme
                self.assertNotIn(
                    scheme, {"http", "https"},
                    "%s loads a third-party resource: %s" % (tag, value),
                )

    def test_anchor_targets_exist(self):
        for target in self.page.anchors:
            self.assertIn(target, self.page.ids, "no element with id %r" % target)

    def test_no_inline_handlers(self):
        for tag, attr in self.page.tags:
            for key in attr:
                self.assertFalse(
                    key.startswith("on"),
                    "inline handler %s on <%s>" % (key, tag),
                )

    def test_stylesheet_and_script_are_local_and_used(self):
        sheet = [a["href"] for t, a in self.page.tags if t == "link" and a.get("rel") == "stylesheet"]
        scripts = [a["src"] for t, a in self.page.tags if t == "script" and a.get("src")]
        self.assertEqual(len(sheet), 1)
        self.assertEqual(len(scripts), 1)
        for value in sheet + scripts:
            path = urlparse(value).path          # ignore a ?v= cache-buster
            self.assertGreater((ROOT / path).stat().st_size, 1000, value)

    def test_reader_audio_matches_the_passage(self):
        """The clip is real speech, and its timings cover the words on the page."""
        audio = ROOT / "assets" / "audio" / "reader.mp3"
        self.assertGreater(audio.stat().st_size, 20000, "reader.mp3 is missing or empty")

        source = INDEX.read_text(encoding="utf-8")
        block = re.search(
            r'id="reader-timings">(.*?)</script>', source, re.S
        )
        self.assertIsNotNone(block, "no reader-timings block")
        timings = json.loads(block.group(1))

        prose = re.search(
            r'<p class="reader__prose" id="prose">(.*?)</p>', source, re.S
        )
        self.assertIsNotNone(prose, "no reader passage")
        spoken = re.sub(r"<[^>]+>", "", prose.group(1)).split()

        self.assertEqual(
            len(timings["words"]), len(spoken),
            "one timing per word of the passage",
        )
        previous = 0.0
        for start, end in timings["words"]:
            self.assertGreaterEqual(start, previous - 0.001)
            self.assertLessEqual(start, end)
            self.assertLessEqual(end, timings["duration"] + 0.05)
            previous = start
        self.assertGreater(timings["duration"], 5)

    def test_the_two_demos_exist_and_are_labelled(self):
        """Both videos ship, and the pre-alpha one says so where it is seen."""
        for name, floor in (("rhapsode-demo.mp4", 1_000_000), ("opsis-demo.mp4", 1_000_000)):
            video = ROOT / "assets" / "video" / name
            self.assertTrue(video.is_file(), "missing %s" % name)
            self.assertGreater(video.stat().st_size, floor, "%s looks truncated" % name)

        source = INDEX.read_text(encoding="utf-8")
        self.assertIn('poster="assets/img/opsis-demo-poster.webp"', source)
        self.assertTrue((ROOT / "assets" / "img" / "opsis-demo-poster.webp").is_file())

        figure = re.search(
            r'<figure class="demo demo--opsis.*?</figure>', source, re.S
        )
        self.assertIsNotNone(figure, "no Opsis footage figure")
        # the clarification has to be visible text, not a title attribute
        self.assertRegex(figure.group(0), r"Alpha footage", "alpha status not stated")
        self.assertRegex(
            figure.group(0), r"<b>Alpha footage\.</b>",
            "alpha status should open the caption, not hide in the slate",
        )

    def test_the_style_grid_is_one_scene_in_several_looks(self):
        """The style demo has to be the same beat rendered again, and it moves."""
        source = INDEX.read_text(encoding="utf-8")
        start = source.index('<figure class="styles')
        end = source.index('<section', start)   # the block ends before the next section
        block = source[start:end]
        self.assertIn("</figure>", block, "style grid never closes")

        looks = re.findall(r'assets/video/style-([a-z-]+)\.mp4', block)
        self.assertGreaterEqual(len(looks), 3, "fewer than three styles shown")
        self.assertEqual(len(looks), len(set(looks)), "a style is listed twice")
        for slug in looks:
            clip = ROOT / "assets" / "video" / ("style-%s.mp4" % slug)
            self.assertTrue(clip.is_file(), "missing clip for %s" % slug)
            self.assertGreater(clip.stat().st_size, 50_000, "%s looks truncated" % slug)
            self.assertTrue(
                (ROOT / "assets" / "img" / ("style-%s.webp" % slug)).is_file(),
                "missing poster for %s" % slug,
            )
        # each tile carries a poster and a label, so it means something before it runs
        self.assertEqual(block.count('poster="assets/img/style-'), len(looks), "a tile has no poster")
        self.assertEqual(block.count("<video"), len(looks), "a style tile is not video")

        # the mechanism, stated where a reader sees it
        for claim in ("one line of text in the project", "only that line differs"):
            self.assertIn(claim, re.sub(r"\s+", " ", block), "the demo does not say how style works")

    def test_the_translation_block_shows_the_rendered_samples(self):
        """The four translations must be the ones the tool wrote, not retyped ones."""
        source = INDEX.read_text(encoding="utf-8")
        start = source.index('<figure class="demo demo--translation')
        end = source.index("</section>", start)
        block = source[start:end]
        data = json.loads((ROOT / "docs" / "translation-demo.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(data["results"]), 3, "fewer than three languages shown")
        for row in data["results"]:
            self.assertIn('lang="%s"' % row["lang"], block, "no %s row" % row["label"])
            self.assertIn(row["text"], block,
                          "%s text on the page is not the text the tool rendered" % row["label"])
        self.assertEqual(block.count("<dd lang="), len(data["results"]),
                         "a row exists on the page that the tool did not render")
        # the claim that makes it local
        self.assertIn("on this machine", block, "the block does not say where it ran")
        # and the take that shows it being read
        clip = ROOT / "assets" / "video" / "translation-demo.mp4"
        self.assertTrue(clip.is_file(), "the translation take is missing")
        self.assertIn("assets/video/translation-demo.mp4", block, "the page does not play it")
        self.assertTrue(
            (ROOT / "assets" / "img" / "translation-demo-poster.webp").is_file(),
            "the take has no poster")


    def test_every_project_links_to_its_public_source(self):
        """All five are public since Opsis' repository opened. A page that says "opens with the
        beta" about an open repository was wrong for weeks, so those words may not come back."""
        source = INDEX.read_text(encoding="utf-8")
        for name in ("rhapsode", "opsis", "tsushimavr", "rubiconvr", "night-editor"):
            self.assertIn(f"github.com/endynamoo/{name}", source, f"{name}: no link to its source")
        for old in ("opens with the beta", "opens with its beta", "follows at beta"):
            self.assertNotIn(old, source)

    def test_the_opsis_section_says_what_is_done_and_what_is_not(self):
        """Opsis is a pre-alpha. The film on the page was made with the scripts it grew out of,
        its own voice has not spoken yet, and the section says both."""
        source = INDEX.read_text(encoding="utf-8")
        start = source.index('<section class="film" id="opsis"')
        block = source[start:source.index("</section>", start)]
        flat = re.sub(r"\s+", " ", block)
        self.assertIn("It was made with the scripts Opsis grew out of", flat)
        self.assertIn("the voice is still to come", flat)
        self.assertIn("Not done yet", flat)
        self.assertRegex(block, r"<dd>Pre&#8209;alpha · v0\.\d\.\d on 2026&#8209;\d\d&#8209;\d\d")
        shots = re.findall(r'data-at="(\d+)">\s*<img src="(assets/img/opsis-shot-\d\d\.webp)" alt="([^"]+)"', block)
        self.assertEqual(len(shots), 4)
        self.assertEqual([int(s[0]) for s in shots], sorted(int(s[0]) for s in shots))
        for _, image, alt in shots:
            self.assertLess((ROOT / image).stat().st_size, 60_000, "a still should stay light")
            self.assertGreater(len(alt), 20, "a picture without words for those who cannot see it")

    def test_no_promise_that_goes_stale_by_itself(self):
        """"In about two weeks" is wrong two weeks later, and nobody notices."""
        text = re.sub(r"<[^>]+>", " ", INDEX.read_text(encoding="utf-8"))
        self.assertNotRegex(text, r"(?i)\bETA\b|coming soon|in (a few|about|~)\s*\d*\s*(days|weeks)|~\s*\d+ weeks")

    def test_the_tsushimavr_section_keeps_its_status_honest(self):
        """The VR mod is a rolling beta, not a finished release, and the page says so.

        It is called Genkō: Fallen Tsushima now, and was TsushimaVR; the repository kept
        the old name. The footage is the mod's own alpha trailer cut, re-encoded small,
        and is labelled as alpha footage; the section must not read as an official
        product. The version and its date travel together, because the version moves and
        a bare number goes stale without saying when.
        """
        clip = ROOT / "assets" / "video" / "tsushimavr-trailer.mp4"
        poster = ROOT / "assets" / "img" / "tsushimavr-trailer-poster.webp"
        self.assertTrue(clip.is_file(), "the TsushimaVR footage is missing")
        self.assertGreater(clip.stat().st_size, 100_000, "tsushimavr-trailer.mp4 looks truncated")
        self.assertLess(clip.stat().st_size, 1_500_000, "a seven-second clip should stay light")
        self.assertTrue(poster.is_file(), "the TsushimaVR footage has no poster")
        for old in ("tsushimavr-demo.mp4", "tsushimavr-demo-poster.webp"):
            self.assertFalse(list(ROOT.glob(f"assets/**/{old}")), f"{old} is stale; remove it")

        source = INDEX.read_text(encoding="utf-8")
        start = source.index('<section class="project project--tsushimavr"')
        end = source.index("</section>", start)
        block = source[start:end]
        self.assertIn('poster="assets/img/tsushimavr-trailer-poster.webp"', block)
        self.assertIn("assets/video/tsushimavr-trailer.mp4", block)
        self.assertIn("github.com/endynamoo/tsushimavr", block, "no link to the source")
        # the name it goes by now, and the one a reader may know it by
        self.assertIn("Genkō: Fallen Tsushima", block, "the section does not use the mod's name")
        self.assertIn("TsushimaVR", block, "the former name is not given")
        # the footage is from the alpha, and its caption opens by saying so
        self.assertRegex(block, r"<b>Alpha footage\.</b>", "the footage's alpha status is not stated")
        # the status is stated in the copy, not only in a pill, and it is the current one
        self.assertIn("rolling beta", block.lower(), "the copy does not say it is a beta")
        self.assertNotIn("rolling alpha", block.lower(), "the old alpha status is back")
        self.assertNotIn("pre&#8209;alpha", block, "the old pre-alpha status is back")
        self.assertRegex(block, r"v\d+\.\d+\.\d+ on 2026&#8209;\d\d&#8209;\d\d",
                         "the version is given without the date it was true on")
        self.assertIn("not a finished release", block)
        self.assertIn("not affiliated", block, "the copy does not disclaim affiliation")
        self.assertIn('href="genko/"', block, "no link to the mod's own page")
        video = re.search(r"<video[^>]*>", block).group(0)
        self.assertNotIn("autoplay", video)
        self.assertNotIn(" loop", video)

    def test_the_rubicon_section_keeps_its_status_honest(self):
        """The Armored Core VI mod is out as an alpha, and no more.

        The version and its date travel together, and the section must not read as a beta,
        a finished game or an official product. It runs offline only, without
        the anti-cheat, and says so in those words. The footage is the mod's own clip
        of the Alpha, re-encoded small, and is labelled as that.
        """
        clip = ROOT / "assets" / "video" / "rubicon-boss.mp4"
        poster = ROOT / "assets" / "img" / "rubicon-boss-poster.webp"
        self.assertTrue(clip.is_file(), "the Rubicon Eyes footage is missing")
        self.assertGreater(clip.stat().st_size, 100_000, "rubicon-boss.mp4 looks truncated")
        self.assertLess(clip.stat().st_size, 2_000_000, "a six-second clip should stay light")
        self.assertTrue(poster.is_file(), "the Rubicon Eyes footage has no poster")
        self.assertLess(poster.stat().st_size, 60_000, "the poster should stay light")

        source = INDEX.read_text(encoding="utf-8")
        start = source.index('<section class="project project--rubicon"')
        end = source.index("</section>", start)
        block = source[start:end]
        self.assertIn('id="rubicon"', block)
        self.assertIn('poster="assets/img/rubicon-boss-poster.webp"', block)
        self.assertIn("assets/video/rubicon-boss.mp4", block)
        self.assertIn("github.com/endynamoo/rubiconvr", block, "no link to the source")
        self.assertIn("Rubicon Eyes", block, "the section does not use the mod's name")
        # the footage's status opens its caption
        self.assertRegex(block, r"<b>Alpha footage\.</b>",
                         "the footage's status is not stated")
        # the status is in the copy, with the version and the date it was true on
        flat = re.sub(r"\s+", " ", block)
        lowered = flat.lower()
        self.assertIn("<dd>alpha ·", lowered, "the copy does not say it is an alpha")
        self.assertNotIn("release candidate", lowered, "the Alpha is out since 2026-12-24")
        self.assertRegex(block, r"v0\.\d\.\d on 2026&#8209;12&#8209;\d\d",
                         "the version is given without the date it was true on")
        self.assertIn("expect jank", lowered)
        self.assertNotIn("nothing to download yet", lowered, "it can be downloaded since 2026-12-22")
        self.assertIn('href="armored-core-6-vr/"', block, "no link to the mod's own page")
        self.assertIn("not affiliated with or endorsed by the game's developer or publisher",
                      flat, "the copy does not disclaim affiliation")
        self.assertIn("own copy of the game", flat)
        # offline only, in the mod's own words
        self.assertIn("runs only when the game is started without Easy Anti&#8209;Cheat",
                      flat, "the offline-only rule is not stated")
        self.assertIn("never patches, disables or works around the anti&#8209;cheat", flat)
        self.assertIn("its launcher refuses to start it when the anti&#8209;cheat is running", flat)
        # the hours are the ones in the mod's README, scoped to its Alpha
        self.assertIn("33.8 working hours, up to the Alpha", flat)
        # no status it has not reached
        for claim in ("beta", "finished game", "full release", "official"):
            self.assertNotIn(claim, lowered, "the section claims %r" % claim)
        video = re.search(r"<video[^>]*>", block).group(0)
        self.assertNotIn("autoplay", video)
        self.assertNotIn(" loop", video)
        self.assertIn('preload="none"', video)
        self.assertIn("muted", video)

        # and it is reachable from the header and the hero's contents line
        header = source[source.index('<nav class="nav__links"'):source.index("</nav>")]
        self.assertIn('href="#rubicon"', header)
        contents = source[source.index('<nav class="hero__index"'):]
        contents = contents[:contents.index("</nav>")]
        self.assertEqual(contents.count("<li>"), 5, "the contents line should list five projects")
        entry = contents[contents.index('href="#rubicon"'):]
        entry = entry[:entry.index("</li>")]
        self.assertRegex(entry, r"v0\.\d\.\d&#8209;alpha", "the contents line gives no status")
        self.assertNotIn("beta", entry.lower())

    def test_the_night_editor_section_says_what_its_footage_is(self):
        """The footage is a replay, and one of its videos is unlisted.

        The window and its texts are real; the pointer, the camera and the captions are
        added, and the caption says so. The unlisted video's address must not be on the page.
        """
        clip = ROOT / "assets" / "video" / "night-editor.mp4"
        poster = ROOT / "assets" / "img" / "night-editor-poster.webp"
        self.assertGreater(clip.stat().st_size, 500_000, "night-editor.mp4 looks truncated")
        self.assertLess(clip.stat().st_size, 2_500_000, "a clip of a window should stay light")
        self.assertLess(poster.stat().st_size, 80_000, "the poster should stay light")

        source = INDEX.read_text(encoding="utf-8")
        start = source.index('<section class="project project--night-editor"')
        block = source[start:source.index("</section>", start)]
        flat = re.sub(r"\s+", " ", block)
        self.assertIn("<b>A replay of its first real changes.</b>", flat)
        self.assertIn("The pointer, the camera and the captions are added, the waiting is cut", flat)
        self.assertIn("github.com/endynamoo/night-editor", block, "no link to the source")
        self.assertIn("not made or endorsed by YouTube, Google or Anthropic", flat)
        self.assertRegex(block, r"v0\.\d\.\d on 2026&#8209;12&#8209;24", "a version without its date")
        self.assertNotIn("watch?v=", block, "an address of a video has no business here")
        self.assertNotIn("@", re.sub(r"@\w+\.\w+", "", block), "a placeholder was left in")
        video = re.search(r"<video[^>]*>", block).group(0)
        self.assertNotIn("autoplay", video)
        self.assertIn('preload="none"', video)

        header = source[source.index('<nav class="nav__links"'):source.index("</nav>")]
        self.assertIn('href="#night-editor"', header)

    def test_search_engines_get_a_page_they_can_name(self):
        """A title with the words people look for, a description that is not cut off, and the
        five projects as data, each with a link that is on the page."""
        source = INDEX.read_text(encoding="utf-8")
        title = re.search(r"<title>(.*?)</title>", source).group(1)
        self.assertLessEqual(len(title), 60)
        for word in ("endynamoo", "AI tools", "VR mods"):
            self.assertIn(word, title)
        said = re.search(r'<meta name="description" content="([^"]*)"', source).group(1)
        self.assertLessEqual(len(said), 165, "a search engine cuts this off")
        self.assertIn('<link rel="canonical" href="https://endynamoo.github.io/poiesis/">', source)
        data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', source, re.S).group(1))
        projects = next(x for x in data["@graph"] if x["@type"] == "ItemList")["itemListElement"]
        self.assertEqual(len(projects), 5)
        for entry in projects:
            place = entry["item"]["url"].removeprefix("https://endynamoo.github.io/poiesis/")
            if place.startswith("#"):
                self.assertIn(f'id="{place[1:]}"', source)
            else:
                self.assertTrue((ROOT / place / "index.html").is_file(), place)

    def test_html_is_utf8_and_not_double_encoded(self):
        """A PowerShell read/write cycle double-encodes every em dash in this file."""
        text = INDEX.read_bytes().decode("utf-8")  # raises on invalid bytes
        self.assertTrue(text.startswith("<!doctype html>"), "no BOM, no leading blank line")
        for marker in ("\u00c3", "\u00c2", "\u00e2\u0080"):
            self.assertNotIn(marker, text, "mojibake: %r" % marker)
        self.assertIn("\u2014", text, "the page should still have an em dash")


if __name__ == "__main__":
    unittest.main()
