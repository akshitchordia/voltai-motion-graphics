# VOLTAI DESIGN SYSTEM (single source of truth)
v0, 11 Dec 2026. Every value carries a status. Newest lock wins; old lines get "(replaced DD Mon YYYY)".
Built from BREAKDOWN_v1.md. Nothing below is LOCKED unless it came from the client's brief.

## 0. Frame and footage
| Item | Value | Status |
|-|-|-|
| Footage | 73 Questions-style interview, handheld, one take ("oner"), female speaker | LOCKED (brief) |
| Graphic placement | Left or right of her only. Never full screen, never over her face or body | LOCKED (brief) |
| Full-screen B-roll | None | LOCKED (brief) |
| Canvas | 1920x1080, 16:9 | PROPOSED |
| Frame rate | (replaced 11 Dec 2026) match footage (unknown), OPEN | |
| Frame rate | 23.976 (match footage). Frame counts written at 24 fps | LOCKED (footage) |
| Panel zone | (replaced 11 Dec 2026) the free third of frame on her open side, inset from edges by the safe margin, PROPOSED | |
| Panel zone | her free third, max 576 px wide (30% of 1920), inset 72 px from frame edge, up to 760 px tall, vertically centred, pinned to the scene. Default side LEFT (she is mostly centre to centre-right) | PROPOSED |
| Finishing | colour grade, fix levels, mix two Rode tracks | LOCKED (brief), not motion |

## 1. Colour (from voltai.com light theme)
| Role | Hex | Status |
|-|-|-|
| Panel / canvas | #FFFFFF | PROPOSED |
| Subtle fill, floors | #F9F9F9 | PROPOSED |
| Ink: lines, headlines | #0C0C0C | PROPOSED |
| Body text | #444444 | PROPOSED |
| Inactive / scramble | #767676, or ink at 35% | PROPOSED |
| Rules | #0F1720 at 22% | PROPOSED |
| Proven / Voltai / bitlevel | #0A7A53 (figure-thread) | PROPOSED |
| Bug / failure / X | #B9472F (figure-signal) | PROPOSED |
| Simulation / sampled paths | #2F6BB0 (figure-idea) | PROPOSED |
| Banned | Reference pink #EA7AA3, black full-screen scenes, gradients | PROPOSED |

## 2. Type
| Role | Font | Status |
|-|-|-|
| Words, headlines, callouts | Modern Era Light 300 (site body/headings) | PROPOSED, files OPEN |
| Display (logo moment only) | ABC Oracle Light 300 | PROPOSED, files OPEN |
| Labels, numbers on axes, section ids | Space Mono 400 caps, tracking about +8% | PROPOSED |
| Minimum label size on a 1920 frame | about 28 px | PROPOSED |
| Free stand-ins if no files | OPEN (test 3 pairs) | OPEN |

## 3. Motion grammar
| Move | Value | Status |
|-|-|-|
| Entrance curve | cubic-bezier(.16,1,.3,1) expo ease-out | PROPOSED |
| Entrance length | 8 to 20 frames (site 0.3 to 0.8 s) | PROPOSED |
| Exit | hard cut or 4-frame fade | PROPOSED |
| Text in | Voltai decrypt: chars scramble grey and resolve left to right, max 1.2 s | PROPOSED |
| Lines | draw-on along path, head carries the grid's bulge point | PROPOSED |
| Always alive | grid wander, 2.5 px bob on drawn parts (2.8 s loop) | PROPOSED |
| Emphasis on subject | glow ring scale 0.8 to 1.65, 2.6 s | PROPOSED |
| Overshoot | none on diagrams | PROPOSED |
| Timing | every element lands on its spoken word | PROPOSED |

## 4. Framing devices
| Device | Value | Status |
|-|-|-|
| Background | Voltai warped grid (GRID_BACKGROUND_SPEC.md) | PROPOSED |
| Boxes | 1 px hairline, square corners, corner crop ticks | PROPOSED |
| Crosses | 17 px plus marks where rules meet | PROPOSED |
| Connectors | elbow line with rounded corner, ending in a 1.5 to 3 px dot (reference M08) | PROPOSED |
| Drawings | isometric hairline, 0.45 to 1.25 px, subject in green fill at low alpha | PROPOSED |

