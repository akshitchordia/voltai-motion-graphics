# MG04 camera track (11 Dec 2026). For each frame, estimate how the room moved since the previous frame
# (similarity: move, turn, zoom) from background corners only (her matte masked out), then accumulate it
# with a "leash": graphics inherit the camera's handheld moves and pans but ease back toward their rest
# place (k per frame), so they feel pinned in the room without drifting off frame while she walks through rooms.
# Writes track.js (window.CAM = [[a,b,c,d,e,f], ...] as SVG/CSS matrices, frame 1..N) and her_NNN.png cut-outs.
import sys, os, glob, json, math
import numpy as np, cv2
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
K = float(sys.argv[1]) if len(sys.argv) > 1 else 0.045
fs = sorted(glob.glob(os.path.join(D, 'frames', 'f_*.jpg')))
SC = 0.5
def gray(i): return cv2.cvtColor(cv2.resize(cv2.imread(fs[i]), None, fx=SC, fy=SC), cv2.COLOR_BGR2GRAY)
def mask(i):
    m = cv2.imread(fs[i].replace('frames', 'matte').replace('.jpg', '.png'), 0)
    m = cv2.resize(m, None, fx=SC, fy=SC)
    m = cv2.dilate((m > 60).astype(np.uint8), np.ones((25, 25), np.uint8))
    return (1 - m).astype(np.uint8) * 255
C = np.array([960.0, 540.0])
s_acc, th_acc, t_acc = 1.0, 0.0, np.zeros(2)
out = [[1, 0, 0, 1, 0, 0]]
g0 = gray(0)
raw = []
for i in range(1, len(fs)):
    g1 = gray(i)
    p0 = cv2.goodFeaturesToTrack(g0, 500, 0.01, 7, mask=mask(i - 1))
    M = None
    if p0 is not None and len(p0) > 20:
        p1, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, p0, None, winSize=(21, 21), maxLevel=3)
        ok = st.ravel() == 1
        if ok.sum() > 15:
            M, inl = cv2.estimateAffinePartial2D(p0[ok] / SC, p1[ok] / SC, method=cv2.RANSAC, ransacReprojThreshold=2.5)
    if M is None: M = np.array([[1, 0, 0], [0, 1, 0]], float)
    s = math.hypot(M[0, 0], M[1, 0]); th = math.atan2(M[1, 0], M[0, 0])
    # frame-to-frame move expressed about the frame centre
    tc = M[:, :2] @ C + M[:, 2] - C
    raw.append([s, th, tc[0], tc[1]])
    # compose with the accumulated pose: pose maps rest -> screen as p' = s R (p - C) + C + t
    R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    t_acc = s * (R @ t_acc) + tc
    s_acc *= s; th_acc += th
    # leash back toward rest
    t_acc *= (1 - K); th_acc *= (1 - K); s_acc = s_acc ** (1 - K)
    c, sn = s_acc * math.cos(th_acc), s_acc * math.sin(th_acc)
    e, f = (C + t_acc) - np.array([[c, -sn], [sn, c]]) @ C
    out.append([round(c, 6), round(sn, 6), round(-sn, 6), round(c, 6), round(e, 2), round(f, 2)])
    g0 = g1
open(os.path.join(D, 'track.js'), 'w').write('window.CAM=' + json.dumps(out) + ';\n')
json.dump(raw, open(os.path.join(D, 'track_raw.json'), 'w'))
# her cut-outs (frame RGB, alpha = matte)
for f in fs:
    n = os.path.basename(f)[2:5]
    im = Image.open(f).convert('RGB'); m = Image.open(f.replace('frames', 'matte').replace('.jpg', '.png')).convert('L')
    a = Image.new('RGBA', im.size); a.paste(im); a.putalpha(m); a.save(os.path.join(D, 'matte', 'her_%s.png' % n))
mx = max(abs(o[4]) for o in out); print(len(out), 'frames, max offset', round(mx, 1))
