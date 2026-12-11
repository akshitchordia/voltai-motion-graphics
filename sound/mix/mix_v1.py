"""VOLTAI sound mix v1: voice (from full proxy v5) + approved SFX on the cue list + Bicep "Glue" music bed.
Run: python -I mix_v1.py   (writes sound/mix/VOLTAI_mix_v1.wav, cues_v1.json, music_edit_v1.json)"""
import json, os, subprocess
import numpy as np

SR = 48000
ROOT = "C:/VOLTAI"
VIDEO = f"{ROOT}/boards/final/VOLTAI_full_proxy_v5.mp4"
MUSIC = "C:/Users/chord/Downloads/BICEP  GLUE (Official Video) - BICEP.mp3"
OUT = f"{ROOT}/sound/mix"
AP = f"{ROOT}/sound/approved"
DUR = 283.53325
N = int(DUR * SR)

def load(path, extra=()):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, *extra, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)

def rms_db(x, h=480):
    m = x.mean(axis=1) if x.ndim == 2 else x
    n = len(m) // h
    return 20 * np.log10(np.sqrt((m[:n*h].reshape(n, h) ** 2).mean(axis=1)) + 1e-9)

def db2(g): return 10 ** (g / 20)

# ---------- 1. voice: gentle compression, then level ----------
voice = load(VIDEO, ["-vn", "-af", "highpass=f=60,acompressor=threshold=-30dB:ratio=4:attack=3:release=80:makeup=1"])
voice *= db2(13.6)   # compressed voice measures -30.1 LUFS -> about -16.5 LUFS; master limiter catches the rare peaks at -4.5 dBFS
voice = voice[:N] if len(voice) >= N else np.pad(voice, ((0, N - len(voice)), (0, 0)))

# speech edges (10 ms RMS above -24 dB)
vdb = rms_db(load(VIDEO, ["-vn"])[:N])   # edges on the untouched proxy audio (room tone about -38 dB, speech above -24 dB)
sp = np.where(vdb > -24)[0]
SPEECH_START, SPEECH_END = sp[0] * 0.01, sp[-1] * 0.01

