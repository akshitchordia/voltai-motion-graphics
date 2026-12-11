---
name: motion-design-system-builder
description: Build a complete motion-graphics design world for any brand or personal brand, starting from their guidelines and references. Covers intake, reference breakdown, foundations, direction tests (stills, storyboards, video versions), the component kit, motion grammar, generated assets (Higgsfield), sound, locking, and the iteration loop. Use when someone says "build a design system", "design world", "motion system", "brand motion language", or hands over brand guidelines for motion graphics.
---

# Motion Design System Playbook

How to turn a brand's guidelines into a full motion design world: every frame, font, colour, move, transition and sound decided, tested and locked, so any editor (human or agent) can produce on-brand videos without re-explaining anything.

This is the process we used to build a working system for vertical talking-head reels, written so it works for **any brand, any format, any platform**.

---

## 0. What you are building

The finished design world is a small set of documents plus a kit, not a single file.

| Output | What it is |
|-|-|
| `BRAND_GUIDELINES.md` | The short, readable version for people: look, colours, type, modes, never list |
| `DESIGN_SYSTEM.md` | The single source of truth: every value, marked LOCKED / PROPOSED / OPEN |
| `STANDARD.md` | The production standard: "video in, finished video out", step by step, with exact numbers |
| Lock files | One per locked component (caption style, text card, opening, transitions), with a reference frame or clip |
| Boards (HTML) | Reference breakdown board, direction boards, storyboards. Stills side by side, labelled, pick marked |
| The kit | Reusable code / templates for each component, plus one reference build that shows everything working together |
| Memory / log | Dated log of every decision, piece of feedback and change of mind, in the client's own words |

**The golden rule:** one design system. Everything (captions, graphics, transitions, sound) lives inside it. When two docs disagree, the newest lock wins and the old line gets marked "(replaced DD Mon YYYY)".

---

## 1. Operating rules (apply in every phase)

1. **Status on every value.**
   - **LOCKED:** approved by the client. Use exactly.
   - **PROPOSED:** our default. Use it until they change it, and flag it the first time it shows in a render.
   - **OPEN:** needs their input before it can be built.
