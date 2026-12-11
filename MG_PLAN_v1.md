# VOLTAI MOTION GRAPHICS PLAN v1 (text)
Written 11 Dec 2026. Step 1 of 3: text plan → storyboard → Akshit approves → build.
Everything here is PROPOSED unless it says LOCKED. Nothing gets built until the storyboard is approved and Akshit says "build".

> **11 Dec 2026, NEW BASE.** Every time in this file is on the OLD base (the 5:03 preview). The final video is shorter at the head: **NEW = OLD − 17.393 s**, and the picture is 1.15x bigger and turned 5°. The per-MG new windows are in `BASE_v2.md`; words on the new base in `01_intake/TRANSCRIPT_v2.md`.

Built from: `01_intake/TRANSCRIPT_v1.md` (her real words with timings), the doc comments in `BREAKDOWN_v1.md` section 5, the doc drawings, `DESIGN_SYSTEM.md` v0, and a 2-second scan of where she stands in frame.

## How to read this
- **Times** are seconds from the first frame of the 720p preview (`A001C049_260103SW_preview_720p.mp4`). If the edit trims the head or anything inside, every time shifts by the same amount. Shown as `m:ss.s`.
- **Frames** are at 24 fps (footage is 23.976). (replaced 11 Dec 2026) Chat's motion tokens were converted at 25 fps. Now: fast 4 f, normal 7 f, slow 14 f, reveal 19 f, decrypt max 29 f, bob loop 67 f, glow ring 62 f.
- **Lands on the word** means the element finishes arriving on the first frame of that word. With the expo ease-out, the move starts 3 frames before the word.
- **Side** means the third of frame the graphic sits in. "Left" = frame left. She is mostly centre to centre-right, so left is the default free side.
- **Quotes** in "CLIENT NOTE" are verbatim from the doc comments.
- On-screen words follow **what she actually says** in the footage, not the script.

## 0. She said it differently from the script (affects on-screen text)
| # | Script | What she says (time) | Effect on graphics |
|-|-|-|-|
| 1 | "Bounded formal techniques" | Heard "Boundary formal techniques" (2:12.8). Probably "Bounded". | Wall label reads BOUNDED FORMAL. Check by ear. |
| 2 | "simulation is just not thorough" | Heard "simulation is just not formal" (2:18.2). | No on-screen text depends on it. Check by ear. |
| 3 | "Bitlevel equips agents with hybrid simulation-formal" | "bitlevel has a hybrid simulation formal" (2:21.9). No agents. | No "agents" on screen in MG10. |
| 4 | "sub-agents prove the properties in lean" | "bitlevel proves these properties in lean" (2:40.8). No sub-agents. | No "sub-agents" on screen in MG11. |
| 5 | "CPUs, GPUs, networking, custom silicon and even hyperscalers" | "GPUs, CPUs, networking silicon, custom silicon, even hyperscalers" (heard "hybrid scalers") (3:28.9). | List order follows her: GPUs first. No ASICs (Erfan's "add ASICs"): she didn't say it. |
| 6 | "root-caused a post-silicon bug **in a week**" | "root-caused a post-silicon bug that the customers were debugging for months" (3:43.5). **"In a week" is not said.** | MG15 can't put "a week" or "4 days" on screen without a call. OPEN Q6. |
| 7 | "bitlevel found a bug at a million cycles deep" | "I believe bitlevel found a bug at a million-cycle deep" (3:51.3) | No change. |
| 8 | B21 (AI chip design) "i think we can drop this" (Erfan) | **It is in the footage**, 4:09.1 to 4:33.7. | MG18 planned as OPTIONAL, depends on the cut. OPEN Q10. |

## 1. Two kinds of graphic
| Kind | What it is | Used for |
|-|-|-|
| **Panel** | A diagram on the Voltai grid in her free third. Max 576 px wide (30% of a 1920 frame), inset 72 px from the frame edge, up to 760 px tall, vertically centred. Pinned to the scene so it moves with the handheld camera. | Every diagram: MG04 to MG13, MG15 to MG20 |
| **Tracked callout** | Hairline box with crop corners and decrypt text, pinned to the scene beside her (Omi-style). No grid behind it. | Name tag MG01, emphasis phrases MG02, MG03, end line MG21, logo MG22 |

**Panel look is OPEN** and is the first storyboard question: A) solid white card with the grid, B) frosted white at about 85%, C) no card, ink lines straight on the footage. Pick: A for diagrams, because the brand is the light site and the brief points at the Jev white canvas. C may suit callouts.

**Canvases.** Diagrams that continue a thought share one canvas, and the camera travels across it (M03, the move Akshit liked) instead of cutting. There are four: "simulation vs formal" (MG05 to MG06), "three ways" (MG09 to MG12), "results" (MG14 to MG17), "team" (MG19 to MG20).

**Panel entrance and exit (PROPOSED).** In: grid tiles flip on from the edge nearest frame centre (M02, inside the panel only), 12 f. Out: tiles flip off, 8 f, or a hard cut on a seam. A panel leaves before each off-camera question, so every answer starts clean.