# ---------- 2. music: one bar-locked edit so the drop after the breakdown lands as she stops ----------
song = load(MUSIC)
from scipy import signal
b, a = signal.butter(4, 100 / (SR / 2), "low")
lo = signal.filtfilt(b, a, song.mean(axis=1))
h = 240  # 5 ms
env = np.sqrt((lo[:len(lo)//h*h].reshape(-1, h) ** 2).mean(axis=1))
envd = np.maximum(0, np.diff(np.log(env + 1e-9), prepend=0))
# drop after the second breakdown: first time the low band stays loud (100 ms mean above -20 dB) after 132.3 s
sm = 20*np.log10(np.convolve(env, np.ones(20)/20, "same") + 1e-9)
i0 = int(132.3 / 0.005)
k = i0 + int(np.argmax(sm[i0:] > -20))
k = k - 20 + int(np.argmax(np.diff(20*np.log10(env[k-20:k+20]+1e-9))))  # the kick transient itself
DROP_SONG = (k + 1) * 0.005
# shift S (video = song + S) ~ 79 bars: pick the S that best lines up the kicks of the two main sections
best = None
for S in np.arange(145.6, 146.8, 0.005):
    k = int(round(S / 0.005))
    A = envd[int(20/0.005):int(90/0.005)]
    B = envd[int(20/0.005)+k:int(90/0.005)+k]
    c = float(np.dot(A, B) / (np.linalg.norm(A) * np.linalg.norm(B) + 1e-9))
    if best is None or c > best[0]: best = (c, S)
CORR, S = best
BAR = S / 79
DROP_VIDEO = DROP_SONG + S
JOIN = DROP_VIDEO - 40 * BAR           # an exact downbeat, 40 bars before the drop (under MG14's hero hit)
j = int(JOIN * SR); xf = int(0.03 * SR)
music = np.zeros((N, 2))
music[:j] = song[:j]
bstart = j - int(round(S * SR))
seg = song[bstart - xf: bstart - xf + (N - j + xf)]
w = np.linspace(0, np.pi / 2, xf)[:, None]
music[j - xf:j] = song[j - xf:j] * np.cos(w) + seg[:xf] * np.sin(w)
music[j:] = seg[xf:xf + (N - j)]

# level automation (dB): high for the intro, ducked under speech, back up on the drop for the outro, fade at the end
G_HIGH, G_DUCK = -1.0, -11.0
t = np.arange(N) / SR
g = np.full(N, G_DUCK)
g[t < SPEECH_START - 0.45] = G_HIGH
m = (t >= SPEECH_START - 0.45) & (t < SPEECH_START)
g[m] = np.interp(t[m], [SPEECH_START - 0.45, SPEECH_START], [G_HIGH, G_DUCK])
m = (t >= SPEECH_END) & (t < DROP_VIDEO)
g[m] = np.interp(t[m], [SPEECH_END, DROP_VIDEO], [G_DUCK, G_HIGH - 3])
g[t >= DROP_VIDEO] = G_HIGH
lin = db2(g)
FADE0 = DUR - 1.6
m = t >= FADE0
lin[m] *= np.cos(np.clip((t[m] - FADE0) / (DUR - FADE0), 0, 1) * np.pi / 2) ** 1.5
music *= lin[:, None]

# ---------- 3. SFX ----------
SND = {  # file, anchor ('peak' = loudest point on the cue, 'onset' = start on the cue), base peak dBFS, max length s
    "M1": ("M1_short_whoosh__v2-C.mp3", "peak", -18, None),
    "M2": ("M2_slow_swoosh__v2-D.mp3", "peak", -18, None),
    "M3": ("M3_transition_whoosh__v2-D.mp3", "peak", -12, None),
    "D1": ("D1_mouse_click__v3-F.mp3", "onset", -17, None),
    "D2": ("D2_pop__psstudio-P02.mp3", "onset", -16, None),
    "D3": ("D3_sparkle__v3-G.mp3", "onset", -18, 1.4),
    "D4": ("D4_rolling_number__v3-H.mp3", "onset", -21, None),
    "E1": ("E1_riser__folder-NoiseRiserSmooth.mp3", "peak", -15, None),
    "E2": ("E2_impact__v3-E.mp3", "onset", -11, None),
    "E3": ("E3_success__v3-G.mp3", "onset", -15, None),
    "E4": ("E4_error_bug__v2-D.mp3", "onset", -15, None),
}
cache = {}
for k, (f, anc, pk, mx) in SND.items():
    x = load(f"{AP}/{f}")
    if mx:
        x = x[:int(mx * SR)].copy(); fl = int(0.4 * SR); x[-fl:] *= np.linspace(1, 0, fl)[:, None]
    x /= np.abs(x).max() + 1e-9
    d = rms_db(x)
    a = int(np.argmax(d)) if anc == "peak" else int(np.argmax(d > d.max() - 25))
    cache[k] = (x, a * 480)

def pitch(x, st):
    if st == 0: return x
    r = 2 ** (st / 12); n = int(len(x) / r); src = np.arange(n) * r
    return np.stack([np.interp(src, np.arange(len(x)), x[:, c]) for c in (0, 1)], axis=1)

CUES = []
def cue(tm, k, desc, gain=0.0, st=0.0, dur=None):
    CUES.append(dict(t=round(tm, 3), sound=k, desc=desc, gain=gain, st=st, dur=dur))

cue(2.42, "D1", "MG01 tag line draws to her"); cue(2.80, "D2", "MG01 name tag lands")
cue(11.30, "M3", "TX hook full-screen grid x bits"); cue(11.55, "D3", "bits resolve to superintelligence")
cue(21.65, "M1", "MG03 gate tiles arrive"); cue(22.27, "D3", "MG03 tiles gather"); cue(23.27, "D2", "MG03 chip formed")
cue(32.07, "M2", "MG04 push into hidden 70%"); cue(32.40, "D4", "MG04 count to 70%", dur=0.6)
cue(33.00, "E2", "MG04 70% verification (hero)"); cue(34.24, "M2", "MG04 tilt up to the tip"); cue(35.41, "D2", "MG04 30% design")
cue(50.34, "D1", "MG05 Simulation")
for i, tm in enumerate([50.6, 51.4, 52.1]): cue(tm, "D2", f"MG05 test card {i+1}", gain=-2, st=2 * i)
cue(52.47, "M2", "MG05 camera push"); cue(53.09, "E4", "MG05 the bug")
cue(59.23, "D2", "MG06 answer card"); cue(60.40, "M3", "TX formal full-screen"); cue(60.69, "D3", "TX formal bits")
cue(62.44, "D2", "MG06 Formal + for-all box"); cue(71.20, "D1", "MG06 property line"); cue(72.95, "E3", "MG06 proof goes green")
cue(77.41, "E4", "MG06 the exact bug")
cue(88.30, "D2", "MG07 gate born from a dot"); cue(90.70, "E1", "MG07 tree doubles, riser peaks at 90.70")
cue(98.77, "D3", "MG08 bits appear"); cue(100.27, "E2", "MG08 bitlevel (hero)"); cue(104.48, "D1", "MG08 subline")
cue(111.86, "D2", "MG09 giant 3", st=-4); cue(113.78, "M1", "MG10 depth axis arrives"); cue(120.00, "D1", "MG10 Depth panels")
cue(129.88, "E4", "MG10 deep bug"); cue(130.40, "E3", "MG10 bug caught")
cue(139.81, "M1", "MG11 Datapaths window")
cue(144.94, "D2", "MG11 RTL panel"); cue(145.56, "D2", "MG11 Lean panel", st=2)
cue(145.90, "D1", "MG11 link line 1"); cue(146.35, "D1", "MG11 link line 2", st=2)
cue(161.41, "D1", "MG12a Safety"); cue(162.33, "M1", "MG12a 3D floor arrives"); cue(164.12, "E4", "MG12a red state")
cue(166.21, "E3", "MG12a liveness path green")
cue(170.90, "D1", "MG12b Liveness"); cue(171.70, "D3", "MG12b blocks rise"); cue(174.60, "M2", "MG12b blocks glide right")
cue(177.97, "D2", "MG12b pulse liveness", gain=-6, st=-3); cue(179.99, "D2", "MG12b pulse safety", gain=-6, st=-3)
cue(186.69, "D1", "MG13 in production designs")
for i, (w, ts) in enumerate([("GPUs", 191.51), ("CPUs", 192.35), ("Networking silicon", 193.23), ("Custom silicon", 194.13), ("Hyperscalers", 195.45)]):
    cue(ts - 0.10, "D1", f"MG13 {w}", gain=-2, st=1.5 * i)
cue(204.83, "E2", "MG14 giant 10 (hero)"); cue(205.46, "M1", "MG14 ECO swaps in"); cue(206.00, "D3", "MG14 ECO decodes")
cue(208.47, "D1", "MG15 post", gain=-6); cue(211.62, "E2", "MG15 debugging (hero)"); cue(213.00, "M1", "MG15 months settles")
cue(213.50, "E4", "MG15 red bar", gain=-4)
cue(215.71, "D1", "MG16 heading"); cue(216.65, "D4", "MG16 odometer", dur=1.25)
cue(217.90, "E2", "MG16 1,000,000 (hero, lighter)", gain=-3); cue(218.45, "E4", "MG16 heavy bug")
cue(219.95, "D3", "MG17 infinity draws"); cue(220.49, "D2", "MG17 proofs"); cue(223.41, "D1", "MG17 never achieved before")
cue(232.75, "D2", "MG18 chip draws"); cue(236.41, "M1", "MG18 splits into a queue"); cue(238.83, "E4", "MG18 jam at the gate")
cue(242.47, "E3", "MG18 gate goes green")
for i in range(12): cue(244.05 + 0.26 * i, "D1", f"MG18 chip {i+1} passes", gain=-5, st=0.5 * i)
cue(247.47, "D2", "MG18 final pulse")
cue(255.17, "M3", "TX hook full-screen"); cue(256.01, "D3", "AI-generated silicon")
cue(260.84, "M1", "MG19 left panel arrives")
for i, (w, ts) in enumerate([("IC3", 266.54), ("Murphi", 267.54), ("Symbolic model checking", 268.18)]):
    cue(ts, "D2", f"MG19 {w}", gain=-2, st=2 * i)
cue(270.85, "D3", "MG19 group falls back to bits", gain=-4)
cue(271.22, "D2", "MG20 Stanford", gain=-2); cue(272.00, "D2", "MG20 Olympiad medalists", gain=-2, st=2)
cue(275.76, "M1", "MG21 Hardware / superintelligence slide out"); cue(276.16, "D3", "MG21 superintelligence")
cue(278.24, "D3", "MG21 voltai.com from bits")

sfx = np.zeros((N, 2))
for c in CUES:
    x, anc = cache[c["sound"]]
    base = SND[c["sound"]][2]
    y = pitch(x, c["st"]); anc = int(anc / (2 ** (c["st"] / 12)))
    if c["dur"]:
        y = y[:int((c["dur"] + 0.1) * SR)].copy(); fl = int(0.08 * SR); y[-fl:] *= np.linspace(1, 0, fl)[:, None]
    y = y * db2(base + c["gain"])
    s = int(c["t"] * SR) - anc
    if s < 0: y, s = y[-s:], 0
    e = min(N, s + len(y)); sfx[s:e] += y[:e - s]
    c["placed_start"] = round(s / SR, 3)

# ---------- 4. sum (master limiter is applied by ffmpeg) ----------
mix = voice + music + sfx
import wave
def wav(path, x):
    x = np.clip(x, -1, 1); d = (x * 32767).astype(np.int16)
    with wave.open(path, "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(d.tobytes())
wav(f"{OUT}/VOLTAI_mix_v1_premaster.wav", mix)
wav(f"{OUT}/stem_voice_v1.wav", voice); wav(f"{OUT}/stem_music_v1.wav", music); wav(f"{OUT}/stem_sfx_v1.wav", sfx)
json.dump(CUES, open(f"{OUT}/cues_v1.json", "w"), indent=1)
json.dump(dict(speech_start=SPEECH_START, speech_end=SPEECH_END, drop_song=DROP_SONG, shift_s=S, kick_corr=CORR,
               bar=BAR, bpm=240 / BAR, drop_video=DROP_VIDEO, join_video=JOIN, join_song_b=JOIN - S,
               music_high_db=G_HIGH, music_duck_db=G_DUCK), open(f"{OUT}/music_edit_v1.json", "w"), indent=1)
print(json.load(open(f"{OUT}/music_edit_v1.json")), len(CUES), "cues")
