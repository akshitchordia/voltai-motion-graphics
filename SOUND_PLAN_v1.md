# VOLTAI — Sound design plan v1 (12 Dec 2026)

**(replaced 12 Dec 2026 by SOUND_PLAN_v2.md)**

Video: `boards/final/VOLTAI_full_proxy_v4.mp4` (283.53 s). Times are v4 timeline seconds.
Source: ElevenLabs Sound Effects v3, Akshit's account. Every sound is PROPOSED until Akshit approves it. Nothing goes into the mix before that.
Style: premium SaaS (Linear / Vercel / Apple keynote): soft, airy, glassy, low-level, never cartoon. Voice > SFX. Restraint: one sound per meaningful event, not per pixel.

## Status
- 12 Dec 2026: generation of the 11 sounds below (4 takes each) FAILED: ElevenLabs says "Your subscription has a failed or incomplete payment. Complete the latest invoice to continue usage." No credits spent. Waiting on Akshit to clear the invoice. Cost when it runs: ~100 credits per sound (4 takes), ~1,100 for all 11.

## The palette (11 sounds, each labelled)

| ID | Name | What it is (ElevenLabs prompt) | Used for |
|---|---|---|---|
| S01 | Air whoosh | Soft airy whoosh, smooth short swish of air, clean and subtle, modern interface motion | an element entering / leaving, camera pushes |
| S02 | Glass tick | Tiny crisp glass tick, delicate high click, clean premium app interface tap, very short | word-by-word text, small labels, list lines |
| S03 | Soft pop | Soft rounded bubble pop, gentle warm interface appear sound, clean and short | a card / box / chip appearing |
| S04 | Data shimmer | Fine digital shimmer, sparkling data particles settling, soft glassy glitter, ~1 s | bits resolving into words, decode moments |
| S05 | Sub reveal | Deep soft sub boom with an airy tail, clean premium tech reveal hit, warm low end, not harsh | the big reveals only (bitlevel, 70%, "10", "debugging", 1,000,000) |
| S06 | Tonal riser | Smooth rising tonal swell, airy synth riser building over ~2 s | build-ups that end on a hit |
| S07 | Counter roll | Rapid soft digital ticking, fine counter rolling numbers, tiny clicks accelerating | numbers counting / odometer |
| S08 | Confirm chime | Soft positive confirm chime, two gentle glassy notes rising | proof passes / green state |
| S09 | Bug blip | Soft muted error blip, low gentle digital buzz, short warning tone | the bug / red / jam |
| S10 | Glitch swipe | Wide fast swipe whoosh with crisp digital glitch texture, airy sweep, ~1 s | full-screen hook transitions |
| S11 | Logo sting | Premium tech logo sting, airy shimmer swell resolving into one soft warm bell tone | VOLTAI logo end card |

Whooshes start 2 frames (0.08 s) before the move. Risers end on the hit. Ticks sit 12-18 dB under the voice.

## Cue list (every graphic, in order)

