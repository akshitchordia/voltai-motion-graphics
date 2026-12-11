# BASE v2 — the final video (11 Dec 2026)

Akshit, 11 Dec 2026: "I have added a folder called full quality render with audio mix and CC. So this is actually going to be our video, our base video... updated in length as well as in dimensions... a bit more zoomed in... it was initially a little tilted, so I fixed it zooming in a bit. So masking needs to be changed... whatever motion graphics are locked right now, you can change them according to this, and keep in mind the future motion graphics as well." Also: don't render tests from the full-quality file, use a proxy.

## LOCKED values
| What | Value | Status |
|-|-|-|
| Base video (final) | `FULL quality render with audio mix and cc/A001C049_260103SW_LAVS_synced.mp4`, 3840x2160, 23.976 fps, 4:43.53, audio mixed | LOCKED 11 Dec 2026 |
| Work proxy (use this for every test render) | `base_proxy/final_proxy_1080p.mp4`, 1920x1080, H.264 crf 18, same audio | LOCKED 11 Dec 2026 |
| Old base | `Main video low quality ungraded version/...preview_720p.mp4` (5:03.3) | replaced 11 Dec 2026 |
| Time map | **NEW = OLD − 17.393 s** (417 frames). Constant: only the head (17.4 s) and the tail (2.4 s) were trimmed, no cuts inside. Measured on sound (−17.37 s, every 2 s) and on picture (417 frames). | LOCKED 11 Dec 2026 |
| Picture map | **NEW = old frame scaled 1.150x and rotated +5.00° about the frame centre (960, 540)** in 1920x1080. Point: x' = 960 + 1.15·(cos5°·(x−960) − sin5°·(y−540)), y' = 540 + 1.15·(sin5°·(x−960) + cos5°·(y−540)). Same on 8 frame pairs across the film (scale 1.1497-1.1510, angle 4.991-5.010°). | LOCKED 11 Dec 2026 |
| What it means on screen | She is 15% bigger and the room is level. Her right side sits about 65-75 px further right than before, her head about 30-40 px lower. Less free space on each side: re-check every graphic so it never covers her face. | LOCKED 11 Dec 2026 |
| Masks | Every cut-out is remade from the new proxy (old mattes do not fit). | LOCKED 11 Dec 2026 |
| Frame index | new frame n (1-based, 23.976) = round(t_new·23.976)+1 | LOCKED 11 Dec 2026 |

## Every MG window, old → new
| ID | Beat | Old in → out | NEW in → out | Status | |
|-|-|-|-|-|-|
| MG01 | B01 | 0:20.4 → 0:28.5 | 0:03.01 → 0:11.11 | Name tag builds itself | PROPOSED |
| MG02 | B03 | 0:32.8 → 0:35.3 | 0:15.41 → 0:17.91 | "tools for superintelligence" | OPTIONAL, default off |
| MG03 | B04 | 0:37.0 → 0:41.25 | 0:19.61 → 0:23.86 | "Scaling formal methods for silicon design" | LOCKED 11 Dec 2026 (v3) |
| MG04 | B06 | 0:47.5 → 0:54.7 | 0:30.11 → 0:37.31 | iceberg: 70% hidden mass first, camera push, tip + 30% on the tilt up, pull out | LOCKED 11 Dec 2026 (iceberg zoom v2), rebuilt on the new base |
| MG05 | B08 | 1:02.6 → 1:13.25 | 0:45.21 → 0:55.86 | Simulation: tests light tiles, path stops one short, the bug | LOCKED 11 Dec 2026 (v2) |
| MG06 | B09 | 1:17.0 → 1:34.8 | 0:59.61 → 1:17.41 | Formal: a property in, a proof for every input or the stimulus for the exact bug | LOCKED 11 Dec 2026 (F v2) |
| MG07 | B10 | 1:45.0 → 1:51.4 | 1:27.61 → 1:34.01 | Cell division: one green cube doubles to 512, no words | LOCKED 11 Dec 2026 (C v2) |
| MG08 | B11 | 1:55.95 → 2:03.5 | 1:38.56 → 1:46.11 | **bitlevel** born as green bits behind her, glides left (signature) | LOCKED 11 Dec 2026 (C+B) |
| MG09 | B12 | 2:08.6 → 2:12.6 | 1:51.21 → 1:55.21 | Three ways: 01 DEPTH, 02 DATAPATHS, 03 LIVENESS | PROPOSED |
| MG10 | B13 | 2:11.7 → 2:32.4 | 1:54.31 → 2:15.01 | Depth axis: wall at 30, bug at 3,000 | PROPOSED, A/B |
| MG11 | B14 | 2:32.9 → 2:50.2 | 2:15.51 → 2:32.81 | Datapath array, f(x, y), PROVED IN LEAN | PROPOSED |
| MG12 | B15 | 2:52.0 → 3:17.6 | 2:34.61 → 3:00.21 | Safety vs liveness loops, then the three failures | PROPOSED |
| MG13 | B16 | 3:23.6 → 3:33.6 | 3:06.21 → 3:16.21 | In production: list lights word by word | PROPOSED |
| MG14 | B17 | 3:38.2 → 3:43.3 | 3:20.81 → 3:25.91 | 10 BUGS → ECO = ENGINEERING CHANGE ORDER | PROPOSED |
| MG15 | B18 | 3:43.3 → 3:50.6 | 3:25.91 → 3:33.21 | Months of grey | PROPOSED, OPEN Q6 |
| MG16 | B19 | 3:51.0 → 3:56.2 | 3:33.61 → 3:38.81 | Depth axis runs to 1,000,000 | PROPOSED |
| MG17 | B20 | 3:56.2 → 4:02.0 | 3:38.81 → 3:44.61 | Axis runs off the panel, ∞ in green | PROPOSED |
| MG18 | B21 | 4:09.1 → 4:34.0 | 3:51.71 → 4:16.61 | AI designs, bitlevel proves | OPTIONAL, OPEN Q10 |
| MG19 | B22 | 4:37.8 → 4:46.6 | 4:20.41 → 4:29.21 | Three real papers, one per name | PROPOSED |
| MG20 | B23 | 4:47.6 → 4:50.4 | 4:30.21 → 4:33.01 | STANFORD, OLYMPIAD MEDALISTS | PROPOSED |
| MG21 | B24 | 4:52.8 → 4:56.4 | 4:35.41 → 4:39.01 | End line, boxed words split by a line | PROPOSED |
| MG22 | B24 | 4:57.0 → 5:03.3 | 4:39.61 → 4:43.53 (runs past the new end 4:43.53) | Voltai logo in the sky | PROPOSED, logo file OPEN |

## Tools
- `base_proxy/window.sh <new_start_s> <new_end_s> <out_dir>`: exact 1920x1080 frames (f_001.jpg …) and the audio for a window of the new base, from the proxy.
- `base_proxy/sync/`: the sync measurements (thumbnails, sample frames).