## 2. Overview
| ID | Beat | In → out | Side | Kind | What | Status |
|-|-|-|-|-|-|-|
| MG01 | B01 | 0:20.4 → 0:28.5 | right | callout | Name tag builds itself | PROPOSED |
| MG02 | B03 | 0:32.8 → 0:35.3 | left | callout | "tools for superintelligence" | OPTIONAL, default off |
| MG03 | B04 | 0:37.4 → 0:41.2 | left, pinned to wall | callout | "Scaling formal methods for silicon design" | PROPOSED (replaced 11 Dec 2026) |
| MG03 | B04 | 0:37.0 → 0:41.25 | behind her, then right | 3D gate → chip | "Scaling formal methods for silicon design" | LOCKED 11 Dec 2026 (v3) |
| MG04 | B06 | 0:47.6 → 0:54.4 | left | panel | Verification share bar, odometer to 70% | PROPOSED, number OPEN Q8 (replaced 11 Dec 2026) |
| MG04 | B06 | 0:47.5 → 0:54.7 | right, partly behind her, camera push | iceberg: 70% hidden mass, 30% tip | LOCKED 11 Dec 2026 (iceberg zoom v2), number OPEN Q8 |
| MG05 | B08 | 1:01.5 → 1:13.2 | left | panel | Simulation: sampled dots miss the bug | PROPOSED | (replaced 11 Dec 2026)
| MG05 | B08 | 1:02.6 → 1:13.25 | left, behind her | 3D test floor + camera push 1:08.4 | Simulation: tests light tiles, path stops one short, the bug | LOCKED 11 Dec 2026 (v2) |
| MG06 | B09 | 1:17.0 → 1:34.8 | left | panel (same canvas) | Formal: every dot goes green, then red path to the bug | PROPOSED | (replaced 11 Dec 2026)
| MG06 | B09 | 1:17.0 → 1:34.8 | left, moves with her | ∀ box, two answers + camera push | Formal: a property in, a proof for every input or the stimulus for the exact bug | LOCKED 11 Dec 2026 (F v2) |
| MG07 | B10 | 1:45.0 → 1:51.4 | right | panel | State explosion tree, no words | PROPOSED | (replaced 11 Dec 2026)
| MG07 | B10 | 1:45.0 → 1:51.4 | right, behind her | 3D cubes | Cell division: one green cube doubles to 512, no words | LOCKED 11 Dec 2026 (C v2) | (replaced 11 Dec 2026)
| MG07 | B10 | new base 1:27.0 → 1:34.2 | right | panel on her footage | Growing doubling tree (gate from a dot, 2/4/8 ... to level 10, pulses), no white, no mask, no words | LOCKED 11 Dec 2026 (B v3, final) |
| MG08 | B11 | 1:56.3 → 2:03.5 | left | panel | **bitlevel** reveal (signature) | PROPOSED | (replaced 11 Dec 2026)
| MG08 | B11 | 1:55.95 → 2:03.5 | behind her, then left | 3D word from bits | **bitlevel** born as green bits behind her, glides left (signature) | LOCKED 11 Dec 2026 (C+B) |
| MG09 | B12 | 2:08.6 → 2:12.6 | left | panel | Three ways: 01 DEPTH, 02 DATAPATHS, 03 LIVENESS | PROPOSED |
| MG10 | B13 | 2:11.7 → 2:32.4 | left, then see note | panel | Depth axis: wall at 30, bug at 3,000 | PROPOSED, A/B | (replaced 11 Dec 2026)
| MG10 | B13 | 2:11.7 → 2:32.4 (new base 1:54.31 → 2:15.01) | left, slides right at 2:25.8 | depth axis on a 3D plane | Depth axis: bounded formal fills to 30 and hits a wall, simulation thin, bitlevel green to the bug at 3,000 | LOCKED 11 Dec 2026 (A) |
| MG11 | B14 | 2:32.9 → 2:50.2 | left | panel | Datapath array, f(x, y), PROVED IN LEAN | PROPOSED | (replaced 11 Dec 2026)
| MG11 | B14 | 2:32.9 → 2:50.2 (new base 2:15.51 → 2:32.81) | right, slides left at 2:46.2 | RTL card + Lean card | RTL and proof side by side: solver chokes, proof lines link to the RTL, proved in Lean | LOCKED 11 Dec 2026 (C) |
| MG12 | B15 | 2:52.0 → 3:17.6 | left, then right | panel | Safety vs liveness loops, then the three failures | PROPOSED |
| MG13 | B16 | 3:23.6 → 3:33.6 | left | panel | In production: list lights word by word | PROPOSED |
| MG14 | B17 | 3:38.2 → 3:43.3 | left | panel (results canvas) | 10 BUGS → ECO = ENGINEERING CHANGE ORDER | PROPOSED (replaced 11 Dec 2026) |
| MG14 | B17 | new base 3:21.2 → 3:27.35 | right | D oversized kinetic type | 10 / bugs (stacked) → ECO decodes into Engineering / Change / Order | LOCKED |
| MG15 | B18 | 3:43.3 → 3:50.6 | left | panel (results canvas) | Months of grey | PROPOSED, OPEN Q6 | (replaced 11 Dec 2026)
| MG15 | B18 | new base 3:27.4 → 3:34.9 | left, words behind her | kinetic type | One line "post silicon bug the customers were" word by word; "debugging" then "months" huge behind her, settle left; red dot + grey bar | LOCKED 11 Dec 2026 (B v2, no "root-caused") |
| MG16 | B19 | 3:51.0 → 3:56.2 | left | panel (results canvas) | Depth axis runs to 1,000,000 | PROPOSED |
| MG17 | B20 | 3:56.2 → 4:02.0 | left | panel (results canvas) | Axis runs off the panel, ∞ in green | PROPOSED | (replaced 11 Dec 2026)
| MG17 | B20 | new base 3:39.6 → 3:45.4 | right | panel on her footage | "unbounded proofs", a green ∞ draws itself and keeps running, "never achieved before" | LOCKED 11 Dec 2026 (v1) |
| MG18 | B21 | 4:09.1 → 4:34.0 | left, then right | panel | AI designs, bitlevel proves | OPTIONAL, OPEN Q10 | (replaced 11 Dec 2026)
| MG18 | B21 | new base 3:51.7 → 4:08.6 | right | panel on her footage | One chip draws itself, multiplies into a queue, jams at a narrow gate, passes through green on "sound mathematical proofs" | LOCKED 11 Dec 2026 (v1) |
| MG19 | B22 | 4:37.8 → 4:46.6 | left | panel (team canvas) | Three real papers, one per name | PROPOSED |
| MG20 | B23 | 4:47.6 → 4:50.4 | left | panel (team canvas) | STANFORD, OLYMPIAD MEDALISTS | PROPOSED |
| MG21 | B24 | 4:52.8 → 4:56.4 | both sides | callout | End line, boxed words split by a line | PROPOSED |
| MG22 | B24 | 4:57.0 → 5:03.3 | sky | callout | Voltai logo in the sky | PROPOSED, logo file OPEN |

No graphic: B02 "building towards hardware superintelligence", B05 "bottlenecked by chips", B07 "stall AI progress". No notes in the doc, and they're good moments to leave her alone.

## 3. Each graphic

