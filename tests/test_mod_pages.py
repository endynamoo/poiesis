"""Each VR mod has a page of its own, and it is as self-contained as the home page.

The pages are static files like index.html: these tests check the paths, the text for
search engines, and the claims that must stay true.
"""
import json
import re
import unittest
from pathlib import Path
from urllib.parse import urlparse

from test_site import Page, RESOURCE_TAGS, resources

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://endynamoo.github.io/poiesis/"
PAGES = ("armored-core-6-vr", "genko")


def load(name):
    source = (ROOT / name / "index.html").read_text(encoding="utf-8")
    page = Page()
    page.feed(source)
    return source, page


class ModPageTests(unittest.TestCase):
    def each(self):
        for name in PAGES:
            with self.subTest(page=name):
                yield (name, *load(name))

    def test_metadata_for_search(self):
        for name, source, page in self.each():
            meta = {(a.get("name") or a.get("property")): a.get("content") for t, a in page.tags if t == "meta"}
            for key in ("description", "viewport", "og:title", "og:image", "og:url"):
                self.assertTrue(meta.get(key), "missing meta %s" % key)
            self.assertLessEqual(len(meta["description"]), 230)
            self.assertEqual(meta["og:url"], f"{BASE}{name}/")
            self.assertIn(f'<link rel="canonical" href="{BASE}{name}/">', source)
            image = meta["og:image"]
            self.assertTrue(image.startswith(BASE))
            self.assertTrue((ROOT / image[len(BASE):]).is_file(), image)
            self.assertIn(f"<loc>{BASE}{name}/</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))

    def test_structure(self):
        for _, source, page in self.each():
            self.assertEqual(sum(t == "h1" for t, _ in page.tags), 1)
            for tag, attr in page.tags:
                if tag == "img":
                    self.assertTrue(attr.get("alt"), "img without alt: %s" % attr.get("src"))
                for key in attr:
                    self.assertFalse(key.startswith("on"), "inline handler %s on <%s>" % (key, tag))
            for target in page.anchors:
                self.assertIn(target, page.ids)
            for marker in ("\u00c3", "\u00c2", "\u00e2\u0080"):
                self.assertNotIn(marker, source, "mojibake: %r" % marker)

    def test_everything_is_local_and_exists(self):
        for name, _, page in self.each():
            for tag, _, path in resources(page):
                target = (ROOT / name / path).resolve()
                self.assertTrue(target.is_file() or (target / "index.html").is_file(), f"{tag}: {path}")
            for tag, attr in page.tags:
                if tag == "link" and attr.get("rel") == "canonical":
                    continue
                for key in ("src", "href", "poster"):
                    if tag in RESOURCE_TAGS and attr.get(key):
                        self.assertNotIn(urlparse(attr[key]).scheme, {"http", "https"}, f"{tag} loads {attr[key]}")
                if tag == "video":
                    self.assertTrue((ROOT / name / attr["poster"]).resolve().is_file(), attr["poster"])
                    self.assertIn("controls", attr)
                    self.assertIn("muted", attr)
                    self.assertNotIn("autoplay", attr)
                    self.assertEqual(attr.get("preload"), "none")

    def test_clips_stay_light(self):
        for name, _, page in self.each():
            for tag, attr in page.tags:
                if tag == "source":
                    size = (ROOT / name / attr["src"]).resolve().stat().st_size
                    self.assertTrue(100_000 < size < 2_000_000, f"{attr['src']}: {size}")

    def test_the_answers_for_search_are_the_ones_on_the_page(self):
        for _, source, _ in self.each():
            text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", source.split("<main", 1)[1]))
            text = text.replace("&nbsp;", " ").replace("&#8209;", "-")
            blocks = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', source, re.S)]
            faq = next(b for b in blocks if b["@type"] == "FAQPage")
            self.assertGreaterEqual(len(faq["mainEntity"]), 5)
            for item in faq["mainEntity"]:
                self.assertIn(item["name"], text)
                self.assertIn(item["acceptedAnswer"]["text"], text)

    def test_the_claims_stay_honest(self):
        for name, source, _ in self.each():
            self.assertIn("not affiliated with or endorsed by the makers of", source)
            self.assertIn("your own copy", source)
            self.assertNotRegex(source.lower(), r"officially licensed|official mod")
        rubicon, _ = load("armored-core-6-vr")
        self.assertIn("Armored Core 6 in VR", rubicon)
        self.assertIn("early test version", rubicon)
        self.assertIn("offline play only", rubicon)
        self.assertNotIn("room scale", rubicon.lower(), "off as shipped, and not tried yet")
        genko, _ = load("genko")
        self.assertIn("total conversion", genko)
        self.assertIn("rolling beta", genko)
        self.assertIn("TsushimaVR", genko, "the former name is not given")
        self.assertIn("fresh save slot", genko)


if __name__ == "__main__":
    unittest.main()
