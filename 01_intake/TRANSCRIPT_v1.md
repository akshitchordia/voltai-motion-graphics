# TRANSCRIPT v1 (word-timed) (replaced 11 Dec 2026 by TRANSCRIPT_v2.md: new base, NEW = OLD − 17.393 s)
Source: `Main video low quality ungraded version/A001C049_260103SW_preview_720p.mp4` (5:03.3, 23.976 fps).
Made 11 Dec 2026 with faster-whisper medium.en on the preview audio. Timings are seconds from the first frame of the preview, accurate to about ±0.15 s. Words marked `(?)` were heard with low confidence. Full per-word timings: `transcript_words_v1.json`.
Interviewer questions are off-camera and quiet; some were not picked up (gaps noted).

| START | END | LINE |
|-|-|-|
| 0:00.00 | 0:00.16 | Hang.(?) |
| 0:01.02 | 0:01.26 | Okay.(?) |
| 0:02.30 | 0:02.72 | Ready? |
| 0:13.97 | 0:14.01 | Ready. |
| 0:20.42 | 0:21.12 | Come(?) on in. |
| 0:21.50 | 0:23.30 | Hey, thanks for having us. |
| 0:23.86 | 0:25.38 | So what's it(?) up to? |
| 0:25.92 | 0:29.42 | Well, we've been building towards hardware superintelligence. |
| 0:30.00 | 0:35.06 | Now, getting there means inventing new tools designed for superintelligence. |
| 0:35.48 | 0:40.58 | And the first thing we've cracked is scaling formal methods for silicon design. |
| 0:41.36 | 0:42.76 | Why(?) is this problem so important? |
| 0:42.76 | 0:52.64 | Right now, the entire AI race is bottlenecked by chips, while companies spend more time verifying a chip than actually designing it. |
| 0:52.92 | 0:56.56 | So if we don't solve this problem, we're going to continue to stall AI progress. |
| 0:59.42 | 0:59.74 | For |
| 1:01.79 | 1:06.71 | functional correctness, mostly simulation, big teams write a bunch of test cases. |
| 1:07.13 | 1:13.17 | But if nobody wrote the vector that hits the bug, you will never discover the bug until it's a little too late. |
| 1:13.17 | 1:13.83 | In(?) |
| 1:17.06 | 1:23.08 | theory, formal methods, this is the same technique used to prove AI math problems. |
| 1:23.48 | 1:34.46 | What formal gives is a mathematical proof that a property holds for every possible input or gets you the stimulus that shows the exact bug.(?) |
| 1:43.91 | 1:46.79 | Because traditional formal doesn't scale to large designs. |
| 1:51.67 | 1:57.31 | This is literally the problem that we've been obsessing over and we've built bitlevel.(?) |
| 1:57.31 | 2:02.09 | Bitlevel(?) is a formal powered verification suite. |
| 2:05.06 | 2:05.28 | Absolutely. |
| 2:05.92 | 2:10.20 | So current(?) formal techniques break on AI chips in three very specific ways. |
| 2:10.64 | 2:12.16 | The first one is depth. |
| 2:12.84 | 2:20.82 | Boundary formal techniques end up hitting a wall at two shallow depths, while simulation is just not formal. |
| 2:20.82 | 2:32.48 | Now,(?) bitlevel(?) has a hybrid simulation formal to find deep, subtle bugs(?) that both traditional simulations(?) and formal leave behind. |
| 2:32.86 | 2:35.66 | The second one is computational data path. |
| 2:36.00 | 2:39.96 | Traditional solvers choke on arithmetic heavy(?) data paths. |
| 2:40.54 | 2:50.26 | Now, bitlevel proves these properties in lean(?) about the actual RTL in the standard specification language that engineers already use. |
| 2:50.26 | 2:52.94 | And then the third one is liveness. |
| 2:53.24 | 2:57.22 | This has been one of the most notorious problems to solve in(?) formal. |
| 2:57.86 | 3:00.80 | What safety proves is nothing bad ever happens. |
| 3:01.12 | 3:05.74 | What liveness proves is something good will eventually happen. |
| 3:05.74 | 3:12.44 | So this helps you solve problems like deadlocks, livelocks, starvation. |
| 3:13.60 | 3:17.84 | Now, bitlevel(?) scales liveness as well as it can scale safety. |
| 3:21.36 | 3:27.84 | Bitlevel is being used in production designs right now at top semiconductor companies. |
| 3:28.26 | 3:33.84 | We're talking GPUs, CPUs, networking silicon, custom silicon, even hybrid scalers. |
| 3:36.50 | 3:43.04 | Recently with a customer, we found 10 bugs on a sign -off design that needed an ECO. |
| 3:43.50 | 3:50.50 | In another one, we root -cost a post -silicon bug that the customers were debugging for months. |
| 3:51.28 | 3:55.94 | On another design, I believe bitlevel(?) found a bug at a million -cycle deep.(?) |
| 3:56.38 | 4:02.04 | We've also gotten unbounded proofs that their formal teams had never achieved before. |
| 4:02.04 | 4:02.72 | AI(?) |
| 4:09.12 | 4:14.76 | is getting better at designing chips as well as it's getting better at any other generation task. |
| 4:15.38 | 4:25.34 | Now, this means the bottleneck is shifting to can we get scalable, sound mathematical proofs that can actually validate the generated design. |
| 4:26.06 | 4:34.42 | We believe bitlevel(?) is the first big step towards a future where we actually have AI -generated silicon. |
| 4:36.41 | 4:39.59 | BoltEye(?) is a team of passionate people. |
| 4:39.89 | 4:46.71 | We have professors who built the foundation of the industry like IC3, Murphy, symbolic model checking. |
| 4:47.33 | 4:50.37 | We have researchers from Stanford, Olympiad medalists. |
| 4:50.79 | 4:56.07 | So if you're interested in solving hardware superintelligence, you know where to find us. |
