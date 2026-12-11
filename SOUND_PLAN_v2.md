# VOLTAI — Sound design plan v2 (12 Dec 2026)

Replaces SOUND_PLAN_v1.md (replaced 12 Dec 2026). Video: `boards/final/VOLTAI_full_proxy_v4.mp4`. Times are v4 timeline seconds.
Every sound and every cue is PROPOSED. Nothing goes into the video until Akshit approves the exact sound (RULE, 12 Dec 2026).
Source: ElevenLabs Sound Effects v3 on Akshit's account (blocked until the unpaid invoice is cleared; nothing generated, nothing spent).

## 1. What the research says (12 Dec 2026)
Sources read: TomsProject "Stop Ignoring Sound Design in SaaS Edits" (YouTube, full transcript); Sharp Motion "SaaS Animations + Sound design Masterclass" (YouTube, full transcript); Apple WWDC17 "Designing Sound" and WWDC18 "The Life of a Button"; Twenty Thousand Hertz "The Sound of Apple"; Violet Recording "How to design UI sounds"; Motion The Agency "Sound design examples"; Pixflow "Cinematic transition sounds"; HeroUI launch sound-design case study (Contra).

How SaaS sound designers actually work:
1. **Three layers, built in this order** (Sharp Motion):
   - **Movement**: whooshes on anything that moves on or off screen.
   - **Detail**: UI clicks, ticks, digit counters, glitch/typing textures, granular "pixel" fills on text, icons, lines.
   - **Emotion**: risers and hits only where the viewer should feel something.
2. **The peak of a whoosh lands on the key frame**: the moment the move completes, or where a shape reaches full size. It is not timed to the start. A longer move gets a longer whoosh. Reverse a whoosh if its direction feels wrong. (Sharp Motion, Pixflow)
3. **A riser peaks in the gap of a transition**, where neither shot is visible. (Sharp Motion)
4. **The "Apple-style edit" palette is soft pops, satisfying rattles, ticks and clicks**, with no foley and no ambience hum. (TomsProject)
5. **Use non-literal sounds.** A camera shutter or pen click works as a click. A book closing works as two objects meeting. Use bubbles in glass, or the last ring of a chime. (TomsProject)
6. **Tactile and organic beats hyper-digital.** Apple picks clean, natural, recorded sources (marimba, kalimba, glass) and strips crackle and noise. HeroUI mixed "mechanical, tonal and UI sounds" so it stayed warm, "not overly digital".
7. **Design a family, not single sounds.** Use the same timbre and the same key. Change only the pitch and the envelope per job. (Apple, Violet)
8. **Meaning lives in pitch direction.** Success is a rising consonant interval (a fifth or a major third). Error is a soft falling tone or a mild dissonance. Never harsh. (Violet, Apple)
9. **For a run of identical items, use one sound pitch-stepped up** ("bling, bling, bling"). (TomsProject)
10. **Short, quiet, trimmed:**
    - Clicks and ticks run 30-150 ms; chimes about 500 ms.
    - Trim to the first transient. Sync within about 10 ms.
    - "Better too soft than too loud": SFX sit around -18 to -24 dB on the meter under the voice.
    - High-pass at about 120 Hz. Low-pass harsh sounds at 3.5-5.5 kHz.
    - Fade the edges.
    - (TomsProject, Violet, Apple)
11. **Reverb tail for depth, only on hero moments.** (TomsProject)
12. **Restraint.** "When every animation has a whoosh, click, or impact, the audio quickly becomes distracting." Not every movement gets a sound. Exits mostly stay silent. (Motion The Agency, Apple)
13. **Warning on AI sound effects.** TomsProject found AI generators are trained mostly on foley (doors, handles, objects) and weak on abstract motion-graphic sounds. So the ElevenLabs prompts below describe **real physical sources** (glass, kalimba, felt mallet, mechanical counter, air). That is where the model is strongest, and it is also the Apple "tactile and organic" direction. **(replaced 12 Dec 2026: Akshit wants short prompts that name the style, e.g. "SaaS style UI click". The v2 prompts are in memory.md and sound/sfx_v2/takes.json.)**