### MG01 · Name tag · 0:20.4 → 0:28.5 · right · callout
- **Line.** "Come on in." (0:20.4) / off-camera: "Hey, thanks for having us. So what's Voltai up to?" (0:21.5 to 0:25.1) / "Well, we've been building…" (0:25.9)
- **Client.** Liked the Jev name tag (M01, `01_intake/liked_name_tag_0m04s.png`).
- **Where.** She faces camera in the doorway at 0:22 and is left of centre by 0:26. Tag sits in the right third at her head height, pinned to the wall, with a hairline leader that ends on a dot just off her shoulder (never on her face).
- **Build.** 0:20.4 a 4 px box springs open wide (14 f, expo, no overshoot). Row 1: NAME, Space Mono caps, decrypts in (≤29 f). Row 2 grows down: TITLE. Row 3 grows: VOLTAI. Leader line draws from the box to her shoulder (10 f).
- **Out.** 0:28.5, as she lands "superintelligence" (0:28.6). Rows collapse up, box shuts (8 f).
- **Kit.** M01, decrypt text, crop corners, leader dot.
- **OPEN.** Her title (Q1). Name answered 11 Dec 2026: Priyanka Mathikshara.
- **Akshit 11 Dec 2026:** in at 0:21.1, right after "Come on in". Test v2: boards/storyboard_v1/anim/MG01_nametag_v2_grid-{lens,current,depth}.mp4.
- **Storyboard v1 change (replaced 11 Dec 2026).** In at 0:23.55 (camera whips 0:21-0:23.5), tag on her left riding with her (face-tracked), out 0:28.25. Test: boards/storyboard_v1/anim/MG01_nametag_v1.mp4.

### MG02 · "tools for superintelligence" · 0:32.8 → 0:35.3 · OPTIONAL, default off
- **Line.** "Now, getting there means inventing new tools designed for superintelligence." (0:30.0 to 0:35.2)
- **Client.** Resolved comment: "[maybe] emphasise tools for superintelligence" (Priyanka).
- **Why off.** It comes 2 s before MG03, which the doc asks for directly. Two callouts back to back weakens both. If it's wanted, it uses the MG03 treatment on "tools" (0:32.8).

