# VOLTAI motion graphics: BREAKDOWN v1
Built 11 Dec 2026. Board: https://claude.ai/artifact/M5XxV56d95LMxbYzZmJEPZ (copy in boards/breakdown_v1/index.html)

Sources: WhatsApp brief, voltai.com light theme (read live 11 Dec 2026), reference film `refrence video for motion graphics on screen/Diogo_Almeida...mp4`, Google Doc "teleprompter with ink" (comments as of 10 Dec), PDF "Formal for shift left - Voltai sent to Marvell Nov 18".

Status key: LOCKED / PROPOSED / OPEN (see PLAYBOOK.md).

## 1. Brief (WhatsApp)
| What they said | Rule |
|-|-|
| Shot like 73 Questions, handheld, one take | LOCKED Never cut away from her. No full-screen B-roll, no full-screen graphic. |
| Graphics only to her left and right | LOCKED Graphics live in the free third of frame. Her face and body stay clear. |
| Diagrams with small animations, very minimal lines, at the times said | LOCKED Hairline diagrams that land on the spoken word. |
| Styled like the Jev video, but more minimal | LOCKED Borrow its moves and timing. Drop its pink worlds, dark scenes and density. |
| Tracked text like the Omi video, up for debate | OPEN Need the Omi link. Tracked callouts tested as a direction. |
| Grade it, fix levels, mix two Rode tracks | PROPOSED Logged for finishing. Not a motion task. |

Speaker is a woman ("her"). The reference film = "the Jev video". The Omi video is not in the folder yet.

## 2. Brand kit from voltai.com, light theme
`html[data-theme=light]`. All tokens read from the site stylesheet and computed styles.

### Colour
- #FFFFFF | bg-primary | Canvas, panels
- #F9F9F9 | bg-subtle (titanium-50) | Panel fill, floors
- #0C0C0C | text-primary (graphite-950) | Ink, lines, headlines
- #444444 | text-secondary | Body text
- #767676 | text-faint | Inactive, scramble chars
- #0F172038 | rule (22% ink) | Section rules, crosses
- #0A7A53 | figure-thread | Proof, Voltai, bitlevel
- #B9472F | figure-signal | The bug, the X
- #2F6BB0 | figure-idea | Simulation, sampled paths
- #2DA44E | figure-live | Live dot pulse
- #971C1C | accent-primary | Site accent, used sparingly
- #BACAD9 | quantum-mist-500 | Hero ice blue, atmosphere

