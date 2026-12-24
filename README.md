# Poiesis

Poiesis is the portfolio site for the software I wish existed, built with Claude as the
crew. It is one static page that presents five projects, each with footage of it working:

- **[Rhapsode](https://github.com/endynamoo/rhapsode)**, a reader that speaks books aloud,
  paints them and answers questions about them.
- **Opsis**, a studio that turns a book into a film you can cut. Its repository is private
  until the public beta.
- **[Genkō: Fallen Tsushima](https://github.com/endynamoo/tsushimavr)**, formerly
  TsushimaVR, a VR conversion of Ghost of Tsushima you fight in with your own hands.
- **[Rubicon Eyes](https://github.com/endynamoo/rubiconvr)**, a VR mod for Armored Core VI:
  Fires of Rubicon where your AC's arms are your arms. A developer preview; the alpha is
  planned for December 25, 2026.
- **[Night Editor](https://github.com/endynamoo/night-editor)**, an MCP server that lets Claude
  work on your YouTube channel and asks you before every change.

Live at **<https://endynamoo.github.io/poiesis/>**.

The name is the Greek word for making, from Aristotle's *Poetics*. Rhapsode is the reciter
and Opsis is the spectacle; Poiesis is the making behind both.

## What is on the page

Every section hangs from one grid, and every recording is set the same way: a slate that
says what kind of take it is, the footage, and its caption and transcript beside it on a
wide window or under it on a narrow one.

1. **Hero.** "I build the software I wish existed — with Claude as the crew." A WebGL quasar
   turns over drifting dust beside the headline, or in the empty band above or below it on
   a tall window or a phone. Below it, a contents line for the five projects: what each
   one does and its version or status, each a link to its section.
2. **The crew and the tools.** What the projects are built with, grouped by job: Claude
   Code and Claude Opus 5.5, the agent stack, the models that run on the machine, the
   shipping tools, and OpenXR and D3D12 for the headset.
3. **01 Rhapsode.** A reader window drawn in CSS plays a passage from *Meditations* in
   Rhapsode's own Kokoro voice, lighting each word from the real phoneme timings; it stays
   beside the copy as the copy scrolls. Then the app itself in one unedited take, reading,
   searching and building a chapter film (1:05); the Librarian answering on Claude Opus 5.5
   with citations, approvals and a Reviewer, as screenshots of one real run (0:41); and a
   Spanish voice reading an English book translated on the device (0:25), with the same
   sentence in four languages.
4. **02 Opsis.** Eight real stills from chapter one, dissolved by scroll against a beat
   timeline. Marked unreleased, with the time to its public beta. Then 35 seconds of alpha
   footage cut at the narration's pauses, and "One scene, four looks": one beat rendered in
   four art styles where only the style string changes.
5. **03 Genkō: Fallen Tsushima.** Formerly TsushimaVR. What the mod does, its status as a
   rolling beta with the version and its date, what you need to play it, and the mod's own
   seven-second trailer cut from the alpha, with a link to the full trailer.
6. **04 Rubicon Eyes.** A VR mod for Armored Core VI: what already works in the headset,
   its status as a developer preview with the date its alpha is planned for, what you need,
   that it runs offline only without Easy Anti-Cheat, its pace (42 merged pull requests and
   114 commits in its first two days), and the mod's own eight-second day-one clip of the
   guns firing, seen from the AC's head.
7. **05 Night Editor.** An MCP server that lets Claude work on a YouTube channel and asks before
   every change, with a replay of the first three changes it made (0:21).
8. **06 The making.** Four points about how the work is made, each led by its measured
   figure: Claude writes and the tests decide (14 merged pull requests in two days, 568 to
   870 tests), agents that wait for a person's Approve, a second agent reviewing the first,
   and 15% against 100% on the same 13 questions.
9. **Close.** "Have a piece of software you keep wishing existed?" with links to the GitHub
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
assets/video/               the demo takes, the Opsis footage, the style loops, the VR clips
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

**Added**

- **Night Editor is the fifth project:** an MCP server that lets Claude work on a YouTube channel and asks before every change, with a replay of its first three real changes.
- **Each VR mod has a page of its own.** [Armored Core 6 in VR](https://endynamoo.github.io/poiesis/armored-core-6-vr/) is Rubicon Eyes' page: clips, the full mission, what has been flown, how to get in. [Genkō: Fallen Tsushima](https://endynamoo.github.io/poiesis/genko/) says what a total conversion is and how to know the real one. Both answer the first questions people ask.

**Changed**

- **The contents line and section 04 name Rubicon Eyes' Alpha,** v0.1.0 of 2026-12-24, with its two modes, Hybrid and Motion.
- **Night Editor's section is that of v0.2.1:** pictures, uploads and publishing, and its research note on walling off what a program does not need.
- **Rubicon Eyes' page is the Alpha's:** the two play modes, Hybrid and Motion, version 0.1.0, and an answer for those who want no motion controls.
- **The page says what it is to search engines:** a title and a description with the words people look for, a canonical address, and the five projects as structured data.
- **Rubicon Eyes is out,** and its section says so: the alpha's release candidate, v0.1.0-rc1, on 2026-12-22. Genkō's section names v0.4.1 and its mesh slicing.
- **Rhapsode's version reads v0.4.0-beta,** the release that ships the Librarian in the Windows installer and the macOS DMGs.

*...and 52 more entries in [CHANGELOG.md](CHANGELOG.md).*

<!-- CHANGELOG:END -->