## 2. Our rules (PROPOSED, from the research)
- R1: Three layers (Movement / Detail / Emotion). Every cue below says which.
- R2: Whoosh peak = the key frame (move ends or shape fully open). Exits are silent unless the exit is the key move.
- R3: One tonal family. Every pitched sound (tick, pop, confirm, bug, logo) comes from glass + kalimba, tuned to one root note (D, final key set at mix).
- R4: Success = two kalimba notes rising a fifth. Bug = two notes falling a semitone, soft. Same instrument both times.
- R5: Runs of items (MG13 list, MG18 chips, end names) = one sound, pitch-stepped up in post. No extra credits.
- R6: Deep hit + reverb tail only on the 5 hero numbers/words: 70%, bitlevel, "10", debugging, 1,000,000.
- R7: Levels: voice first. SFX -18 to -24 dB short-term. HPF 120 Hz. Low-pass anything harsh. Final mix about -16 LUFS, true peak under -4 dBFS, measured on the MP4.
- R8: No foley, no ambience bed.

## 3. The palette v2 (12 sounds, each labelled)

| ID | Layer | Name | ElevenLabs prompt (physical source) | Job |
|---|---|---|---|---|
| M1 | Movement | Air pass | Soft close-mic air swish, like a hand sweeping quickly past a microphone, smooth, no tone | small elements arriving, panels sliding |
| M2 | Movement | Long air sweep | Slow airy whoosh swelling then fading, gentle filtered wind pass, about 1.2 seconds | camera pushes, tilts, big glides |
| M3 | Movement | Grain swipe | Fast wide whoosh with a fine granular crackle tail, like sand thrown across paper, about one second | the 3 full-screen transitions |
| D1 | Detail | Glass tick | Single tiny glass marble tapped on a glass table, close-mic, very short and clean | text lines, labels, list items, chips passing |
| D2 | Detail | Soft pop | Soft round wooden pop, like a small cork gently pulled from a glass bottle, short and warm | cards, boxes, chips, names appearing |
| D3 | Detail | Glass grains | Fine glass beads trickling and settling onto a glass plate, delicate sparkle, about one second | bits resolving, decode, particles gathering |
| D4 | Detail | Counter wheels | Fast mechanical counter wheels spinning, tiny precise clicks, like winding a watch crown quickly | 70% count-up, odometer |
| E1 | Emotion | Soft riser | Soft reversed piano note and air swelling upward for two seconds, warm, no drums | MG07 tree doubling |
| E2 | Emotion | Felt hit | Deep soft felt-mallet hit on a large drum with a long airy tail, warm, not harsh | the 5 hero reveals |
| E3 | Emotion | Confirm | Two soft kalimba notes rising a perfect fifth, gentle and bright, close-mic | a proof passes, green state |
| E4 | Emotion | Bug | Two soft muted kalimba notes falling a semitone, gentle and slightly dull | bug, red, jam |
| E5 | Emotion | Logo | Soft kalimba chord with an airy shimmer swell, warm and resolved, about three seconds | VOLTAI logo |

Cost when the account is unblocked: about 100 credits per sound for 4 takes, so about 1,200 for all 12.

## 4. Cue list v2 (trimmed for restraint; peak times)