Meaning code (PROPOSED, matches site figures, blog figures, Marvell deck and the doc's depth image): **green = proven / Voltai / bitlevel, red = bug, blue = simulation, grey = inactive.**

### Type
| ROLE | FONT | WEIGHT | SIZE AT 1440 / LINE / TRACKING | CASE |
|-|-|-|-|-|
| Display | ABC Oracle | 300 | 64 / 76 / -0.64px | Sentence |
| Headings, statements | Modern Era | 300 | 40 / 54 / -1.41px | Sentence |
| Body | Modern Era | 300 | 20 / 36 / +0.21px | Sentence |
| Section id, labels | Space Mono | 400 | 12 / 20 / +0.96px | CAPS, "01 // MISSION" |
| Footer links | Space Mono | 400 | 14 / 22 / +1.6px | CAPS |
| Buttons | Modern Era | 500 | 12 / +1.44px | CAPS, pill |

Modern Era (Displaay) and ABC Oracle (Dinamo) are paid. Space Mono is free (Google Fonts). Font files OPEN.

### Motion and finish tokens
| TOKEN | VALUE ON SITE | AT 25 FPS | USE IN VIDEO |
|-|-|-|-|
| ease-out-expo | cubic-bezier(.16,1,.3,1) |  | Every entrance and camera settle |
| ease-standard | cubic-bezier(.4,0,.2,1) |  | Small UI moves |
| duration fast / normal | 0.15 s / 0.3 s | 4 / 8 frames | Highlights, colour swaps |
| duration slow / reveal | 0.6 s / 0.8 s | 15 / 20 frames | Panel and diagram entrances |
| Reveal | fade + rise 24px, 0.8 s expo | 20 frames | Text lines |
| Decrypt text | chars scramble every 40 ms, resolve in order, at most 1.2 s, scrambled chars grey at 40% | up to 30 frames | Our native text-in, replacing the reference's typewriter |
| Drawing parts lift | 0.85 s, cubic-bezier(.3,1.35,.5,1) (slight overshoot) | 21 frames | Iso parts settling. Overshoot is optional |
| Drawing bob | 2.5 px up and down, 2.8 s loop | 70 frames | Always-alive idle |
| Glow ring | scale 0.8 to 1.65, fade, 2.6 s loop | 65 frames | Marking the bug or the proven point |
| Line weight | 0.45 to 1.25 px on screen, accents 2.5 to 3 px |  | Hairlines. Thicker only for the subject |
| Framing | 17px divider crosses on rules, 14px crop-mark corners |  | Shared with the reference film |
| Radius | 0 everywhere, pills only on buttons |  | Square boxes |

### Visual language seen on the site
- Hairline isometric line drawings (PCB, chips, wafer stack), stroke 0.45px, no fill, on an iso dotted/lined floor with a radial vignette.
- Blog `v-drawing` figures: parts lift into place (0.85s, slight overshoot), bob 2.5px on a 2.8s loop, glow rings pulse on the subject (2.6s), subject fills in figure green after 0.8s.
- Section ids in Space Mono caps: `01 // MISSION`. Corner crop marks around figures. 17px divider crosses where rules meet the page margins. Vertical page-margin rules.
- Motes: soft glowing dots drifting (hero, solution, careers). ASCII-rendered chip on careers.
- Decrypt text: characters scramble (A-Z 0-9 symbols, grey 40%) and resolve left to right, 40ms tick, ≤1.2s; hover re-scrambles.
- Hero: "Turning Weights Into Electrons", ABC Oracle light 64px over an icy snowfield with a glowing chip.
- Copy lines worth knowing: "Voltai is an AI company building agents that design hardware." "Human expertise has become the bottleneck." "Bridging atoms and logic." "Whoever leads in this technology leads in all that follows."

## 3. Grid background (signature). Full spec in GRID_BACKGROUND_SPEC.md
- **COLUMNS**: 22 across the content width (9 on mobile)
- **CELL AT 1920**: ≈ 81 px (1440 site: 61 px)
- **BASE LINE**: 0.5 px, ink at 18% (11% mobile)
- **GLOW**: radial, r 280, ink 6% → 2% → 0
- **LIT SEGMENTS**: within 280, 0.8 px, extra ink up to 20%, falls off squared
- **VERTEX DOTS**: r 1.5 px within 168, ink up to 50%
- **BULGE**: within 220, push away from point by (1 − d/220)³ × 60 px
- **SPRING BACK**: 10% of the gap per frame
- **POINT FOLLOW**: lerp 8% per frame
- **SCALE FOR 1920 VIDEO**: ×1.33: radii 373 / 293 / 224, push 80 px
- **COLOUR**: black on light. White at the same alphas on dark

## 4. Reference film: every motion (M01–M27)
TypeSafe Jev launch, Diogo Almeida. 1920x1080, 24 fps, 2:56, 94 detected scene changes. Stills: boards/breakdown_v1/img/ref/mNN_1..3.jpg (start, middle, end).

Client liked (per Akshit 11 Dec): name tag (M01), grid-tile wipe at 7s (M02), camera moving across the canvas (M03), the white-canvas diagram (M05, his screenshot at 0:12), the node/line moves (M08), the 3D/iso field (M19), and the small animations in general.

### Global traits
- Two worlds. Talking-head footage and a white grid canvas. Graphics move between them with the grid-tile wipe.
- Hairline boxes, crop corners. 1px boxes with corner ticks frame words, tags and charts. The same device Voltai's site uses.
- On the word. Words appear one at a time, as spoken. Icons and logos pop on their noun.
- One accent. Pink #EA7AA3 marks the active thing or the typing cursor. Everything else is black, white or grey.
- Fast, no bounce. Expo ease-outs, 6 to 12 frame entrances, hard cuts out. Nothing overshoots on serious content.
- Canvas camera. The camera travels across one continuous canvas. It doesn't cut between diagrams.

### M01 · Name tag that builds itself · 1.0–7.0 s · TAKE · CLIENT LIKED
- What happens. A tiny box springs open wide. Logo, NAME in mono caps and a close ×. The second row typewrites with a pink block cursor. Extra rows grow down as a tree (CO-CREATED ↳ ChatGPT ↳ RLHF). A thin diagonal leader points at him. White 1px lines, corner ticks.
- For Voltai. Her name tag, on the side away from her face. Voltai mono labels, green cursor or decrypt text in place of pink. Tree rows for her credentials.

### M02 · Grid-tile wipe · 7.1–7.9 s and 22.0–22.8 s · ADAPT · CLIENT LIKED
- What happens. Frame breaks into the canvas grid's squares. Cells flip to white at random over about 18 frames, some showing offset footage. One element (RLHF, AGI?) survives and becomes the next scene's node.
- For Voltai. Never full frame (brief). Use it inside the side panel only: the panel arrives or changes by tiles flipping on Voltai's grid.

### M03 · Camera travel on the canvas · 8.3–11.7 s · ADAPT · CLIENT LIKED
- What happens. Continuous pan right to left with a slow push across an endless white grid. Elbow line with a rounded corner feeds a pink tag. Logos pop in one by one on each name.
- For Voltai. Inside the panel: a slow drift across the grid so diagrams connect instead of cutting. Our version of the 3D camera move they liked.

### M04 · Word-by-word caption in crop marks · 8–11 s, 23–26 s · ADAPT
- What happens. Sentence builds a word per spoken word, inside corner brackets. Icons replace or join words (💡 in post-training, a money bag in trillion-dollar).
- For Voltai. Only for key phrases, not full captions. Inline icon glyphs drawn in Voltai's line style.

### M05 · Process diagram on white · 12.3–15.5 s · TAKE · CLIENT LIKED
- What happens. Mono label INSTRUCTION types with a pink last char. Chevrons stack down (1, 2, 3). Human pill → dotted spinner → black Response pill. Caption Instruction Following lands under it.
- For Voltai. The model for In → Engine → Out (Spec and RTL → bitlevel → proof or exact inputs). Minimal, hairline, on the word.

### M06 · Rebuilt UI · 16.3–17.6 s · ADAPT
- What happens. A ChatGPT chat rebuilt flat in vector, bubbles appear, label Chat plus icon draws.
- For Voltai. Only if we show bitlevel's real UI. It must be rebuilt natively, not a screenshot.

### M07 · Kinetic headline over footage · 18.6–21.5 s · ADAPT
- What happens. Big white lines build word by word, bottom left. The newest word shows pink, then turns white. A small boxed tag (AGI?) joins the end.
- For Voltai. Keep it small and to her side. The newest word in green.

### M08 · Node, dot and line · 22.2–25.9 s · TAKE · CLIENT LIKED
- What happens. Tag carries over the tile wipe, an elbow line drops to a dot, and the sentence grows from the dot. Camera drifts on to an inverted black chip (But).
- For Voltai. Our connector grammar: box, elbow line, dot, text. Matches the deck's diagrams.

### M09 · Pink halftone world, stacked cards · 26.2–31.9 s · DROP
- What happens. Hard cut to pink with dark stipple spheres. Window cards pop in offset stacks (Why Not?), then three cards fan out with a tilt.
- For Voltai. Full-screen, off-palette and too loud for the brief. The stacked-card idea could return as paper cards for the team beat.

### M10 · Picker-wheel list · 32.2–36.5 s · DROP
- What happens. Black screen. Words on a curved drum roll upward. Active item white, others grey. White dot on an arc.
- For Voltai. Full-screen and dark. The active-white, inactive-grey idea carries into M14.

### M11 · Tracked callouts on the body · 37.3–39.5 s · ADAPT
- What happens. Bordered label boxes pinned to positions on him, joined by a leader line. Text types inside. A headline word pushes off.
- For Voltai. This is the Omi-style tracked text they're debating. Test it as a direction, kept away from her face.

### M12 · Lower-left headline on wide shot · 40–49 s · ADAPT
- What happens. Two lines of white type at the bottom left of a wide shot. The key word pink while typing.
- For Voltai. Same as M07, in her free third.

### M13 · Particles condense into type · 50.8–52.5 s · ADAPT
- What happens. Particle cloud tightens to a ring, becomes the O, letters assemble System One, and the subtitle types.
- For Voltai. Candidate for bitlevel full on emphasis, in the panel. Particles are like the site's motes.

### M14 · Highlighted vertical list · 52.7–56.6 s · TAKE
- What happens. New [icon] then a list: Architecture, Sampler, Training algorithm. The list scrolls. Active line black, the rest grey, and the icon swaps.
- For Voltai. Three ways formal breaks (Depth, Datapaths, Liveness), and the customer list (CPUs, GPUs …).

### M15 · Node graph on a dark floor · 57–60 s · ADAPT
- What happens. Centre word with boxed satellites on elbow lines. Perspective grid floor.
- For Voltai. Light version, for the team beat (IC3, Murphi, symbolic model checking).

### M16 · Split terminal race · 62–74 s · DROP
- What happens. Two dark terminals on pink. Commands type. One finishes at once, the other streams slowly.
- For Voltai. No product race in our script.

### M17 · Token grid fill and counter · 75–80 s · ADAPT
- What happens. A 36-cell dot matrix fills cell by cell with 20/36 COMPLETE, bulged like a lens. Later a pink matrix sits in radial spokes.
- For Voltai. Simulation coverage: cells lit one by one, and the bug cell never lights.

### M18 · Dot matrix beside the face · 91–94 s · TAKE
- What happens. White dot-matrix blob next to him, leader line to a label box. Sequential flips to Parallel.
- For Voltai. Exactly the brief's layout: small graphic plus label at her side.

### M19 · Isometric 3D bar field · 94.5–98.5 s · ADAPT · CLIENT LIKED
- What happens. Flat iso heat grid rises into grey 3D bars. A see-through threshold plane, camera push and turn, label with a leader dot.
- For Voltai. Voltai's own iso drawing language. Good for the state explosion or depth.

### M20 · Footage inset beside a chart · 100–102.6 s · DROP
- What happens. Host in a picture inset, a bar chart beside him, the winning row boxed in white.
- For Voltai. Breaks the one-take rule.

### M21 · Icon list on footage · 103.4–105.6 s · TAKE
- What happens. Line icons plus words stack one per beat.
- For Voltai. Liveness: deadlock, livelock, starvation.

### M22 · Hub diagram that multiplies · 106–109.5 s · ADAPT
- What happens. Logo node in a bracket box, inputs and outputs wired in, lines multiply, then it morphs into an hourglass (Possibilities / Applications).
- For Voltai. bitlevel in the middle, agents and engines around it (deck slide 4).

### M23 · Number slams · 115–124 s · TAKE
- What happens. 94× with a stopwatch glyph and speed lines. 99x rolls to 100x behind him with a Cheaper box. $39 rolls to $42 per billion with an equals sign in a circle.
- For Voltai. 1,000,000 cycles deep, 70%, 3 months versus 4 days. Odometer lands on the spoken word.

### M24 · Data tables and scatter · 125–133 s · ADAPT
- What happens. Pink bar table, camera zooms into the winning row. Dark scatter plot with a boxed Jev point.
- For Voltai. Only real, sourced figures (deck slide 2's curve, slide 8's timeline).

### M25 · Boxed words split by a line · 140.5–143 s · TAKE
- What happens. Dotted grid, one vertical line, words in boxes slide out from behind it (masked).
- For Voltai. End line and CTA. Very Voltai.

### M26 · Logo end card · 139–147 s · ADAPT
- What happens. The mark draws and turns, crop-mark corners close in, the URL types.
- For Voltai. Logo in the sky is asked for. Logo files are still to come.

### M27 · Read-along disclaimer · 148–175 s · ADAPT
- What happens. Long paragraph. Words go from grey to black in reading order.
- For Voltai. The grey-to-black word fill suits any line she reads.

## 5. Script doc beats (teleprompter with ink)
Comments are quoted verbatim with author. Resolved comments kept for context.

| # | LINE | CLIENT NOTES (VERBATIM) | PROPOSED GRAPHIC |
|-|-|-|-|
| B01 | You: Hey! Welcome to Voltai. Come on in. / What's Voltai been up to? | None | Name tag (M01) on her free side. Name and title still to come. |
| B02 | We've been building towards hardware superintelligence. | None | None, or a small tracked phrase. |
| B03 | Getting there means inventing new tools designed for superintelligence. | Resolved: "[maybe] emphasise tools for superintelligence" (Priyanka) | Optional: green decrypt on tools. |
| B04 | First thing we cracked is scaling formal methods for silicon design. | "emphasise this some how" (Priyanka) | Tracked boxed phrase "Scaling formal methods", decrypt-in, crop corners. |
| B05 | Right now, the entire AI race is bottlenecked by chips. | None | None. |
| B06 | Companies spend more time verifying a chip than designing it. | "70% of time spent in chip design is on verification" (Priyanka) | Design / Verification bar fills to 70%, odometer lands on the word. Source: Wilson Research Group via SemiWiki (deck slide 2). |
| B07 | Personally, if we don't solve this problem, we are literally stalling AI progress. | None | None. |
| B08 | For functional correctness, mostly simulation. Big teams write a bunch of test cases. But if nobody wrote the vector that hits the bug, you'd never discover the bug until it's too late. | "something visually" (Priyanka). Resolved: Nick Jones on constrained random tests, millions a day on hundreds of thousands of cores | Blue sampled dots light at random on a grid (M17). One red cell never lights. |
| B09 | What's a better way? In theory, formal methods, the same technique used to solve AI math problems. A mathematical proof that a property holds for every input. Or the exact stimulus that shows a bug. | "Formal v simulation", "Visual below". On the better visual: "all of green lines happen then red is then shown" (Priyanka) | Doc drawings 4 and 5: the same grid fills completely in green, then the red path to the bug draws. Order locked by the comment. |
| B10 | So why isn't everyone using formal? Because traditional formal doesn't scale to large designs. | "use Formal doesnt scale:", "show the growth - one becomes 2 - 2 becomes 4......", "text not needed" (Priyanka) | Branching tree from a chip box, each level doubles (1, 2, 4, 8, 16 …), no words. Optional fact: 266 flip-flops have more states than atoms in the universe. |
| B11 | This is the problem we've been obsessing over, and we built bitlevel. Bitlevel is a formal-powered verification suite. | "full on emphasis" (Priyanka) | Signature moment: grid tiles flip in the panel, bitlevel resolves by decrypt or particles (M13). |
| B12 | Current formal techniques break on AI chips in three very specific ways. | None | List of three (M14): 1 Depth, 2 Datapaths, 3 Liveness. Active line black, rest grey. |
| B13 | 1. Depth. Bounded formal hits a wall at too-shallow depths, while simulation is just not thorough. Bitlevel equips agents with hybrid simulation-formal to find the deep, subtle bugs both leave behind. | "Depth image below". On drawing 3: "dots are there first / blue lines / then the black line should then reach a place which becomes the red dot / the entire region before the line lights up". On drawing 10: "Line drawn, and then block at 30 is shown, and then the squiggly line is shown with a bug and X." (Priyanka). Resolved: "exploring deep states" (Erfan) | Two drawings with build orders already set. Pick one: the dot field (drawing 3), or the axis with a wall at 30 and the bug at 3,000 (drawing 10). |
| B14 | 2. Computational datapaths. Traditional solvers choke on arithmetic-heavy datapaths. With bitlevel, sub-agents prove the properties in Lean about the actual RTL, written in the standard specification language engineers already use. | "use Comp DP:", "show this -> f(x, y) equation style", "shout out to leo and lean fro", "say this in the text" (Priyanka) | Systolic array (drawing 1) redrawn in hairlines. Cells fill as f(x, y) resolves. Lean credit as on-screen text. |
| B15 | 3. Liveness. Safety properties prove nothing bad ever happens. Liveness properties prove something good eventually happens. Deadlocks, livelocks, starvation. In bitlevel liveness scales as well as safety does. | Resolved: "need visuals", "liveness properties. would sth good eventually happen" (Erfan) | No drawing yet. Proposed: a small state loop that never reaches red (safety) beside one that always reaches green (liveness), then icon list (M21). |
| B16 | It's actually used in production right now at top semiconductor companies designing CPUs, GPUs, networking, custom silicon and even hyperscalers. | "highlight" (Priyanka). Resolved: "add ASICs", "bring it up front?" (Erfan) | Word list that highlights each item as she says it. ASICs added? |
| B17 | Recently with a customer we found ten bugs on a signed-off design, which then needed an ECO. | "pop up and explain" / "engineering change order" (Priyanka) | Tracked box "ECO" expands to "Engineering Change Order". |
| B18 | In another one, we root-caused a post-silicon bug in a week which the customer's team tried debugging for months. | Resolved: "maybe add more magnificent numbers" (Erfan, with a list of facts) | Timeline drawn to scale (deck slide 8): 3 months of grey, then Voltai's few days in green. |
| B19 | On a design, bitlevel found a bug at a million cycles deep. | None | Odometer to 1,000,000, or reuse the depth axis. |
| B20 | We also got unbounded proofs that their internal formal teams hadn't achieved before. | None | Depth axis runs off frame, ∞ lands in green. |
| B21 | There's a lot of talk about AI doing chip design. AI is getting better… with bitlevel we're taking the first big step towards AI-generated silicon. | Resolved: "i think we can drop this" (Erfan) | Probably cut. Confirm. |
| B22 | Voltai is a team of passionate people. We have professors who built the foundations like IC3, Murphi, symbolic model checking. | "show something" (Priyanka). Team option 1 attached | Paper cards (drawing 6, deck slide 12) slide in as each method is named. |
| B23 | We have researchers from Stanford and olympiad medalists. | None | Wordmark list in grey, or the site's logo wall. |
| B24 | If you're interested in solving hardware superintelligence, you know where to find us. <voltai logo in the sky> | Logo link in comment (Priyanka) | End card (M25 boxed words, then M26 logo). Is the logo in the sky a full-frame exception? |

### Drawings attached to the doc (stills in boards/breakdown_v1/img/doc/)
- 1. Comp DP: hand-drawn systolic array (B14)
- 2. Formal doesn't scale: state explosion tree (B10)
- 3. Depth: dot field, blue sims, black solver path to red (B13)
- 4. Formal v simulation: sampled vs exhaustive (B09)
- 5. Better visual: same as deck slide 3 (B09)
- 6. Team option 1: paper cards (B22)
- 7. Other idea: labelled iso chip (Voltaire)
- 8. Other idea: today's tools vs Voltaire
- 9. Other idea: wafer stack (deck cover)
- 10. Depth sketch: wall at 30, bug at 3,000 (B13)

Links in the doc: better visual source https://drive.google.com/file/d/1oMZrLtZGP98_97a7kT94AKXIE4yoRD8d/view , logo https://drive.google.com/file/d/127KdbubyY9m0vogRQl5VwTluMhNkxkLF/view

Erfan's fact list (resolved comment, for number beats, each needs a source before render): Pentium bug once in ~9 billion divisions; 266 flip-flops > atoms in the universe; verification 60–70% of effort; first-time tape-out success 20% → 14% → 5%; one formal expert took 6 months to close one proof; bugs found a million cycles deep; >10 flaws on a signed-off production chip forcing an ECO; post-silicon bug root-caused in under a week after months.

## 6. Marvell deck (Formal for shift left, 18 Nov)
Use for facts and diagram logic, not as the look. Same palette as the site (warm off-white #F1F0ED-ish, green, red).

| SLIDE | WHAT WE TAKE | FOR BEAT |
|-|-|-|
| 2 · Shift left | Bug-discovery curves moving left. 70% of project time is verification (Wilson Research Group via SemiWiki). | B06 |
| 3 · Under the hood | Simulation's few paths vs bitlevel's every reachable state, plus In → Engine → Out. | B09, B11 |
| 4 · Open engines | LLM around a closed tool vs agents talking to open engines (invariants, proof cores, CEX traces). | B11, B14 |
| 5 · Complexity wall | Conventional formal stops at a red wall with an X. Voltai's line keeps going. | B10, B13 |
| 7–11 · Case studies | Timelines with real numbers: 30 engineers, 3 months, 4 days. 17 findings in 72 h on a 1.2T networking chip. 6 bugs, 1 root cause, one weekend. | B17–B20 |
| 12 · Team | McMillan (symbolic model checking, 1990), Bradley (IC3, 2011), Dill (timed automata, 1994). 54,048 citations, 269 publications. | B22 |
| 13 · Wordmark | The VOLTAI wordmark at full size. | B24 |

## 7. First rules (all PROPOSED)
1. Her one take is sacred. Graphics sit in the third of frame she isn't in, and nothing crosses her face.
2. White panel world from the light-theme site: #FFFFFF, ink #0C0C0C, hairlines from 0.5 to 1.25 px, square corners.
3. Colour carries meaning, never decoration: green is proven or Voltai, red is the bug, blue is simulation, grey is inactive.
4. Type: Modern Era Light for words, Space Mono caps for labels. On a 1920 frame no label goes below about 28 px.
5. Every entrance uses expo ease-out (cubic-bezier .16,1,.3,1), 8 to 20 frames. Exits are hard or 4-frame fades.
6. Text arrives by Voltai's decrypt scramble, not the reference's pink-cursor typewriter.
7. Crop-mark corners and 17 px crosses frame things. The reference and the site both do this.
8. The warped grid is the only background. It drifts on its own, and its bulge point follows whatever is being drawn.
9. Diagrams build in the order the client wrote down, and each part lands on its spoken word.
10. Every number on screen has a source. Mismatches between script and deck are flagged before render.

### Never list (start)
- Full-screen graphics, full-screen B-roll, picture-in-picture
- Pink halftone worlds and black scenes from the reference
- Flat screenshots. Product UI gets rebuilt
- Bounce or overshoot on serious diagrams
- Small text, corner chips, footnotes
- Invented or unsourced figures
- Repeated whooshes, overused risers

## 8. Open questions
1. Her name and title for the name tag.
2. Footage is in (5:03 walk-and-talk tour, office to tennis court, 23.976 fps preview). She moves left, centre and right, and the camera walks with her, so graphics must track to the scene and switch sides per beat. Can we get a word-timed transcript and the full-res file?
3. Modern Era and ABC Oracle: does Voltai have the font files, or do we pick free stand-ins?
4. The Omi video link for the tracked-text debate.
5. The Voltai logo (linked in the doc comment) and, if one exists, a bitlevel mark.
6. Bug fix speed: the script says "in a week" and "for months", the deck says 4 days and 3 months with 30 engineers. Which goes on screen?
7. Ten bugs and an ECO (script) or 17 findings across two blocks (deck slide 10): same customer or different ones?
8. Verification share: 70% (Priyanka, deck) or 60 to 70% (Erfan)?
9. "Shout out to leo and lean fro": should the on-screen credit read Leo de Moura and the Lean FRO? Please confirm the exact wording.
10. Is the AI chip design question (B21) cut, as Erfan suggested?
11. Is the end logo "in the sky" the one full-frame exception, and do drawings 7 to 9 (the Voltaire visuals) belong in this film?