| # | Time (s) | Graphic | Event | Sound |
|---|---|---|---|---|
| 1 | 2.42 | MG01 | name tag line draws to her | S02 tick |
| 2 | 2.80 | MG01 | "Priyanka Mathikshara / VOLTAI" lands | S03 pop |
| 3 | 5.30 | MG01 | tag leaves | S01 whoosh (quiet) |
| 4 | 11.22 | TX hook | full-screen grid x bits transition | S10 glitch swipe |
| 5 | 11.55 | TX hook | bits resolve into "superintelligence" | S04 shimmer |
| 6 | 21.40 | MG03 | gate tiles fly in on the right | S01 whoosh |
| 7 | 22.27 | MG03 | tiles gather | S04 shimmer |
| 8 | 23.27 | MG03 | morphs into the chip | S03 pop |
| 9 | 31.90 | MG04 | iceberg enters, camera push | S01 whoosh |
| 10 | 32.40-33.00 | MG04 | number counts up to 70% | S07 counter roll |
| 11 | 33.00 | MG04 | "70% verification" settles | S05 sub reveal |
| 12 | 34.16 | MG04 | tilt up to the tip | S01 whoosh |
| 13 | 35.41 | MG04 | "30% design" appears | S03 pop |
| 14 | 50.34 | MG05 | "Simulation" title | S02 tick |
| 15 | 50.6-52.4 | MG05 | test cards pop onto the field | S03 pop x3-4 (varied takes, low) |
| 16 | 52.40 | MG05 | camera push into the field | S01 whoosh |
| 17 | 53.09 | MG05 | "the bug" (red card) | S09 bug blip |
| 18 | 55.80 | MG05 | field leaves | S01 whoosh |
| 19 | 59.23 | MG06 | one-of-two answers card | S03 pop |
| 20 | 60.32 | TX formal | full-screen bits transition | S10 glitch swipe |
| 21 | 60.69 | TX formal | bits rain | S04 shimmer |
| 22 | 62.40 | MG06 | "Formal" title | S02 tick |
| 23 | 62.44 | MG06 | for-all box appears | S03 pop |
| 24 | 71.20 | MG06 | "property" line draws | S02 tick |
| 25 | 72.95 | MG06 | green proof card | S08 confirm chime |
| 26 | 77.41 | MG06 | "the exact bug" | S09 bug blip |
| 27 | 87.85 | MG07 | grid fades on | S01 whoosh (quiet) |
| 28 | 88.30 | MG07 | gate born from a dot | S03 pop |
| 29 | 88.30-90.70 | MG07 | tree doubles, gates multiply | S06 riser ending 90.70 |
| 30 | 93.50 | MG07 | tree leaves | S01 whoosh |
| 31 | 98.77 | MG08 | 1 1 0 1 bits appear | S04 shimmer |
| 32 | 100.27 | MG08 | bits resolve to "bitlevel" | S05 sub reveal (the brand moment) |
| 33 | 104.48 | MG08 | "A formal-powered verification suite" | S02 tick |
| 34 | 106.19 | MG08 | word leaves | S01 whoosh |
| 35 | 111.86 | MG09 | giant "3" | S03 pop (heavier take) |
| 36 | 113.70 | MG10 | depth axis enters | S01 whoosh |
| 37 | 120.00 | MG10 | "Depth" title + panels | S02 tick |
| 38 | 129.88 | MG10 | deep, subtle bug found | S09 bug blip |
| 39 | 130.40 | MG10 | green marker on the bug | S08 confirm chime |
| 40 | 139.72 | MG11 | "Datapaths" window enters | S01 whoosh |
| 41 | 144.94 | MG11 | RTL and Lean panels | S03 pop x2 |
| 42 | 145.9-146.4 | MG11 | lines link RTL to Lean | S02 tick x2 |
| 43 | 152.07 | MG11 | panels leave | S01 whoosh |
| 44 | 161.41 | MG12a | "Safety" title | S02 tick |
| 45 | 162.25 | MG12a | 3D floor enters | S01 whoosh |
| 46 | 164.12 | MG12a | red state reached | S09 bug blip |
| 47 | 166.21 | MG12a | "Liveness" green path | S08 confirm chime |
| 48 | 170.90 | MG12b | "Liveness" word | S02 tick |
| 49 | 171.70 | MG12b | blocks rise behind her | S04 shimmer |
| 50 | 173.37 | MG12b | blocks glide right | S01 whoosh |
| 51 | 177.97 | MG12b | plane pulse on "liveness" | S03 pop (low) |
| 52 | 179.99 | MG12b | plane pulse on "safety" | S03 pop (low) |
| 53 | 186.69 | MG13 | "in production designs" | S02 tick |
| 54 | 193.48 / 194.32 / 195.15 / 195.78 / 196.45 | MG13 | GPUs, CPUs, Networking silicon, Custom silicon, Hyperscalers | S02 tick x5, each a little higher in pitch |
| 55 | 204.83 | MG14 | giant "10" | S05 sub reveal |
| 56 | 205.38 | MG14 | "ECO" swaps in | S01 whoosh |
| 57 | 206.00 | MG14 | ECO decodes to Engineering / Change / Order | S04 shimmer |
| 58 | 208.47-210.87 | MG15 | "post silicon bug the customers were" word by word | S02 tick, very quiet, first and last word only |
| 59 | 211.62 | MG15 | huge "debugging" behind her | S05 sub reveal |
| 60 | 212.55 | MG15 | "months" | S01 whoosh |
| 61 | 213.50 | MG15 | red bar | S09 bug blip |
| 62 | 215.71 | MG16 | heading "bitlevel found a bug on another design" | S02 tick |
| 63 | 216.65-217.90 | MG16 | odometer rolls to 1,000,000 | S07 counter roll |
| 64 | 217.90 | MG16 | 1,000,000 lands | S05 sub reveal (lighter than #59) |
| 65 | 218.45 | MG16 | heavy red "bug" | S09 bug blip |
| 66 | 219.95-220.75 | MG17 | green infinity draws | S04 shimmer |
| 67 | 220.49 | MG17 | "proofs" with echo | S03 pop |
| 68 | 223.41 | MG17 | "never achieved before" | S02 tick |
| 69 | 224.67 | MG17 | leaves | S01 whoosh |
| 70 | 232.75 | MG18 | chip draws | S03 pop |
| 71 | 236.33 | MG18 | chip splits into a queue | S01 whoosh |
| 72 | 238.83 | MG18 | gate closes, chips jam | S09 bug blip |
| 73 | 242.47 | MG18 | gate turns green | S08 confirm chime |
| 74 | 244.05 + 0.26 x k | MG18 | 12 chips pass the gate | S02 tick x12, quiet, rising |
| 75 | 247.47 | MG18 | final pulse | S03 pop |
| 76 | 255.02 | TX hook | full-screen transition | S10 glitch swipe |
| 77 | 256.01 | TX hook | "AI-generated silicon" | S04 shimmer |
| 78 | 266.31 / 267.50 / 268.20 | END | IC3, Murphi, Symbolic model checking | S03 pop x3 (varied takes) |
| 79 | 272.00 | END | "Olympiad medalists" | S03 pop |
| 80 | 276.20 | END | "Hardware / superintelligence" split | S01 whoosh + S04 shimmer |
| 81 | 280.5-283 | END | VOLTAI logo (exact frame to confirm) | S11 logo sting |

## Approval
Akshit picks one take (A/B/C/D) per sound S01-S11, or says "redo" with a note. Then a review cut per cue, then the mix (about -16 LUFS, true peak under -4 dBFS, measured on the MP4).