| # | Peak (s) | Graphic | Event | Sound |
|---|---|---|---|---|
| 1 | 2.42 | MG01 | tag line draws to her | D1 |
| 2 | 2.80 | MG01 | name tag lands | D2 |
| 3 | 11.30 | TX hook | full-screen grid x bits | M3 |
| 4 | 11.55 | TX hook | bits resolve to "superintelligence" | D3 |
| 5 | 21.65 | MG03 | gate tiles arrive on the right | M1 |
| 6 | 22.27 | MG03 | tiles gather | D3 |
| 7 | 23.27 | MG03 | chip formed | D2 |
| 8 | 32.07 | MG04 | push into the hidden 70% mass | M2 |
| 9 | 32.40-33.00 | MG04 | count to 70% | D4 |
| 10 | 33.00 | MG04 | "70% verification" | E2 (hero) |
| 11 | 34.24 | MG04 | tilt up to the tip | M2 |
| 12 | 35.41 | MG04 | "30% design" | D2 |
| 13 | 50.34 | MG05 | "Simulation" | D1 |
| 14 | 50.6 / 51.4 / 52.1 | MG05 | test cards land | D2 x3, pitch-stepped |
| 15 | 52.47 | MG05 | camera push into the field | M2 |
| 16 | 53.09 | MG05 | "the bug" | E4 |
| 17 | 59.23 | MG06 | answer card | D2 |
| 18 | 60.40 | TX formal | full-screen transition | M3 |
| 19 | 60.69 | TX formal | bits | D3 |
| 20 | 62.44 | MG06 | "Formal" + for-all box | D2 |
| 21 | 71.20 | MG06 | "property" line | D1 |
| 22 | 72.95 | MG06 | proof card goes green | E3 |
| 23 | 77.41 | MG06 | "the exact bug" | E4 |
| 24 | 88.30 | MG07 | gate born from a dot | D2 |
| 25 | 88.3 -> 90.70 | MG07 | tree doubles | E1 (peak 90.70) |
| 26 | 98.77 | MG08 | bits appear | D3 |
| 27 | 100.27 | MG08 | "bitlevel" | E2 (hero, reverb tail) |
| 28 | 104.48 | MG08 | subline | D1 |
| 29 | 111.86 | MG09 | giant "3" | D2 (pitched down) |
| 30 | 113.78 | MG10 | depth axis arrives | M1 |
| 31 | 120.00 | MG10 | "Depth" panels | D1 |
| 32 | 129.88 | MG10 | deep bug | E4 |
| 33 | 130.40 | MG10 | bug caught (green) | E3 |
| 34 | 139.81 | MG11 | Datapaths window | M1 |
| 35 | 144.94 / 145.56 | MG11 | RTL, Lean panels | D2 x2 |
| 36 | 145.90 / 146.35 | MG11 | lines link RTL to Lean | D1 x2 |
| 37 | 161.41 | MG12a | "Safety" | D1 |
| 38 | 162.33 | MG12a | 3D floor arrives | M1 |
| 39 | 164.12 | MG12a | red state | E4 |
| 40 | 166.21 | MG12a | liveness path green | E3 |
| 41 | 170.90 | MG12b | "Liveness" | D1 |
| 42 | 171.70 | MG12b | blocks rise behind her | D3 |
| 43 | 174.60 | MG12b | blocks glide right (settle) | M2 |
| 44 | 177.97 / 179.99 | MG12b | pulses on liveness / safety | D2 x2, low |
| 45 | 186.69 | MG13 | "in production designs" | D1 |
| 46 | 193.48 ... 196.45 | MG13 | GPUs, CPUs, Networking, Custom, Hyperscalers | D1 x5, pitch-stepped up |
| 47 | 204.83 | MG14 | giant "10" | E2 (hero) |
| 48 | 205.46 | MG14 | ECO swaps in | M1 |
| 49 | 206.00 | MG14 | ECO decodes | D3 |
| 50 | 208.47 | MG15 | first word "post" | D1 (very quiet) |
| 51 | 211.62 | MG15 | huge "debugging" | E2 (hero) |
| 52 | 213.00 | MG15 | "months" settles | M1 |
| 53 | 213.50 | MG15 | red bar | E4 (quiet) |
| 54 | 215.71 | MG16 | heading | D1 |
| 55 | 216.65-217.90 | MG16 | odometer | D4 |
| 56 | 217.90 | MG16 | 1,000,000 | E2 (hero, lighter than #51) |
| 57 | 218.45 | MG16 | heavy "bug" | E4 |
| 58 | 219.95-220.75 | MG17 | infinity draws | D3 |
| 59 | 220.49 | MG17 | "proofs" | D2 |
| 60 | 223.41 | MG17 | "never achieved before" | D1 |
| 61 | 232.75 | MG18 | chip draws | D2 |
| 62 | 236.41 | MG18 | splits into a queue | M1 |
| 63 | 238.83 | MG18 | gate closes, jam | E4 |
| 64 | 242.47 | MG18 | gate goes green | E3 |
| 65 | 244.05 + 0.26k | MG18 | 12 chips pass | D1 x12, quiet, pitch-stepped up |
| 66 | 247.47 | MG18 | final pulse | D2 |
| 67 | 255.17 | TX hook | full-screen transition | M3 |
| 68 | 256.01 | TX hook | "AI-generated silicon" | D3 |
| 69 | 266.31 / 267.50 / 268.20 | END | IC3, Murphi, Symbolic model checking | D2 x3, pitch-stepped |
| 70 | 272.00 | END | Olympiad medalists | D2 |
| 71 | 276.20 | END | Hardware / superintelligence | M1 + D3 |
| 72 | logo frame (to confirm, 280.5-283) | END | VOLTAI logo | E5 |

Changes from v1:
- Exits are now silent: removed 11 exit whooshes.
- Whooshes are timed by their peak.
- Pitched sounds come from one family: glass + kalimba.
- Prompts are written around physical sources. (replaced 12 Dec 2026, see line 32)
- Runs of items are pitch-stepped.
- Hero hits get a reverb tail.

## 5. Approval
Akshit gets 4 takes per sound (M1-A ... E5-D) on a review page. He picks one per sound or says "redo" with a note. Next comes a review cut of each cue in place, then the mix.