### MG03 · "Scaling formal methods for silicon design" · 0:37.4 → 0:41.2 · left · callout
- **NEW BASE (11 Dec 2026).** Same LOCKED animation re-timed onto the new base: boards/storyboard_v1/mg03/MG03_newbase_v1.mp4, 19.407 s to 24.245 s (116 frames, 1920x1080, proxy audio), fresh cut-outs, layout checked (nothing over her face). Old-base video kept.
- **Line.** "And the first thing we've cracked is scaling formal methods for silicon design." (0:35.5 to 0:40.6)
- **Client.** "emphasise this some how" (Priyanka).
- **Where.** At 0:36 she is left of centre, by 0:38 she turns and walks right, and at 0:40 the camera passes a plant. So the box is pinned to the wall on frame left and slides with the pan, not tied to her.
- **Build.** Words arrive one per spoken word inside crop-mark corners (M04): SCALING 0:37.6, FORMAL 0:38.2, METHODS 0:39.0, FOR SILICON DESIGN 0:39.4 to 0:40.2. Modern Era Light, the newest word in green (#0A7A53) for 7 f, then ink. (replaced 11 Dec 2026)
- **Out.** 0:41.2, before the off-camera question (0:41.4). Hard cut. (replaced 11 Dec 2026)
- **LOCKED 11 Dec 2026 (v3).** Idea B, behind her in 3D, then out to the right. 0:37.25 a dot morphs into a big green 3D gate behind her head (she is cut out and stays in front). 0:38.1 to 0:39.05 pull-out 5x to 1x to a block of 7x5 gates, still behind her. 0:38.9 to 0:39.5 the plane glides right and turns to a 3D top-down view. 0:39.25 to 0:39.95 gates morph into the chip's blocks, blocks rise. 0:40.22 chip base and pins land on "design". Out 0:41.05 to 0:41.25. Her words build on the right, site-exact grid on the right. Green from birth, no dark fills, blur paired with every morph. Video `boards/storyboard_v1/mg03/MG03_B_behind3d_v3.mp4`, source `boards/storyboard_v1/src/mg03d.html`.

### MG04 · Verification takes most of the time · 0:47.6 → 0:54.4 · left · panel
- **Line.** "…while companies spend more time verifying a chip than actually designing it." (0:47.3 to 0:52.3)
- **Client.** "70% of time spent in chip design is on verification" (Priyanka).
- **Where.** Left. At 0:50 she drifts to left of centre, with her face at about 40% of the width. The 576 px panel stays clear, but it's tight: check on the storyboard frame.
- **Build.** 0:47.6 panel tiles in. 0:47.8 ("companies") one long hairline bar draws left to right: CHIP PROJECT TIME. 0:49.7 ("verifying") the VERIFICATION segment fills in ink from the left while an odometer rolls 0 → 70%, landing on "verifying". 0:51.9 ("designing") the remaining 30% gets the label DESIGN in grey (inactive).
- **Out.** 0:54.4 (after "this problem"). Tiles off.
- **Source.** Wilson Research Group via SemiWiki (Marvell deck slide 2). Kept in the docs, not on screen (no footnotes).
- **OPEN.** 70% or "60 to 70%" (Q8). She doesn't say a number, so this one is the client's own ask.
- **LOCKED 11 Dec 2026 (iceberg zoom v2).** Replaces the bar above. Right side, partly behind her (her cut-out in front, cut at her own right edge so people and chairs behind her stay behind it). 0:47.6 water pours down from a waterline. 0:48.8 the green hidden mass unfolds. 0:49.1 ("time") camera pushes in to 1.6x on the mass; 0:49.6 ("verifying") 70% rolls in inside it, "verification" under it. 0:51.3 camera tilts up; only now the white tip rises (0:51.4); 0:51.8 ("designing") 30% rolls in, "design", sheen across the tip. 0:52.4 camera pulls out to the whole iceberg, holds. 0:53.9 to 0:54.7 everything blurs out, before "we're". SaaS-style blur entrances, rolling-reel numbers, no pops. Video `boards/storyboard_v1/mg04/MG04_iceberg_zoom_v2.mp4`, source `boards/storyboard_v1/src/mg04zoom2.html`, cut-out `boards/storyboard_v1/mg04/anim/clean_matte2.py`.
- **NEW BASE 11 Dec 2026 (v3 = v2 rebuilt).** Same animation on the final video: new window 0:29.61 → 0:37.31 (push on "time" 0:31.71, 70% 0:32.21, tilt 0:33.91, 30% 0:34.45, pull out 0:35.01, out by 0:37.31). New frames from the proxy, her cut-out remade (`mg04/anim_v2/`). Layout unchanged: she is 15% bigger, the iceberg sits more behind her shoulder, never on her face. Video `boards/storyboard_v1/mg04/MG04_iceberg_zoom_v3_newbase.mp4`, source `boards/storyboard_v1/src/mg04zoom3.html`.

### MG05 · Simulation misses the bug · 1:01.5 → 1:13.2 · left · panel (canvas "simulation vs formal")
- **NEW BASE (11 Dec 2026).** Same LOCKED animation re-timed onto the new base: boards/storyboard_v1/mg05/MG05_newbase_v1.mp4, 45.007 s to 56.227 s (269 frames, 1920x1080, proxy audio), fresh cut-outs, layout checked (nothing over her face). Old-base video kept.
- **Line.** "For functional correctness, mostly simulation, big teams write a bunch of test cases. But if nobody wrote the vector that hits the bug, you will never discover the bug until it's a little too late." (0:59.4 to 1:13.0)
- **Client.** "something visually" (Priyanka). Resolved: Nick Jones on constrained random tests, millions a day on hundreds of thousands of cores. Doc drawing 4 (left half: SIMULATION · SAMPLED, blue dots).
- **Where.** Left. She is centre-right most of this. At 1:06 she steps left of centre (face at about 42%). Panel holds.
- **Build.**
  1. 1:01.5 panel tiles in; a 12 × 12 field of grey dots fades in row by row (14 f). Label SIMULATION decrypts top left, landing on "simulation" (1:03.2).
  2. 1:04.2 to 1:06.3 ("big teams write a bunch of test cases"): blue dots (#2F6BB0) light one at a time at random, every 2 to 3 f, about 20 in all.
  3. 1:08.6 ("vector"): one blue path tries toward the lower right and stops one dot short.
  4. 1:09.8 ("bug"): that unreached dot shows a faint red ring (#B9472F) that pulses (glow ring, 62 f loop). It's there, but never lit.
  5. 1:10.4 to 1:13.0: more blue dots light around it and none land on it.
- **Out.** None. The panel stays through the off-camera "What's a better way?" and becomes MG06. Blue dots dim to grey at 1:13.2.
- **11 Dec 2026 PROPOSED (three animated options, replace the panel above once one is picked).** 1 the test field, 2 flashlights, 3 the branch nobody took; all on the left, 1:02.6 to 1:13.25, behind her when she drifts over. Videos `boards/storyboard_v1/mg05/`, source `boards/storyboard_v1/src/mg05.html`. Note: out at 1:13.25, so the old "becomes MG06" hand-off is OPEN. (replaced 11 Dec 2026)
- **LOCKED 11 Dec 2026 (v2).** Option 1, the test field, left, 1:02.6 to 1:13.25, with a camera push in at 1:08.4 that settles on the bug and eases back before the out. Source `boards/storyboard_v1/src/mg05b.html`, video `boards/storyboard_v1/mg05/MG05_option1_testfield_v2_zoom.mp4`.

### MG06 · Formal checks every input · 1:17.0 → 1:34.8 · left · panel (same canvas)
- **NEW BASE (11 Dec 2026).** Same LOCKED animation re-timed onto the new base: boards/storyboard_v1/mg06/MG06_newbase_v1.mp4, 59.207 s to 77.809 s (446 frames, 1920x1080, proxy audio), fresh cut-outs, layout checked (nothing over her face). Old-base video kept.
- **Line.** "In theory, formal methods, this is the same technique used to prove AI math problems. What formal gives is a mathematical proof that a property holds for every possible input or gets you the stimulus that shows the exact bug." (1:17.1 to 1:34.2)
- **Client.** "Formal v simulation" / "Visual below". On the better visual: "all of green lines happen then red is then shown" (Priyanka). **Order LOCKED by this comment: all green first, then red.**
- **Where.** Left. She is centre or centre-right throughout (face 35 to 60%).
- **Build.**
  1. 1:17.9 ("formal methods") label SIMULATION re-scrambles into FORMAL.
  2. 1:21.2 to 1:22.5 ("prove AI math problems"): nothing new. Let her talk.
  3. 1:25.4 ("mathematical proof"): the grid's bulge point moves to the panel's centre.
  4. 1:28.8 to 1:29.8 ("every possible input"): every dot turns green (#0A7A53) in a wave from the top left, 24 f, finishing on "input". Includes the bug's dot area, which stays dark.
  5. 1:31.1 to 1:33.9 ("gets you the stimulus that shows the exact bug"): a red path draws from the top left to the bug dot. On "exact bug" (1:33.9) the dot fills red and its ring brightens.
- **Option B for the storyboard.** Doc drawing 5 (the circle: few paths vs radial every-state, with a red path), in the same order. Pick: A, the dot grid, because it continues MG05 on the same canvas.
- **Out.** 1:34.8, tiles off. The off-camera question "So why isn't everyone using formal?" follows (not audible in the transcript, 1:35 to 1:43).

- **11 Dec 2026 PROPOSED storyboard, four options (stills).** A every tile (the MG05 floor goes green, then the red path; pick), B every state (cone), C proof or bug (proof card, then the waveform), D lights on (chip). Sheet `boards/storyboard_v1/mg06/MG06_four_options_v1.jpg`.
- **11 Dec 2026 PROPOSED animated D (lights on), chip tracked to her motion:** `boards/storyboard_v1/mg06/MG06_D_lightson_tracked_v1.mp4`.
- **11 Dec 2026 PROPOSED animated F (one of two answers), tracked to her:** `boards/storyboard_v1/mg06/MG06_F_twoanswers_tracked_v1.mp4`.
- **LOCKED 11 Dec 2026 (F v2).** One of two answers, tracked to her on a soft spring; lines letter by letter, emphasis on "a mathematical proof", camera push with a canvas drift. `boards/storyboard_v1/mg06/MG06_F_v2_letters_camera_smooth.mp4`, source `boards/storyboard_v1/src/mg67.html` (?m=6&o=G).
### MG07 · Formal doesn't scale · 1:45.0 → 1:51.4 · right · panel
- **NEW BASE (11 Dec 2026).** Same LOCKED animation re-timed onto the new base: boards/storyboard_v1/mg07/MG07_newbase_v1.mp4, 87.207 s to 94.214 s (168 frames, 1920x1080, proxy audio), fresh cut-outs, layout checked (nothing over her face). Old-base video kept. (replaced 11 Dec 2026)
- **NEW BASE v2 (11 Dec 2026).** boards/storyboard_v1/mg07/MG07_newbase_v2.mp4, same timing (87.207 s, 168 frames). The right-side shade is 2.05x (was 1.6x) because the new base is graded brighter; at 1.6x the cube was washed out on the cream wall. The green haze over her chest around 2.6 s and 4-5 s is a lens flare in the footage, not a graphic layer.
- **Line.** "Because traditional formal doesn't scale to large designs." (1:43.9 to 1:46.3), then a pause to 1:51.7.
- **Client.** "use Formal doesnt scale:", "show the growth - one becomes 2 - 2 becomes 4......", "text not needed" (Priyanka). Doc drawing 2.
- **Where.** **Right.** She is centre-right at 1:44, then left of centre at 1:46 to 1:48 as she comes through the door. Right is free from 1:45.
- **Build.** 1:45.0 panel tiles in with a small hairline CHIP box on its left edge. Branches double on her words: 1 → 2 on "scale" (1:45.6), 4 on "large" (1:46.1), 8 on "designs" (1:46.3). Then 16, 32, 64 every 6 f while she pauses. The lines get thinner and run off the panel's right edge. Doubling counts 1, 2, 4, 8, 16 … in Space Mono along the bottom axis as in the drawing. No other words.
- **Out.** 1:51.4, before "This is literally the problem…" (1:51.7), when she's back to centre-right.
- **Dropped.** "more states than atoms in the universe" ("text not needed"), and it isn't spoken.

- **11 Dec 2026 PROPOSED storyboard, four options (stills).** A the doubling tree (pick), B field outgrows proof, C cell division, D pull out. Sheet `boards/storyboard_v1/mg07/MG07_four_options_v1.jpg`.
- **11 Dec 2026 PROPOSED animated A and C:** `boards/storyboard_v1/mg07/MG07_A_doublingtree_v1.mp4`, `MG07_C_celldivision_v1.mp4`.
- **LOCKED 11 Dec 2026 (C v2).** Cell division: one green cube splits on "scale", "large", "designs", then every 3 f to 512 by 1:47.06; the camera pulls back and turns; the first cube stays green; darker right side; open lattice. Video `boards/storyboard_v1/mg07/MG07_C_celldivision_v2_faster_darker.mp4`. (replaced 11 Dec 2026)
- **LOCKED 11 Dec 2026 (B v3, final; Akshit: no more MG07 updates).** The B growing tree with no white background, on the right side of her: CL scrim + site grid on the right, gate born from a dot, doubling with the camera pulling back and panning, signal pulses, old levels blur out, all out through blur at 1:33.5. No mask. Video `boards/storyboard_v1/mg07/MG07_B_gridcutaway_v3.mp4` (new base 87.004-94.218, proxy frames 2086-2258). Source `src/mg07b3.html`. B v1 (white cutaway) and v2 (white then right side) kept.
### MG08 · bitlevel · 1:56.3 → 2:03.5 · left · panel · SIGNATURE
- **NEW BASE (11 Dec 2026).** Same LOCKED animation re-timed onto the new base: boards/storyboard_v1/mg08/MG08_newbase_v1.mp4, 98.507 s to 106.640 s (195 frames, 1920x1080, proxy audio), fresh cut-outs, layout checked (nothing over her face). Old-base video kept.
- **Line.** "…and we've built bitlevel. Bitlevel is a formal powered verification suite." (1:55.4 to 2:01.6)
- **Client.** "full on emphasis" (Priyanka).
- **Where.** Left. She is centre-right from 1:52 to 2:02 in the courtyard.
- **Build.**
  1. 1:56.3 the panel tiles in from the middle out, faster than usual (all cells in 10 f), with the grid's bulge point in the centre.
  2. 1:56.75 ("bitlevel"): the word **bitlevel** decrypts in at display size (ABC Oracle Light), landing whole on the word. The grid pulses once outward from it (bulge 1.5× for 12 f, then settles).
  3. 1:59.4 to 2:01.6 ("formal powered verification suite"): FORMAL-POWERED VERIFICATION SUITE decrypts under it in Space Mono, word by word on her words.
- **Option B.** Motes condense into the word (M13, the site's drifting dots). Tested on the storyboard against A.
- **Out.** 2:03.5, tiles off, before the off-camera question.

- **11 Dec 2026.** The green dot after "bitlevel" is removed (Akshit: looks like AI slop). RULE: no trailing dot or ornament after the word. Four PROPOSED storyboard options (clean, bits resolve, behind her, tiles flip): `boards/storyboard_v1/mg08/MG08_four_options_v1.jpg`.
- **11 Dec 2026 PROPOSED animated C + B:** the word is born as green bits on a 3D plane behind her, resolves on "bitlevel", glides left on "Bitlevel", the line under it resolves word by word. `boards/storyboard_v1/mg08/MG08_CB_behindher_bits_v1.mp4`.
- **LOCKED 11 Dec 2026 (C + B).** `boards/storyboard_v1/mg08/MG08_CB_behindher_bits_v1.mp4`, source `boards/storyboard_v1/src/mg67.html` (?m=8&o=X).
### MG09 · Three ways · 2:08.6 → 2:12.6 · left · panel (canvas "three ways")
- **Line.** "So current formal techniques break on AI chips in three very specific ways. The first one is depth." (2:05.9 to 2:11.7)
- **Where.** Left. At 2:10 and 2:12 she walks away left of centre with her back to camera; centre-right from 2:14.
- **Build.** 2:08.6 ("three") panel tiles in with three numbered rows, 01 / 02 / 03, titles empty. 2:11.7 ("depth") row 01 decrypts DEPTH and goes ink. The other rows stay as grey numbers.
- **Hinge.** This list comes back at the start of MG11 and MG12, with its row going active as she says it. Each time, the camera travels down from the list into that item's diagram (M03).

### MG10 · Depth · 2:11.7 → 2:32.4 · left · panel
- **Line.** "Bounded formal techniques end up hitting a wall at too shallow depths, while simulation is just not [thorough]. Now, bitlevel has a hybrid simulation formal to find deep, subtle bugs that both traditional simulations and formal leave behind." (2:12.8 to 2:32.1)
- **Client.** "Depth image below". On drawing 10: "Line drawn, and then block at 30 is shown, and then the squiggly line is shown with a bug and X." On drawing 3: "dots are there first / blue lines / then the black line should then reach a place which becomes the red dot / the entire region before the line lights up" (Priyanka). Resolved: "exploring deep states" (Erfan). **Both build orders are LOCKED as written.**
- **Option A, drawing 10 (pick).** Reads at panel size, and "wall" is in her words.
  1. 2:12.4 camera travels down from the list. A horizontal axis draws left to right (12 f) with ticks 0 / 30 / 3,000 and CLOCK CYCLES →.
  2. 2:16.6 ("wall"): a solid ink block rises at 30, labelled BOUNDED FORMAL (she says "bounded formal" at 2:12.8).
  3. 2:18.2 to 2:20.5 ("simulation is just not…"): a blue wavy line starts under the axis, wanders, and doesn't reach far.
  4. 2:21.9 to 2:24.3 ("bitlevel has a hybrid simulation formal"): a second wavy line in green moves fast to the right under the axis, then curls up (the solver steering it).
  5. 2:25.9 to 2:27.0 ("deep, subtle bugs"): it meets the axis at 3,000, and a red X lands on "bugs" (2:27.0) with a glow ring.
  6. 2:31.9 ("leave behind"): the wall and blue line drop to grey.
- **Option B, drawing 3.** Dot field; blue sim lines fan out and die young; a black line runs on to a red dot; the region before the line lights green. Order exactly as in the comment.
- **Side problem.** She is centre-right until 2:24, then left of centre at 2:26 (doorway) and turning away until 2:32. The payoff at 2:26 to 2:27 is when she's closest to the panel. Choices for the storyboard: A) keep left, since her face stays at about 40% and the 576 px panel clears it; B) on "bitlevel" (2:21.9), tile-flip the panel to the right for the solution half. Pick: A, if the storyboard frame at 2:26 shows clearance.
- **Out.** 2:32.4, camera travels back up to the list.

- **LOCKED 11 Dec 2026 (A, depth axis).** On the new base. Video `boards/storyboard_v1/mg10/MG10_A_depthaxis_v1.mp4`, source `boards/storyboard_v1/src/mg1011.html` (?m=10&o=A). Options B/C/D storyboarded in `mg10/MG10_four_options_v1.jpg`; C video kept.
### MG11 · Computational datapaths · 2:32.9 → 2:50.2 · left · panel
- **Line.** "The second one is computational data path. Traditional solvers choke on arithmetic heavy data paths. Now, bitlevel proves these properties in lean about the actual RTL in the standard specification language that engineers already use." (2:32.9 to 2:50.0)
- **Client.** "use Comp DP:", "show this -> f(x, y) equation style", "shout out to leo and lean fro", "say this in the text" (Priyanka). Doc drawing 1 (systolic array).
- **Where.** Left. She is centre or centre-left with the whiteboard on the right (2:34 to 2:50). At 2:42 her body reaches about 35%; check that frame.
- **Build.**
  1. 2:33.0 ("second"): list row 02 decrypts DATAPATHS and goes active. Camera travels down.
  2. 2:34.2 ("computational data path"): the systolic array redrawn in hairlines, 4 × 4 cells, with WEIGHTS feeding down and ACTIVATIONS feeding in from the left. Cells pop in on a diagonal wave (2 f stagger).
  3. 2:36.9 ("choke"): the data flow in the cells stalls and the cells flicker red once (4 f).
  4. 2:40.8 ("bitlevel proves"): f(x, y) = … writes over the array in Space Mono, one term per beat, and each cell it covers fills green.
  5. 2:43.9 ("lean"): label PROVED IN LEAN, plus the credit line (wording OPEN Q9). Default: "with thanks to Leo de Moura and the Lean FRO", at 28 px minimum, so it isn't a footnote.
  6. 2:45.7 ("RTL"): label ON THE ACTUAL RTL.
- **Out.** 2:50.2, camera back up to the list.
- **Not on screen.** "sub-agents" (she doesn't say it).

- **LOCKED 11 Dec 2026 (C, RTL and Lean side by side).** On the new base. Video `boards/storyboard_v1/mg11/MG11_C_rtl_lean_v1.mp4`, source `boards/storyboard_v1/src/mg1011.html` (?m=11&o=C). Credit wording still OPEN Q9. A video kept.
### MG12 · Liveness · 2:52.0 → 3:17.6 · left, then right · panel
- **Line.** "And then the third one is liveness. This has been one of the most notorious problems to solve in formal. What safety proves is nothing bad ever happens. What liveness proves is something good will eventually happen. So this helps you solve problems like deadlocks, livelocks, starvation. Now, bitlevel scales liveness as well as it can scale safety." (2:50.3 to 3:17.4)
- **Client.** Resolved: "need visuals", "liveness properties. would sth good eventually happen" (Erfan). No drawing in the doc yet. This one is ours to design.
- **Where.** List row 03 on the left (she is centre to centre-right from 2:50 to 2:56). **Diagram on the right** from 2:57.9: she moves left at 2:58, walks out of the front door at 3:08, and is at left or centre outside until 3:16.
- **Build.**
  1. 2:52.5 ("liveness"): list row 03 decrypts LIVENESS. 2:55.5 the list tiles off.
  2. 2:57.9 ("What safety proves") panel tiles in **on the right**. A small state loop: four state dots in a ring, one red dot outside it. SAFETY label. On "nothing bad ever happens" (2:59.4 to 3:00.4) the path circles and never touches red.
  3. 3:01.1 ("What liveness proves"): a second loop below it with a green dot at its exit. LIVENESS label. On "eventually happen" (3:04.6 to 3:05.2) the path leaves the loop and reaches green, which fills.
  4. 3:09.4 / 3:10.9 / 3:11.9: three line-icon rows land on her words (M21): DEADLOCK (two arrows head to head), LIVELOCK (a loop that never exits), STARVATION (a queue where one item never moves).
  5. 3:14.8 ("scales liveness as well as it can scale safety"): SAFETY and LIVENESS labels both go green together on "safety" (3:17.4).
- **Out.** 3:17.6. A pause follows (off-camera "So is bitlevel a research project?").
- **11 Dec 2026, storyboard options (PROPOSED).** New base 2:40.5 to 3:00.2. MG12a A two loops / B runs through time / C 3D floor partly behind her / D always and eventually. MG12b A spine list / B one shape morphs / C network-on-chip mesh / D kinetic words. Both on the right (she stays centre; the right edge is free throughout), one canvas. Boards `boards/storyboard_v1/mg12/MG12a_four_options_v1.jpg`, `MG12b_four_options_v1.jpg`. Waiting on Akshit's picks.
- **11 Dec 2026, animated tests (PROPOSED).** `boards/storyboard_v1/mg12/MG12a_A_twoloops_v1.mp4`, `MG12a_C_floor3d_v1.mp4`, `MG12b_C_chipmesh_v1.mp4` (source `src/mg12anim.html`).
- **LOCKED 11 Dec 2026: MG12a option C (floor) and MG12b option C (chip mesh), rebuilt as v2:** no text tags, only the word "Liveness" for about a second; the block system rises behind her (cut-out on top, like MG03 v3), then glides right. (replaced 11 Dec 2026)
- **LOCKED 11 Dec 2026: MG12a = option C v1 as rendered** (`boards/storyboard_v1/mg12/MG12a_C_floor3d_v1.mp4`). **MG12b = option C v2 (PROPOSED, replaced 11 Dec 2026 by LOCKED: Akshit "Lock it"):** no text tags, only the word "Liveness" for about a second; the chip-mesh blocks rise behind her (cut-out on top), then glide right. Storyboard stills now, video in the final render.

### MG13 · In production · 3:23.6 → 3:33.6 · left · panel
- **Line.** "Bitlevel is being used in production designs right now at top semiconductor companies. We're talking GPUs, CPUs, networking silicon, custom silicon, even hyperscalers." (3:21.4 to 3:33.1)
- **Client.** "highlight" (Priyanka). Resolved: "add ASICs", "bring it up front?" (Erfan).
- **Where.** Left. She is centre to centre-right until 3:28, then left of centre from 3:30 to 3:34 (face about 40%). Tight; check that frame.
- **Build.** 3:23.6 ("production") panel tiles in with IN PRODUCTION in Space Mono. Then a vertical list (M14), one row per word, each going ink on its word while earlier rows dim to grey: GPUs 3:28.9, CPUs 3:29.7, NETWORKING SILICON 3:30.6, CUSTOM SILICON 3:31.5, HYPERSCALERS 3:32.6. On "hyperscalers" all five go ink together.
- **Out.** 3:33.6, before the off-camera question.
- **Not on screen.** ASICs (not said). Order follows her.

### MG14 · Ten bugs, one ECO · 3:38.2 → 3:43.3 · left · panel (canvas "results")
- **Line.** "Recently with a customer, we found 10 bugs on a sign-off design that needed an ECO." (3:36.5 to 3:42.9)
- **Client.** "pop up and explain" / "engineering change order" (Priyanka).
- **Where.** Left. She is centre to centre-right from 3:36 to 3:50.
- **Build.** 3:38.2 panel tiles in. 3:38.7 a hairline chip box with a SIGNED-OFF tick. 3:39.1 ("10 bugs"): 10 red dots land inside the chip one by one, 2 f apart, finishing on "bugs" (3:40.1). Odometer 0 → 10 beside them. 3:42.6 ("ECO"): a boxed ECO pops up and expands sideways into ENGINEERING CHANGE ORDER (decrypt, 14 f).
- **Out.** No exit: the camera travels to MG15 on the same canvas.
- **LOCKED 11 Dec 2026 (option D, oversized kinetic type, new base).** Video: boards/storyboard_v1/mg14/MG14_D_kinetic_lowres_v1.mp4 (low-res test; final render to come), source boards/storyboard_v1/src/mg14d.html. Right side (she is left of centre on the new base). On "10" (3:21.75) a giant "10" rises with blur; ten red dots land; on "bugs" (3:22.73) "bugs" stacks four times, fading. It leaves with blur before "ECO". On "ECO" (3:25.25) an outlined ECO lands and decodes letter by letter into Engineering / Change / Order (E, C, O green). No cut-out needed. This replaces the panel/results-canvas build above; MG14 no longer shares a canvas with MG15/MG16.

### MG15 · Months · 3:43.3 → 3:50.6 · left · panel (results canvas)
- **LOCKED 11 Dec 2026 (final).** B v2 without the green tick and "root-caused". Source `boards/storyboard_v1/src/mg15b2.html` (?m=15&f=1..180), new base 207.4-214.9. `boards/storyboard_v1/mg15/MG15_B_v2.mp4` is the review render and still shows "root-caused"; the final render renders the source. The lines below are older.
- **Line.** "In another one, we root-caused a post-silicon bug that the customers were debugging for months." (3:43.5 to 3:50.1)
- **Client.** Resolved: "maybe add more magnificent numbers" (Erfan).
- **Build.** 3:45.9 ("post-silicon bug"): one red dot. 3:47.8 ("customers"): a long grey timeline bar grows from it. 3:49.5 to 3:50.1 ("for months"): it lands with MONTHS under it.
- **OPEN Q6.** She doesn't say how long Voltai took. Default: show a short green tick at the start of the bar labelled VOLTAI, with no number. Alternative, if the client wants it: the deck's "4 DAYS vs 3 MONTHS, 30 ENGINEERS" (slide 8), but it would be on screen and not in her words.

### MG16 · A million cycles deep · 3:51.0 → 3:56.2 · left · panel (results canvas)
- **Line.** "On another design, I believe bitlevel found a bug at a million-cycle deep." (3:51.3 to 3:55.6)
- **Build.** The depth axis from MG10 comes back (a callback): 0 / 30 / 3,000. 3:54.2 ("bug"): the camera pulls out and the axis stretches. The 3,000 tick slides left and the odometer rolls to **1,000,000**, landing on "million" (3:55.1). A red X lands there.

### MG17 · Unbounded proofs · 3:56.2 → 4:02.0 · left · panel (results canvas)
- **LOCKED 11 Dec 2026 (v1).** `boards/storyboard_v1/mg17/MG17_v1.mp4`, new base 219.60-225.40 (proxy frames 5265-5404), right side. "unbounded" 219.99 / "proofs" 220.49 one line; green ∞ draws itself, lands on "proofs" with one echo, turns slowly, a light keeps running the loop; "never achieved before" 223.41-224.21; out 224.75. Source `src/mg1718.html?m=17`. The lines below are older.
- **Line.** "We've also gotten unbounded proofs that their formal teams had never achieved before." (3:56.4 to 4:01.6)
- **Build.** 3:57.4 ("unbounded"): the axis keeps growing and runs off the panel edge. ∞ lands in green on "proofs" (3:57.9).
- **Out.** 4:02.0, tiles off, before the off-camera question.

### MG18 · AI-generated silicon · 4:09.1 → 4:34.0 · OPTIONAL
- **LOCKED 11 Dec 2026 (v1), kept in the cut.** `boards/storyboard_v1/mg18/MG18_v1.mp4`, new base 231.69-248.60 (proxy frames 5555-5960), right side. "designing chips": one chip draws itself; "generation task": it splits into a queue of 12; "the bottleneck": a narrow gate, the queue jams; "sound mathematical proofs": the gate turns green, chips pass one by one turning green; pulse on "design."; out 247.9, before the TX hook at 256.55. Source `src/mg1718.html?m=18`. The lines below are older.
- **Line.** "AI is getting better at designing chips … the bottleneck is shifting to can we get scalable, sound mathematical proofs that can actually validate the generated design. We believe bitlevel is the first big step towards a future where we actually have AI-generated silicon." (4:09.1 to 4:33.7)
- **Client.** Resolved: "i think we can drop this" (Erfan). But it was filmed. **Only if this stays in the cut (Q10).**
- **Where.** Left until 4:16. From 4:18 she walks through the gate with her back to camera at left of centre, so the right is free.
- **Build (if kept).** A hairline chip box being drawn by itself on "designing chips" (4:10.1). On "bottleneck" (4:16.2) a narrow gate appears after it. On "sound mathematical proofs" (4:19.9 to 4:21.6) the gate turns green and the chip passes through. On "AI-generated silicon" (4:32.7) the passed chip fills green. Minimal; no words except PROOF on the gate.

### MG19 · The professors · 4:37.8 → 4:46.6 · left · panel (canvas "team")
- **Line.** "Voltai is a team of passionate people. We have professors who built the foundation of the industry like IC3, Murphi, symbolic model checking." (4:36.4 to 4:46.4)
- **Client.** "show something" (Priyanka). Team option 1 attached: paper cards (drawing 6, deck slide 12).
- **Where.** Left. The tennis court is wide and she is centre-right and getting smaller.
- **Build.** 4:37.8 ("team") panel tiles in. Three real paper title cards (white, hairline, green top rule as in drawing 6) slide up one per name and stack with a small offset:
  - 4:43.9 IC3: "SAT-Based Model Checking Without Unrolling", Aaron R. Bradley
  - 4:44.9 Murphi: the Murphi paper (David L. Dill). The doc's drawing shows "A Theory of Timed Automata" instead, so it needs a call: OPEN Q12.
  - 4:45.6 symbolic model checking: "Symbolic Model Checking: 10^20 States and Beyond", Burch, Clarke, McMillan, Dill, Hwang
- **Note.** Titles only, at 28 px minimum. No abstracts.

### MG20 · Stanford and olympiad medalists · 4:47.6 → 4:50.4 · left · panel (team canvas)
- **Line.** "We have researchers from Stanford, Olympiad medalists." (4:47.3 to 4:49.8)
- **Build.** The cards slide up and out of the top. STANFORD decrypts in on "Stanford" (4:48.6), OLYMPIAD MEDALISTS on "Olympiad" (4:49.4). Words only, no university logo unless the client provides one.
- **Out.** 4:50.4, tiles off.

### MG21 · End line · 4:52.8 → 4:56.4 · both sides · callout
- **Line.** "So if you're interested in solving hardware superintelligence, you know where to find us." (4:50.8 to 4:55.8)
- **Where.** She is small and centred on the court with open space both sides. This is the one moment the graphic can frame her.
- **Build.** M25 (boxed words split by a line): a vertical hairline sits on each side of her. HARDWARE slides out of the left line and SUPERINTELLIGENCE out of the right, masked, landing on "superintelligence" (4:53.6). On "find us" (4:55.6) voltai.com decrypts under the right box.
- **Out.** 4:56.4, the lines retract as the camera starts tilting to the sky.

### MG22 · Logo in the sky · 4:57.0 → 5:03.3 · sky · callout
- **Line.** None. The doc says "<voltai logo in the sky>". The camera tilts up from about 4:57 and holds on sky to about 5:01, then drops.
- **Where.** In the sky plate, tracked so it holds in the sky as the camera settles. She is out of frame, so this doesn't break "never full screen": it's a logo in the shot, not a panel over it. PROPOSED answer to Q11.
- **Build.** The mark draws in hairline (M26), crop-mark corners close in around it, and the wordmark resolves by decrypt. Holds to the end. Ink, or white on the grey sky: test both on the storyboard.
- **OPEN.** Logo files (Q5). The camera drops at 5:02: end the film before that, or let the logo ride off.

## 4. Open questions (with a default so the storyboard isn't blocked)
| # | Question | Default we'll storyboard with |
|-|-|-|
| Q1 | (name answered 11 Dec 2026: Priyanka Mathikshara) Her title for the name tag | Name + Voltai; title OPEN |
| Q2 | (answered 11 Dec 2026) Word-timed transcript | Done: `01_intake/TRANSCRIPT_v1.md`. Full-res file still needed for the build. |
| Q3 | Modern Era and ABC Oracle font files, or free stand-ins? | Storyboard in the closest free fonts, flagged |
| Q4 | The Omi video link | Callouts follow Jev M11 until we see Omi |
| Q5 | Voltai logo file, and a bitlevel mark if one exists | Wordmark from the deck (slide 13) as placeholder |
| Q6 | Post-silicon bug: she says "for months" and doesn't say Voltai's time. Show "4 days" from the deck? | No number, short green VOLTAI tick |
| Q7 | Ten bugs and an ECO vs deck slide 10's 17 findings: same customer? | Show her words only: 10 BUGS, ECO |
| Q8 | 70%, or 60 to 70%? | 70% (Wilson Research Group via SemiWiki) |
| Q9 | Exact Lean credit wording | "with thanks to Leo de Moura and the Lean FRO" |
| Q10 | Is the AI chip design part (4:09 to 4:34) in the cut? | Kept, MG18 storyboarded as optional | (replaced 11 Dec 2026)
| Q10 | Is the AI chip design part in the cut? | RESOLVED 11 Dec 2026: kept, MG18 LOCKED |
| Q11 | Logo in the sky a full-frame exception? | Not a panel: logo tracked into the sky plate |
| Q12 | For "Murphi", the Murphi paper or "A Theory of Timed Automata" (drawing 6)? | The Murphi paper, since she says Murphi |
| Q13 | Panel look: white card, frosted, or lines on footage? | White card with grid for diagrams; tested A/B/C on the storyboard |

## 5. What the storyboard will show
- One still per MG at its key word, on her real frame, with the thirds marked.
- A/B options where marked: panel look (Q13), MG06 grid vs circle, MG08 decrypt vs motes, MG10 drawing 10 vs drawing 3, MG10 side switch, MG22 ink vs white.
- Tight-side frames called out at full size: 0:50, 1:06, 2:26, 2:42, 3:30.