2. **Never leave two live versions.** When something changes, mark the old line "(replaced DD Mon YYYY)" and keep it for history. Never silently delete.
3. **Show, don't describe.** Options are always stills side by side, labelled (A, B, C...), with our pick marked. "Show me first" means stills (or a short low-res clip when the point is motion), never the full render.
4. **Test on real content.** Real footage, real headlines, real numbers. Never lorem ipsum, never placeholder people. A system that only looks good on fake content is not a system.
5. **Storyboard before build.** No full render until the client says build.
6. **Change only what was asked.** Patch the exact frames; keep everything else identical to the last version.
7. **Capture feedback verbatim.** Log their words as closely as possible, then translate each note into a rule ("RULE: ..."). The rule goes into the system docs the same day.
8. **Be honest about limits.** If a requested look will be worse, say so in one line, then still build what they asked.
9. **Keep every version.** v1, v2, v3... nothing gets overwritten. Superseded docs go to `_archive\`.

---

## 2. Phase 1: Intake

Collect everything before designing anything.

**From the brand**
- Their guidelines (logo files, colours with hex values, fonts, tone, do's and don'ts).
- Their gold-standard examples: "the 2-3 pieces you love most" (theirs or anyone's).
- Their anti-examples: "what you never want to look like".
- Who the audience is and where it plays (platform, length, aspect ratio, sound on/off).

**Technical frame**
- Canvas size and aspect (e.g. 1080x1920 for 9:16), frame rate, length range.
- Platform safe zone (UI overlays: captions and graphics must avoid them). Write it as exact pixel rules.
- Loudness target (e.g. -14 LUFS for social), true peak.
- Source footage specs (resolution, fps, log/rec709).

**Asset inventory**
- Fonts: are the brand fonts licensed and available as files? If not, pick free (OFL) stand-ins early and get sign-off. Paid fonts that never arrive will stall the whole system.
- Logos: official, high-res, transparent. Trim padding.
- Footage, product screens, photos, music, SFX library.

**Ask in ONE list.** Everything missing goes into one asset/question list with a recommended default for each question. Don't drip questions.

---

## 3. Phase 2: Reference breakdown

The system is built from references, broken down like an engineer, not admired like a fan.

**Collect**
- 3-10 references: the brand's own picks first, then the best work in the same format.
- Separate them by job: caption references, motion-graphic references, opening/hook references, transition references, sound references.

**Measure, frame by frame**
- Shot length (average and range), how often the mode changes.
- Every transition: what it is, how many frames, what sound sits on it.
- Type: measure in pixels at your canvas size (cap height, tracking, leading, line indents), weights, case.
- Motion curves: plot the zoom/position over frames and name the easing (exponential ease-out over 1.4 s, ease-in-out cubic over 6 frames...).
- Colour: sample the real values; note which colour is only ever a glow, which is a fill.
- How text enters and exits, how numbers animate, how devices (phones, laptops) move.

**Catalogue every unique motion**
- Number them (M01, M02, ... Mnn), 3 frames each (start, middle, end), one line describing it, grouped by job:
  - titles and labels
  - lists and steps
  - diagrams and data
  - devices and screens
  - collections (logos, people, grids)
  - emphasis and chapters
  - calls to action
  - on-footage overlays

**Build the breakdown board** (HTML, stills in a grid): one section per reference, the motion catalogue, the measured specs, and a "needs" list.

**Translate, don't copy.** For every motion, note how it becomes ours: their accent colour becomes the brand's, their font becomes ours, their small tags get dropped if the brand bans them.

---

## 4. Phase 3: Foundations

Lock these before any component work. Each one gets a table with exact values.

**4.1 Geometry master (most important)**
One table that gives the size and position of everything on the canvas: every caption mode, every graphic area, windows, devices, logos, numbers, safe zone. Every future build is measured against it.

**4.2 Colour roles**
- Background / canvas.
- **One highlight colour family** (fills, active states). Fewer accents = more premium.
- Glow-only colours (a brighter version that only appears inside glows, never as a flat fill).
- Text on dark, text on light, inactive text (e.g. 35% opacity).
- Explicitly list banned colours.

**4.3 Typography**
- Roles: captions, headlines, labels, numbers, accent.
- One family for captions. Never mix two fonts in a caption.
- Sizes per mode (one size per mode, never drifting).
- Minimum size for any label (small text reads as "AI slop" on mobile).
- How numbers look and animate (e.g. sans-serif, rolling odometer that lands on the spoken word).
- Tracking, leading, case.

**4.4 Layout modes**
Define the modes the videos switch between (e.g. full-screen host, split screen, full-screen B-roll, full-screen graphic) and when each is used. Set a pace rule (e.g. change mode about every 3 s).

**4.5 Texture and finish**
- What gets texture and what never does (e.g. grain on graphics, never on people's faces).
- Grade for footage; edge blur / vignette rules.
- Test 4-6 texture options as stills before picking.

**4.6 Easing library**
A table of every move: name, curve, duration. Entrances, exits, zooms, line draws, text focus-in/out. Everything in the system uses only these.

---

## 5. Phase 4: Directions (the exploration round)

This is where the design world gets found. Expect many rounds.

1. **Build 3-10 distinct directions**, each with a name and a one-line idea (e.g. "editorial paper", "glass on silk", "riso print", "neon line art", "paper cutout collage").
2. **Same real frames for every direction.** Use 3-5 real beats from a real script so the comparison is fair.
3. **Stills first**, on one board, labelled, our pick marked with a one-line reason.
4. **Video versions of the favourites.** Short clips (5-10 s) of the 2-3 strongest, because motion changes everything.
5. **Mix and match is normal.** The client will often pick "V01, but with the graph animation from V02". Record it exactly.
6. **Run separate rounds** for: fonts (3-5 pairs), caption styles (3-5), openings/hooks (3-6), transitions (4-6), texture (4-6), devices (phone, laptop, TV), article/screen treatments, highlights.
7. **Record rejections as rules.** A rejected direction tells you as much as a chosen one ("CRT effect looks bad" becomes "no CRT / vintage-TV effect").

---

## 6. Phase 5: The component kit

Each component gets: a spec (sizes, timing, easing, colours), a reference frame or clip, its code/template, and a lock file once approved.

| Component | What to define |
|-|-|
| **Captions** | Chunking (2-4 words on phrase breaks), entrance per word, exit, size per mode, position per mode, shadow, line-end rules, number formatting |
| **Opening / first reveal** | The first 1-3 s after the host or product first appears: zoom curve, text layout, how text rides the zoom |
| **Hook** | Hook types (number, contrast, question, designed scene), how the first frame looks |
| **Text card** | Background, layout, leading from real font metrics, optical centre |
| **Numbers** | Font, size, odometer roll, what sits behind them, landing on the spoken word |
| **Data graphics** | Line graphs, comparisons, timelines: always showing the actual thing, only reported figures |
| **Devices** | Phone, laptop, monitor: clean PNG-style device, content that fills the screen natively, float-in with slight 3D tilt that settles, slow drift, screens change fast |
| **Logos** | Official files only; collection layouts (orbit, tile grid, carousel); position/size match across cuts |
| **People** | Real footage over photos; photo grids/cutouts for "who / how many"; never dots or icons for people |
| **Articles / posts / screens** | How a page is shown (inside a device, scrolling, documentary push), how the key line is revealed |
| **Transitions** | One table: seam type, transition, frames, sound |
| **Signature moves** | 1-3 named moves the brand owns (e.g. a grid reveal, a number behind the host). Give each a name so the client can ask for it by name |
| **End / CTA** | How the video ends, loop or not, CTA layout |
| **Cover frame** | Title style and frame choice for the grid |

**Signature moves need a full spec**: grid size, gaps, reveal order, per-block flash values, timing per block, zoom after, sound per block, when it switches in and out.

---

## 7. Phase 6: Motion grammar and content rules

**Grammar (applies to every element)**
- **Enter:** e.g. fade + blur 8 px to 0 + scale 92% to 100%, 8 frames, ease-out. Groups stagger 2-3 frames.
- **Exit:** hard cut or short blur/fade. Never slow.
- **Always alive:** slow push on every layout, rings rotate, devices drift. Nothing sits dead still, but a landed line or number is still.
- **On the word:** every element lands on the word it illustrates. One graphic beat per spoken phrase.
- **Highlight:** active = highlight colour with glow, inactive = dimmed. The highlight moves on the word.
- **Speed:** fast and decisive. Slow, floaty motion is the most common rejection.

**Content rules (the ones that matter most)**
1. **Show the actual thing being said.** Test: could this graphic sit under any other line? If yes, rebuild it.
2. **Real beats generic.** Real footage first, then a concrete motion graphic built around real content (real logos, real screens, real photos), then stills only inside a device. Abstract shapes, dots, bars and icon counters are the weak option.
3. **Real people over counters.** Anything about people is built from real photos/footage of people.
4. **Stills stay under ~1 s per cut.** Longer beats cut between several stills or use video. Otherwise it is a slideshow.
5. **No flat screenshots.** Pages and screens sit inside a device, or are shown as real recordings.
6. **Device screens must be filled** with native-shaped content. A 16:9 frame squeezed into a phone screen looks cheap. Rebuild the UI natively if needed.
7. **Every figure on screen is sourced.** Unverified figures are flagged before render. No invented index numbers.
8. **No small text.** No subtitles under headlines, source chips, footnotes, corner labels.

**The never list (anti-slop)**
Write the brand's own never list and keep it at the bottom of every doc. Starting set:
- small tags, chips, corner text, file/REC labels
- generic motion where a real image exists
- pop-up overshoot on serious graphics
- slow, floaty motion
- repeated whooshes
- texture or effects on faces
- cheap preset effects (glitch packs, CRT, light-leak burns) unless asked
- highlighter-on-a-page reveals
- inconsistent caption sizes, two fonts in captions
- anything outside the safe zone
- anything nobody asked for

---

## 8. Phase 7: Storyboard, then build

1. **Transcribe** the real script to word timings (component timings hang off words).
2. **Beat sheet:** every beat with time, line, mode, what's on screen.
3. **Asset list:** one list of everything needed, with sources, slots and search phrases.
4. **Storyboard:** a still of every beat (HTML board), options labelled where a choice is open, pick marked.
5. **Motion test:** short low-res clips for beats where timing is the question.
6. **Full build** only after "build". Then patch renders for changes only.
7. **Checks before delivery:** stills of changed moments, safe-zone overlay, edge/mask seams at full size, duration and frame count, loudness and true peak, sound balance at key beats.

The first full piece built in the system becomes the **reference build**: the gold standard and the code template for every future piece.

---

## 9. Phase 8: Generated assets (Higgsfield or similar)

Use generation to fill gaps, not to replace real material.

**When**
- Only when the client asks for it in that job, or when no real footage exists and the beat needs a cinematic/abstract shot.
- Default order: real footage > their own assets > stock/free-licence > generated.

**How**
- **Always state the credit cost before generating.** Never spend credits without a yes.
- Write prompts as a shot spec: subject, action, camera move (handheld, slow push, FPV), lens, light (practical, motivated), palette in brand colours, mood, duration, aspect ratio.
- Lock a **style reference** (one approved frame) and reuse it so every generation looks like one world.
- Generate stills/first frames first, review them as a board, then animate only the approved ones.
- Keep a prompt log: prompt, model, settings, cost, result, kept or rejected and why.
- Avoid clichés (no glowing brains, no generic data streams unless that is the brand).

**Limits**
- No realistic fakes of real people. Use anonymous figures, silhouettes or paper-cutout collages.
- No fake documents, quotes or records presented as real.
- No imitation of copyrighted characters.

---

## 10. Phase 9: The sound world

Motion and sound are designed together.

- **Voice** always on top (e.g. -14 LUFS stem).
- **Music:** the brand's track, from its strongest point at frame 0, ducked under speech (e.g. -10 dB, attack 40 ms, release 350 ms), falls away under the final hit.
- **SFX palette** mapped to the motion kit: one sound type per motion type (whoosh for cuts, shutter for flashes, pop for logos landing, click per grid block...).
- **Rules:** one cue sheet anchored to picture events; fewer, better cues; never repeat the same whoosh; analyse each sound (onset, peak, tail, hit count) and slice single hits; no beeps, braams, buzzers or dense clicks unless the brand wants them.
- **Master:** platform target LUFS, true-peak ceiling, measured on the final file.

---

## 11. Phase 10: Lock and document

**Lock file template**
```
# <COMPONENT> LOCK
Locked: DD Mon YYYY (client's words: "...")
Reference: <frame or clip path>
Code: <path>

## Spec
| Property | Value |
|-|-|
| size / position | ... |
| font / weight | ... |
| timing | ... frames, curve ... |
| colour | ... |
| sound | ... |

## Rules
- ...

## Replaced
- (replaced DD Mon YYYY) <old value>, why
```

**Docs to update when anything locks**
- The lock file
- `DESIGN_SYSTEM.md` (value + status)
- `STANDARD.md` if it changes the production steps
- `BRAND_GUIDELINES.md` if it changes the readable summary
- The memory log (dated line, their words)

**State of the system page.** Keep one HTML page that shows the current locked look of every component in stills. It is the fastest way for anyone to understand the brand.

---

## 12. The iteration loop

Every round follows the same loop:

1. **Show** (stills or short clips, labelled, pick marked).
2. **Listen and log** their words verbatim with the date.
3. **Translate** each note into a rule or a value change.
4. **Update** the system docs the same day.
5. **Patch** only what changed; re-render only those ranges.
6. **Check** (stills, seams, safe zone, sound, loudness).
7. **Deliver** with versioned file names (`<Name>_vN`), checksums verified, earlier versions kept.

Expect the look to change several times before it settles. In our build the split-screen layout was locked, removed, brought back blended, then re-locked in a new form within three days. Keeping the history made every reversal cheap.

---

## 13. Lessons we learned the hard way

- **Fonts:** confirm font files exist on day one. Paid fonts that never arrive force a redesign later.
- **References beat descriptions.** Measuring a reference in pixels and frames gets closer in one round than five rounds of "make it feel more premium".
- **Generic motion gets rejected.** Glass rows, dot counters, abstract bars look like AI slop. Concrete, literal, real-content graphics win.
- **Gimmick effects get rejected.** CRT TVs, glitch tears, highlighter pages, paper tears, light leaks: test them as stills, but expect them to lose to clean, real content.
- **Serious graphics don't bounce.** Overshoot pops on serious content feel cheap.
- **Serif numbers can look wrong** even when serif headlines look right. Test numbers separately.
- **Small text kills the frame.** On mobile, anything under ~36 px at 1080 wide reads as noise.
- **Faces are sacred.** No texture, no figures across the face, no mask lines, no seams.
- **Flashes are a budget.** Two or three in a piece; more ruins the vibe.
- **Stills become slideshows** after about a second. Use video or fast cuts.
- **Devices must be filled.** If the content doesn't fit the screen shape, rebuild the screen.
- **Quality compounds.** One high-quality final encode; never stack re-encodes.

---

## 14. Quick-start checklist for a new brand

- [ ] Intake done: guidelines, gold standards, anti-examples, platform, specs, assets, one question list sent
- [ ] Fonts available as files (or free stand-ins approved)
- [ ] 3-10 references collected and broken down (measured, motions catalogued M01-Mnn, board built)
- [ ] Foundations drafted: geometry master, colour roles, type, modes, texture, easing (all marked PROPOSED)
- [ ] Direction round 1: 3-10 directions as stills on real frames, pick marked
- [ ] Video versions of the 2-3 favourites
- [ ] Separate rounds: fonts, captions, opening, transitions, texture, devices, highlights
- [ ] Component kit specced and built; signature moves named
- [ ] Motion grammar + content rules + never list written
- [ ] Sound palette mapped to the motion kit
- [ ] First real piece storyboarded, built, checked, delivered = the reference build
- [ ] Locks written; DESIGN_SYSTEM, STANDARD, BRAND_GUIDELINES and the state-of-the-system page updated
- [ ] Iteration loop running: every note logged verbatim, turned into a rule, docs updated the same day
