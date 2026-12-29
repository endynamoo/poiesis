# Changelog

Newest first. Every change lands here in the same commit, under `Unreleased`, and moves
under a version heading when one is cut. `python tools/changelog_render.py` mirrors the top
of this file into the README; `tests/test_changelog.py` fails when that copy is stale.

## [Unreleased]

### Added

- **Night Editor is the fifth project:** an MCP server that lets Claude work on a YouTube channel and
  asks before every change, with a replay of its first three real changes.
- **Each VR mod has a page of its own.** [Armored Core 6 in VR](https://endynamoo.github.io/poiesis/armored-core-6-vr/)
  is Rubicon Eyes' page: clips, the full mission, what has been flown, how to get in.
  [Genkō: Fallen Tsushima](https://endynamoo.github.io/poiesis/genko/) says what a total
  conversion is and how to know the real one. Both answer the first questions people ask.

### Changed

- **Coral Eyes is at v0.1.3,** on both pages: restarts come back in VR, and B dodges in Hybrid mode.
- **Rubicon Eyes is Coral Eyes now,** on both pages, with v0.1.2: the boss cut open by hand as its new clip, what is new, the
  missions flown, and Coral Vision, which it works side by side with.
- **Night Editor 0.4.0:** it remembers which comments are dealt with, and the section says so, with its new numbers.
- **Night Editor 0.3.0:** it writes comments and answers now, and the section has its new numbers.
- **Opsis' section is new from the ground up:** the film first, then Faraday's sentences beside the pictures they became,
  each leading to its place in the film, and openly what works and what is not done yet. The pinned scroll stage is gone.
- **What was out of date is gone:** Opsis' source is public and linked, and its section no longer promises a date. Rubicon
  Eyes shows its Alpha's boss fight and links the film. Night Editor's numbers are today's. Two tests keep such things from
  coming back.
- **Rubicon Eyes' page has two new clips:** the boss going down, and Hybrid mode beside its description, one to one or made for VR.
- **Rubicon Eyes' page shows the Alpha's film:** a whole mission, boss and all; the first film is linked under it.
- **The contents line and section 04 name Rubicon Eyes' Alpha,** v0.1.0 of 2026-12-24, with its two modes, Hybrid and
  Motion.
- **Night Editor's section is that of v0.2.1:** pictures, uploads and publishing, and its research note on walling off
  what a program does not need.
- **Rubicon Eyes' page is the Alpha's:** the two play modes, Hybrid and Motion, version 0.1.0, and an answer for those who want no motion controls.
- **The page says what it is to search engines:** a title and a description with the words people look
  for, a canonical address, and the five projects as structured data.
- **Rubicon Eyes is out,** and its section says so: the alpha's release candidate, v0.1.0-rc1,
  on 2026-12-22. Genkō's section names v0.4.1 and its mesh slicing.
- **Rhapsode's version reads v0.4.0-beta,** the release that ships the Librarian in the
  Windows installer and the macOS DMGs.
- **The page is redesigned on one grid.** Every section and every recording now hangs from
  the same left edge, and every take is set the same way: its slate, the footage, and the
  caption and transcript beside it on a wide window. The type scale is larger and steadier,
  Rhapsode's reader stays beside its copy as it scrolls, and Rhapsode's takes follow in
  chapters, with the Librarian on Claude second rather than last.
- **The hero ends in a contents line** for the three projects, with what each one does and
  its version, so a phone, which has no section links in its header, can still jump to each.
  On a tall window or a phone the quasar sits in the empty band instead of behind the text.
- **The tool strip is a list, not a marquee.** The same tools, grouped by what they do for
  the work, and still under reduced motion instead of wrapping into rows of stray dots.
- **"The making" leads with its numbers.** Each of the four receipts opens with its measured
  figure — 568 → 870 tests, Approve before any write, 3 independent reviews, 15% → 100% —
  set large, instead of burying it in small grey text.
- **TsushimaVR is Genkō: Fallen Tsushima, and a beta.** The section, the header and the hero
  use the mod's new name and say it was TsushimaVR. It now says what the mod's README and
  releases say on 2026-12-22: a rolling beta, v0.4.0 Kuji on 2026-12-18, the Big Crunch
  finished, jutsu cast with your hands and the woman samurai verified in the headset, the
  Big Bang update next in one to two months, and 190 working hours. The "over 150
  self-tests" figure is gone, because the README no longer states it. The footage stays the
  alpha trailer cut and is still labelled alpha footage.

- **The Librarian clip says what it is.** It was labelled an unedited take, which on this page
  means one continuous recording. It is screenshots of one real run, each held long enough to
  read, so it is now labelled "One real run" and the caption says how it was made.
- **The README is rewritten to match the page.** It walks the page section by section, says
  how the site is built and how its media is rendered, and no longer links to the Opsis
  repository, which stays private until its beta.

- **The page is about building the software I wish existed, with Claude.** The title, the
  hero, the stack strip, "The making" and the closing call no longer pitch "local-first AI":
  they say how the work is made, with Claude and Claude Code, and back it with measured
  numbers from Rhapsode's Librarian (14 merged pull requests in two days, 568 to 870 tests,
  three independent agent reviews, 15% vs 100% on the same 13 questions). Product facts that
  are still true, such as Rhapsode reading and translating on the device, stay. The social
  preview image is re-rendered with the new line.

### Fixed

- **The quasar stops drawing when the hero is off-screen.** The page measured whether the
  hero was visible but drew the shader every frame anyway; it now spends no frames on it once
  you have scrolled past.
- **The reader keeps time under reduced motion.** With reduced motion on, pressing play spoke
  the passage while the clock stayed at 0:00 and no word lit. The words and the clock now
  follow the voice; only the waveform stays still.
- **Opsis's link no longer touches its note,** and on a phone the Unreleased banner sits in the
  dark foot of the still instead of across a face. The pinned stage now needs 861 px of height,
  so a shorter window gets the still plate instead of copy running into the timeline.

### Added

- **Rubicon Eyes, the fourth project.** A section for the VR mod for *Armored Core VI: Fires
  of Rubicon*, after Genkō, with a link in the header and a fourth entry in the hero's
  contents line. It says what the mod's README says on 2026-12-22: a developer preview, the
  alpha planned for December 25, nothing to download yet, what already works in the headset,
  offline only without Easy Anti-Cheat, built on Genkō's plumbing, and not affiliated with the
  game's makers. Its pace is the point, so it gives the count: 42 merged pull requests and 114
  commits in its first two days. The footage is the mod's own eight-second day-one clip of the
  arm gun and the shoulder cannons firing, seen from the AC's head (1.0 MB, 21 KB poster),
  labelled developer-preview footage, silent and never autoplayed.

- **The Librarian, on Claude.** Rhapsode's section gains a paragraph, a spec row and an
  unedited 41-second take recorded headless with Claude Opus 5.5: a cited answer, a note saved
  after Approve, and a translation shown with its cost, then checked by the Reviewer.

- **TsushimaVR is described as it is today.** The section was written from a checkout weeks
  behind the mod's repository, so it called a downloadable rolling alpha "pre-alpha source,
  not a release" and said combat did not work. It now says what the README says on
  2026-12-08: v0.1.445 with a launcher, combat and weapon physics confirmed in the headset,
  the pre-beta on 2026-12-11 and the beta on 2026-12-18, over 150 self-tests in every build,
  and that it is still not a finished release. The version carries its date, because it moves
  daily. The footage is now the mod's own seven-second trailer cut (0.9 MB, 27 KB poster), with
  a link to the full trailer with sound; the old clip is removed.

### Added

- **TsushimaVR, the third project.** A section for the VR conversion mod for *Ghost of
  Tsushima: Director's Cut* on PC, with a nav link, a line in the hero and OpenXR and D3D12 in
  the stack strip. It says plainly that the mod is pre-alpha source for contributors, not a
  release: what works on the development setup (head tracking, stereo 3D, Jin's own arms), what
  does not (combat, menus, packaging), and the one setup it was checked on, 2026-11-29. The
  footage is the author's own six-second recording from the mod's repository, re-encoded to a
  305 KB mp4 with a 16 KB poster; it plays only when asked, like the other takes. The page
  states that the mod is unofficial and not affiliated with the game's makers, and uses none of
  their logos or art.
- **Pages builds and deploys in two jobs.** The current action majors alone did not stop the
  failure: on a third push the deploy step asked for the artifact about two seconds after the
  upload and still got "No artifacts named github-pages were found", with the artifact present
  ten seconds later. The deploy now runs in its own job that starts after the upload completes,
  which is the gap the official Pages template relies on.
- **The translation take.** A 25-second recording of the app reading a Spanish translation of an
  English page: the voice is `ef_dora`, the bar under the page carries each translated sentence,
  and the lit word is the Spanish word being spoken. Recorded by `tools/make_translation_clip.py`,
  which boots the app against a throwaway data directory and captures the audio the same way the
  Rhapsode take's is captured.
- **Translation samples, under the Rhapsode take.** The sentence the demo speaks, in
  Spanish, French, Japanese and Chinese — produced on this machine by the translator Rhapsode
  installs itself (Qwen2.5-7B-Instruct q4 through llama.cpp), 2.5–3.3 s a line. The caption
  names the model, says where it ran, notes that macOS uses Apple's framework instead, and
  explains why Hindi is absent: it looped on every local model measured here, so the app routes
  it to a server the reader runs.
- **The site is live.** `endynamoo.github.io/poiesis` publishes on every push to `main`
  again: the repository is public, Pages is configured with `build_type=workflow`, and the
  deploy workflow has its `push` trigger back.
- **The workflows run the current action majors** — `checkout@v7`, `setup-python@v7`,
  `configure-pages@v6`, `upload-pages-artifact@v5`, `deploy-pages@v5`. The old ones ran on a
  deprecated Node, and on two pushes in a row the deploy failed with "No artifacts named
  github-pages were found" while the upload step still reported success.

### Fixed

- **The style loops stop when the tab is hidden.** `AGENTS.md` asks that anything looping
  pause off-screen *or* when the tab is hidden; the four clips only did the first. They now stop
  on `visibilitychange` and restart together if the grid is still on screen (measured: playing at
  `t=1.78` on all four, `paused: true` on all four once hidden, in step again on return).
- **The hero no longer waits on an observer to be seen.** Reveals already on screen at first
  paint are marked in the next animation frame; only below-the-fold reveals still wait. Measured
  in-browser under 4× CPU and a 1.6 Mbps link, the largest contentful paint is ~1.5 s; Lighthouse's
  *simulated* mobile run still reports 4.8 s, which is its Lantern estimate rather than a
  measurement of the page.

### Changed

- **Rhapsode is at v0.3.6-beta** and the page says so, with the release it points at.
- **Opsis's repository is private until its beta**, so the page no longer links to it: the CTA
  reads "Follow the build on GitHub" and points at the account, and the copy says plainly that
  Opsis's source opens with the beta instead of calling both projects' code public.
- **The style demo moves.** Four clips instead of four stills: one beat of chapter one,
  animated four times — warm cel, woodcut, ukiyo-e, neo-noir — so the comparison is the film
  and not the frame. Each keyframe was composed by the product's own path
  (`identity + style + scene`), then handed to Wan 2.2 I2V with the same style line as its
  motion prompt, which is what the app's motion job does. Silent, looping, 5 seconds each
  (~320 KB), all four started together so they stay in step; they pause when the grid leaves
  the screen and stay on their posters under reduced motion.
- **The look is a field, shown four ways.** The grid explains the mechanism the product
  actually uses: every keyframe is composed as *identity + style + scene*, the same style line
  goes to the motion model, and the director is told not to invent a colour the style does not
  name. Rendered on this machine by `tools/make_style_variants.py` and
  `tools/make_style_clips.py`, which call Opsis's own keyframe and motion composition.
- **Opsis footage, from the pipeline itself.** Thirty-five seconds cut from four of the
  twenty-two shots that made chapter one — keyframes painted with FLUX.2 klein, motion
  generated with Wan 2.2 on the local card, narration spoken by Chatterbox Turbo, the source
  being Faraday's own 1831 *Experimental Researches*. It sits under the Opsis stage with a
  shot-by-shot transcript. Every cut lands in a pause the narration leaves between sentences,
  so the voice finishes its thought before the picture changes. Because a pre-alpha shown
  beside a shipped product reads as shipped, it is labelled **Alpha footage** twice: a violet
  pill beside the slate, and the first words of the caption.
- The **Rhapsode demo**, embedded: one unedited 65-second take recorded by the app's own
  `scripts/record_demo.py` — library, Kokoro reading with the words lighting up, a search
  that finds the phrase, a chapter film assembled from stills, then the settings that decide
  what the machine may do on its own. Re-encoded to 2 MB (1280 px, CRF 30, mono AAC) with a
  poster frame from the film beat, a written caption, and a timestamped transcript of what is
  on screen, since the take carries the app's own narration rather than captions.
- The Poiesis site: one scrolling page that presents **Rhapsode** and **Opsis** as working
  local-first AI products rather than screenshots and adjectives, and says who built them.
- A WebGL hero: a quasar — black event horizon, photon ring, a tilted disk of violet
  ellipses, twin jets — turning over drifting dust and leaning toward the pointer, painted at
  capped resolution, paused off-screen, and frozen to one still frame when the visitor asks
  for reduced motion.
- The Rhapsode reader drawn in HTML and CSS — a passage from the *Meditations* where the
  spoken word lifts to paper-white, a waveform that follows the same clock, and an opt-in
  WebAudio tone so the movement is not decoration.
- The Opsis stage: eight real stills from chapter one of the pipeline, dissolved by scroll
  against a beat timeline with a moving playhead and a running timecode. The same frames
  become a swipeable storyboard strip on phones.
- Four "receipts" in the making section: local by construction, one door to the GPU,
  verified not vibed, and built with agents answered by tests — each with measured numbers.
- A generated social card, an SVG favicon, Open Graph and Twitter metadata, and a
  self-hosted display face so the page makes no third-party requests at runtime.
- `tools/changelog_render.py` and `tests/test_changelog.py`, the same generated-README
  changelog rule as the sibling repos.
- `tests/test_site.py`: every local `src`/`href` in the page resolves, there is exactly one
  `h1`, every image has an `alt`, and nothing loads from another origin.
- GitHub Pages deployment and a CI check on push and pull request.

### Changed

- **The Opsis footage no longer cuts sentences in half.** The first cut took a flat six seconds
  from each shot, which chopped the narration mid-thought. Each cut now lands in a pause the
  voice itself makes — found with `silencedetect` on the source clips and confirmed after the
  join: every seam ends in −48 to −54 dB of room tone, and the shots are joined with hard cuts
  instead of fading both ends to black, because the double fade put a dead black frame between
  them. The clip is 35 seconds now, not 24.
- **Each demo silences the other.** Pressing play on the footage pauses the reader's voice and
  vice versa, so the page never talks over itself. A take paused from its own controls gets its
  play pill back.
- **The opening line now says what I actually do.** "I make machines…" was the wrong claim;
  it reads **I develop software that reads books — and software that films them.** The social
  card was re-rendered to match, since the headline is baked into it.
- **The page says whose software this is.** "To empower." now leads the byline under the
  hero, followed by *built in the open at endynamoo — it's our software, not mine, and it
  stays free forever*. The solo framing is gone everywhere: *The making* now says the work is
  built in the open by everyone who shows up, the close section invites the code to be taken,
  and the footer reads *the products are MIT: our software, free forever*. The hero meta says
  `MIT · free forever` instead of just `MIT`.
- **The Rhapsode panel is current with 0.3.4-beta** instead of describing 0.2.0: on-device
  translation through Apple's framework or a local model, library search by words or by
  meaning, the warm-ahead cache that makes the first press of play instant, and spec rows
  rewritten to what the repo actually ships (voice and languages, formats incl. URL, search,
  platforms and 0.75–3×). The demo slate no longer pins a version the take was not recorded
  from.
- **The Opsis stage says it is unreleased.** A banner sits on the frame beside the shot slate —
  violet beacon, `Unreleased · ETA ~2 weeks to public beta` — so a pre-alpha is not read as a
  shipped product. It is real text, not decoration, so it is announced too.
- The whole page wears **Rhapsode's palette** instead of its own warm one: violet signal
  (`#8b7bff`) on near-black (`#07070d`), cyan (`#5fd8f5`) as the second voice, and paper
  tinted the same violet (`#ece9f8`). Contrast was re-measured, not assumed — body text
  16.8:1, accent on ground 6.1:1, secondary 7.6:1, all AA. Opsis keeps its warm stills; only
  the frame around them belongs to the brand.
- The reader's play button plays **Kokoro-82M speaking the passage**, not a synthesised
  placeholder tone. `tools/make_reader_audio.py` renders the clip from the Rhapsode
  install, writes the phoneme timings into the page, and the highlight, the timecode and
  the waveform all follow the audio itself — the bars are the clip's own signal.
- The Opsis capability chips sit in a two-column grid with content-sized pills and
  left-aligned labels, so all four labels line up on two clean edges instead of each
  floating at a different x. Asset URLs carry a `?v=` so a stylesheet change is not
  masked by the browser cache.

### Removed

- The public deployment, for now. The repository is private while the page is finished, and
  GitHub Pages does not publish from a private repository on a free account, so
  `endynamoo.github.io/poiesis` is offline until the repository is public again or the site
  moves to a host that serves private repositories. The deploy workflow is kept, manual-only.

### Fixed

- **The reader's first press no longer pays for the audio.** The clip is preloaded and
  fetched, and the analyser graph is built, while the reader is still looking at the page —
  and playback is no longer gated behind `AudioContext.resume()`, which used to sit in front
  of the first frame. This is Rhapsode's `044b2a7` (*warm the sentence on screen before play
  is pressed*, 1257 ms → 75 ms to first sound) applied to a page whose clip is a file rather
  than a synthesis. Instrumented run: the audio graph used to be constructed inside the click
  (created 1204 ms, press 1201 ms); it is now built 905 ms before the press, and press →
  first frame measures 5–15 ms locally.
- The Opsis stage no longer pins itself on a short window. Below 760 px of viewport height
  it becomes a static plate — still, storyboard, copy, timeline — so the capability chips
  can no longer run into the timeline rail, which is exactly what a wide, short window was
  doing. The scrub and the live timecode only run while the stage is genuinely pinned.
- The page's text is UTF-8 end to end, and `tests/test_site.py` now fails if a PowerShell
  read/write cycle double-encodes it into `â€"` and `Â·`.
- The Opsis slate and the storyboard captions name the shot and take each frame really is
  (03–21 of 22), rather than a running index.
- The social card is referenced by its absolute Pages URL, so link previews resolve when
  the site is served from a subpath rather than a domain root.
