# MG04 (11 Dec 2026): turn track_raw.json (frame-to-frame camera moves) into track.js.
# Graphics take ALL of the quick moves (handheld bumps, turns) but only PART (LF) of the slow steady pan,
# and ease back toward rest (K per frame). So they feel pinned in the room yet stay in their side of the frame.
import json, math, os, sys
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
LF = float(sys.argv[1]) if len(sys.argv) > 1 else 0.25
K = float(sys.argv[2]) if len(sys.argv) > 2 else 0.06
A = 0.08
raw = json.load(open(os.path.join(D, 'track_raw.json')))
C = np.array([960.0, 540.0]); lp = np.zeros(4); acc = np.zeros(4)  # tx, ty, theta, log s
out = [[1, 0, 0, 1, 0, 0]]; mx = 0
for s, th, tx, ty in raw:
    v = np.array([tx, ty, th, math.log(s)])
    lp = lp + A * (v - lp)
    use = (v - lp) + LF * lp
    R = np.array([[math.cos(use[2]), -math.sin(use[2])], [math.sin(use[2]), math.cos(use[2])]])
    acc[:2] = math.exp(use[3]) * (R @ acc[:2]) + use[:2]; acc[2] += use[2]; acc[3] += use[3]
    acc *= (1 - K)
    sc = math.exp(acc[3]); c, sn = sc * math.cos(acc[2]), sc * math.sin(acc[2])
    e, f = (C + acc[:2]) - np.array([[c, -sn], [sn, c]]) @ C
    out.append([round(c, 6), round(sn, 6), round(-sn, 6), round(c, 6), round(e, 2), round(f, 2)]); mx = max(mx, abs(acc[0]), abs(acc[1]))
open(os.path.join(D, 'track.js'), 'w').write('window.CAM=' + json.dumps(out) + ';\n')
print(len(out), 'frames, max offset px', round(mx, 1))
