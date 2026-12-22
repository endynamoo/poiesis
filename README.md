# Poiesis

Poiesis is the portfolio site for the software I wish existed, built with Claude as the
crew. It is one static page that presents three projects, each with footage of it working:

- **[Rhapsode](https://github.com/endynamoo/rhapsode)**, a reader that speaks books aloud,
  paints them and answers questions about them.
- **Opsis**, a studio that turns a book into a film you can cut. Its repository is private
  until the public beta.
- **[TsushimaVR](https://github.com/endynamoo/tsushimavr)**, a VR conversion of Ghost of
  Tsushima you fight in with your own hands.

Live at **<https://endynamoo.github.io/poiesis/>**.

The name is the Greek word for making, from Aristotle's *Poetics*. Rhapsode is the reciter
and Opsis is the spectacle; Poiesis is the making behind both.

## What is on the page

1. **Hero.** "I build the software I wish existed — with Claude as the crew." A WebGL quasar
   turns over drifting dust behind the headline. Below it: a version tag for each project
   and a link to the work and to how it is built.
2. **Stack strip.** The tools the projects are built with, from Claude Code and Claude Opus
   5.5 to Kokoro-82M, FLUX.2 klein, Wan 2.2, OpenXR and D3D12.
3. **01 Rhapsode.** A reader window drawn in CSS plays a passage from *Meditations* in
   Rhapsode's own Kokoro voice, lighting each word from the real phoneme timings. Three
   unedited takes follow: the app reading, searching and building a chapter film (1:05); a
   Spanish voice reading an English book translated on the device (0:25), with the same
   sentence in four languages; and the Librarian answering on Claude Opus 5.5 with
   citations, approvals and a Reviewer (0:41).
4. **02 Opsis.** Eight real stills from chapter one, dissolved by scroll against a beat
   timeline. Marked unreleased, with the time to its public beta. Then 35 seconds of alpha
   footage cut at the narration's pauses, and "One scene, four looks": one beat rendered in
   four art styles where only the style string changes.
5. **03 TsushimaVR.** What the mod does, its status and date, what you need to play it, and
   the mod's own seven-second trailer cut, with a link to the full trailer.
6. **04 The making.** Four points about how the work is made, each with a measured number:
   Claude writes and the tests decide (14 merged pull requests in two days, 568 to 870
   tests), agents that wait for a person's approval, a second agent reviewing the first,
   and 15% against 100% on the same 13 questions.
7. **Close.** "Have a piece of software you keep wishing existed?" with links to the GitHub
   account and to open an issue here.

## How the site is built

- **One static page.** Hand-written HTML, CSS and JavaScript. No framework and no build
  step: the files in the repository are the files the browser runs.
- **No third-party origins at runtime.** No CDN, no analytics, no embeds. The display face,
  Instrument Serif, is self-hosted in `assets/fonts/`.
- **Every animation has a still version.** The shader, the scroll reveals, the Opsis scrub
  and the style loops follow `prefers-reduced-motion`, pause when off-screen or when the tab
  is hidden, and leave a readable page if WebGL cannot start.
- **Measured numbers only.** Every figure on the page comes from a real run, test suite or
  recording. Takes labelled unedited are single recordings with no cuts.
- **Deployed on every push to `main`.** `.github/workflows/pages.yml` publishes the
  repository root to GitHub Pages.

```
index.html                  the page
assets/css/site.css         styles
assets/js/site.js           shader, reader voice, Opsis scrub, reveals, demo takes
assets/audio/               the reader clip and its word timings
assets/video/               the demo takes, the Opsis footage, the style loops, the trailer cut
assets/img/                 Opsis stills, posters, the social card
assets/fonts/               Instrument Serif and its licence
tools/                      scripts that render the page's media
tests/                      site and changelog checks
docs/                       design spec and the data the media scripts write
```

## How it is made

The site is written with Claude Code, like the projects it shows. [AGENTS.md](AGENTS.md)
holds the rules an agent follows here, and [CHANGELOG.md](CHANGELOG.md) records every
change.

The media is rendered by scripts, not drawn by hand. Each one runs against a local checkout
of the project it shows and is run by hand, not in CI:

| Script | What it writes |
| --- | --- |
| [`tools/make_reader_audio.py`](tools/make_reader_audio.py) | The reader clip, spoken by Rhapsode's Kokoro engine, and the per-word timings inlined in `index.html` |
| [`tools/make_translation_demo.py`](tools/make_translation_demo.py) | The four translated sentences, from Rhapsode's on-device translator |
| [`tools/make_translation_clip.py`](tools/make_translation_clip.py) | The 25-second take of a Spanish voice reading a translated page |
| [`tools/make_opsis_demo.py`](tools/make_opsis_demo.py) | The Opsis montage, cut at the pauses in the narration |
| [`tools/make_style_variants.py`](tools/make_style_variants.py) | One Opsis beat as four keyframes, one per art style |
| [`tools/make_style_clips.py`](tools/make_style_clips.py) | Those four keyframes animated with Opsis's motion path |
| [`tools/og-source.html`](tools/og-source.html) | The 1200×630 page the social card, `assets/img/og.png`, is rendered from |
| [`tools/changelog_render.py`](tools/changelog_render.py) | The changelog block at the bottom of this file |

Never hand-edit the reader clip or its timings: change the passage, then re-run
`tools/make_reader_audio.py` with Rhapsode's Python environment. The docstring at the top
of each script says what it needs.

## Run it locally

```powershell
python -m http.server 8137
```

Then open <http://localhost:8137>. There is nothing to install.

## Test

```powershell
python -m unittest discover -s tests -v
```

[`tests/test_site.py`](tests/test_site.py) checks that every local file the page loads
exists, that nothing loads from another origin, that there is one `h1` and every image has
`alt` text, that the reader timings match the passage, and that the page is not
double-encoded. [`tests/test_changelog.py`](tests/test_changelog.py) checks that the block
below matches [CHANGELOG.md](CHANGELOG.md). `.github/workflows/check.yml` runs both on every
push and pull request.

## License

MIT, see [LICENSE](LICENSE). Instrument Serif is licensed separately under the SIL Open
Font License 1.1, in [assets/fonts/OFL.txt](assets/fonts/OFL.txt).

<!-- CHANGELOG:BEGIN -->
## Changelog

Newest first. The full history is in [CHANGELOG.md](CHANGELOG.md); this block is generated from it by `tools/changelog_render.py`, so edit the changelog, not this copy.

### Unreleased

**Changed**

- **The Librarian clip says what it is.** It was labelled an unedited take, which on this page means one continuous recording. It is screenshots of one real run, each held long enough to read, so it is now labelled "One real run" and the caption says how it was made.
- **The README is rewritten to match the page.** It walks the page section by section, says how the site is built and how its media is rendered, and no longer links to the Opsis repository, which stays private until its beta.
- **The page is about building the software I wish existed, with Claude.** The title, the hero, the stack strip, "The making" and the closing call no longer pitch "local-first AI": they say how the work is made, with Claude and Claude Code, and back it with measured numbers from Rhapsode's Librarian (14 merged pull requests in two days, 568 to 870 tests, three independent agent reviews, 15% vs 100% on the same 13 questions). Product facts that are still true, such as Rhapsode reading and translating on the device, stay. The social preview image is re-rendered with the new line.

**Added**

- **The Librarian, on Claude.** Rhapsode's section gains a paragraph, a spec row and an unedited 41-second take recorded headless with Claude Opus 5.5: a cited answer, a note saved after Approve, and a translation shown with its cost, then checked by the Reviewer.

*...and 39 more entries in [CHANGELOG.md](CHANGELOG.md).*

<!-- CHANGELOG:END -->