## 5. Component kit (to spec in Phase 5)
Name tag (from M01) · Panel in/out by grid tiles (M02) · Panel camera drift (M03) · Tracked callout (M11, debated) · In → Engine → Out diagram (M05) · Highlight list (M14) · Number odometer (M23) · Boxed split words end line (M25) · Logo end card (M26). All OPEN until direction round.
- 11 Dec 2026: Panel look (Q13) direction round 1: A White canvas / B Frost / C On air / D Spec sheet / E Isometric / F Tile mosaic, see boards/directions_v1. PROPOSED: A, entering and leaving on F tiles. OPEN until Akshit picks.
- 11 Dec 2026: Akshit chose direction C (graphics straight on footage, moving website grid, no glow, no scrambled characters). Round 2 = C1 Hairline / C2 Lens / C3 Crosses / C4 Daylight / C5 Type first / C6 In the room, see boards/directions_v2. PROPOSED: C1. OPEN until Akshit picks. Footage tints #2FB283 (green) / #E2603F (red): PROPOSED.
- 11 Dec 2026: LOCKED: C1 with C2's lens ("C1 with C2's lens", Akshit). Points on grid crossings, one white line, one sentence, lens R 5.2 cells / push 1.7 / lit 0.32 riding the focus of each beat. Footage tints still PROPOSED.
- 11 Dec 2026: Camera (PROPOSED): one virtual camera over the footage plate and a graphics layer 1.18x nearer (parallax). Push about 0.92 s to roughly 136% toward the graphic side as it arrives, slow creep while it builds, return about 0.88 s as it leaves; curve cubic-bezier(.7,0,.2,1); blur up to 1.4 px only while moving. Used on hero beats only (MG04, MG06, MG08, MG10, MG14-MG17, MG21). Test: boards/storyboard_v1/anim/CL_formal_camera_v1.mp4.
- (replaced 11 Dec 2026) Grid motion OPEN (Akshit asked for options): LENS = locked look's bulge riding the action; CURRENT = lattice drifts ~16 px/s with a slow swell and streams around her (potential-flow parting, her body masked out); DEPTH = plane set back in space turned ~63 deg, gliding ~34 units/s, fog at the far end, one slow light band, independent of her. Code: boards/storyboard_v1/src/mg01.html ?g=lens|current|depth.
- 11 Dec 2026: LOCKED (Akshit): the grid is an exact copy of voltai.com's (GRID_BACKGROUND_SPEC.md port, x1.333, white on footage): vertex-only push (r 293 px, 80 px, cubic), straight lines between vertices so the focus cell grows as a box, focus lerp 8%/step, spring back 10%/step at 60 steps/s, lit lines r 373, dots r 224, faint glow, no lines behind text. Replaces the subdivided round lens. OPEN: how the focus moves (FOLLOW / WANDER / READ). Code: boards/storyboard_v1/src/mg01g.html.
- 11 Dec 2026: Storyboard craft rules (PROPOSED): one idea per graphic; her words only, about 6 per line; land on the word; hold at least 1 s + 0.3 s per word; motion means something (no bounce, glow, spin); white = information, green = proven/Voltai, red = bug; never over her face; three beats stay silent (B02, B05, B07); callbacks (depth axis MG10 -> MG16/17, list MG09-MG12); the grid's lens sits on what matters.
- 11 Dec 2026: Logo: VOLTAI wordmark, raster only (01_intake/logo/voltai-wordmark_ink.png, _white.png, 3675x490). LOCKED as the mark; vector file OPEN.

## Never list
- Full-screen graphics, full-screen B-roll, picture-in-picture
- Pink halftone worlds and black scenes from the reference
- Flat screenshots. Product UI gets rebuilt
- Bounce or overshoot on serious diagrams
- Small text, corner chips, footnotes
- Invented or unsourced figures
- Repeated whooshes, overused risers

- 11 Dec 2026 PROPOSED: Behind-speaker layer. A graphic may start behind the speaker (her matte drawn over it, made locally with rembg u2net_human_seg, cleaned to her largest shape), then must move to the left/right side before it carries words to read. Graphics in 3D: shapes live on a perspective plane (tilt/spin, focal 1500) and are extruded (dark body, side edges, bright top, green top fill = proven). First use: MG03 v2 (src/mg03c.html). (replaced 11 Dec 2026)

- 11 Dec 2026 LOCKED: Behind-speaker 3D layer (from MG03 v3, src/mg03d.html). A graphic may start behind the speaker, her clean cut-out drawn over it (crop-run u2net_human_seg, neighbour-frame averaging, smoothed edge choked 3px + 2px feather, colour decontaminated; check at full size), and must move to the side before it carries words to read. Shapes live on a perspective plane (tilt/spin, focal 1500), extruded: light green body, side edges, green top. Born in final colour (green), no dark fills or dark shadows on the bright wall. Every morph paired with blur: 7px -> 0 as a shape lands, ~2px mid-morph, light motion blur on glides.

- 11 Dec 2026 LOCKED: Story-led reveal + camera on data beats (from MG04 iceberg zoom v2, src/mg04zoom2.html). An element appears only when the story and the camera reach it (never show the 30% part before the 30% beat). Camera moves footage and graphic together: push about 0.85 s to 1.6x on the first figure, tilt to the next, pull out about 0.85 s to the whole picture; cubic-bezier(.7,0,.2,1), blur up to 5 px only while moving, view clamped inside the frame. Numbers roll in as reels (each digit spins into place, vertical motion blur). Entrances SaaS-style: opacity + blur 12->0 + small rise + scale .965->1 on one eased value, exits the same in reverse. Cut-outs for behind-her graphics hold her only: cut at her own right edge (eroded core + head position), feathered 1.4 px.

- 11 Dec 2026 LOCKED (final render, Akshit): Window style cut-out = BiRefNet-portrait (rembg) + 1 px choke + 1 px feather + edge colour decontamination (boards/storyboard_v1/tx/v2/src/cut.py); her whole head is free above the window frame (never capped). About 30 s a frame on this CPU, so start cut-outs early.
- 11 Dec 2026 LOCKED (Akshit): every element enters and leaves with a little blur (opacity + blur about 6 px -> 0), lines and labels included. No small mono tag lines under headings (e.g. "AT TOP SEMICONDUCTOR COMPANIES"): slop.

- 11 Dec 2026 LOCKED (Akshit, final render): hook transition H, 0:11.30-0:12.55, grid flip x bit wash with her clean cut-out in front, "superintelligence" from bits behind her head (boards/storyboard_v1/tx/v2/src/v2.html ?r=H; test tx/v2/H_hook_test_lowq.mp4). Transition family for the film = grid flip x bit wash.
