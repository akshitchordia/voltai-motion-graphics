"""Light A-roll stabilizer (VOLTAI, 12 Dec 2026).
Track the room (features outside her central band, RANSAC similarity), smooth the camera path with a Gaussian,
apply the small correction with a fixed zoom, save the per-frame correction so mattes/cut-outs can get the exact same warp.
usage: python -I stab.py in.mp4 out.mp4 sigma_frames zoom   (writes out.mp4.corr.npy and prints jitter before/after)
       python -I stab.py --measure in.mp4"""
import sys, subprocess, numpy as np, cv2
from scipy.ndimage import gaussian_filter1d

def track(path):
    cap = cv2.VideoCapture(path); ok, f = cap.read(); H, W = f.shape[:2]
    prev = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    mask = np.full((H, W), 255, np.uint8); mask[:, int(W*0.20):int(W*0.62)] = 0   # skip her (centre-left band)
    m = [(0., 0., 0.)]; inl = []
    while True:
        ok, f = cap.read()
        if not ok: break
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        p0 = cv2.goodFeaturesToTrack(prev, 400, 0.01, 20, mask=mask, blockSize=7)
        p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p0, None, winSize=(21, 21), maxLevel=3)
        a, b = p0[st == 1], p1[st == 1]
        M, inliers = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=2.0)
        if M is None: m.append((0., 0., 0.)); inl.append(0)
        else: m.append((M[0, 2], M[1, 2], np.arctan2(M[1, 0], M[0, 0]))); inl.append(int(inliers.sum()))
        prev = g
    return np.array(m), (W, H), np.array(inl)

def jitter(m, fps=23.976):
    p = np.cumsum(m, 0)
    out = {}
    for name, s in (("fine (<0.1 s)", 2), ("step bob (<0.5 s)", 6)):
        hp = p - gaussian_filter1d(p, s, axis=0, mode="nearest")
        out[name] = (float(np.sqrt((hp[:, 0]**2 + hp[:, 1]**2).mean())), float(np.degrees(np.sqrt((hp[:, 2]**2).mean()))))
    return out

if sys.argv[1] == "--measure":
    m, _, inl = track(sys.argv[2]); j = jitter(m)
    print(sys.argv[2].split("/")[-1], {k: f"{v[0]:.2f} px, {v[1]:.3f} deg" for k, v in j.items()}, "median inliers", int(np.median(inl)))
    sys.exit()

src, dst, sigma, zoom = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
MAXDEG = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
m, (W, H), inl = track(src)
path = np.cumsum(m, 0)
smooth = gaussian_filter1d(path, sigma, axis=0, mode="nearest")
corr = smooth - path                                   # what to add to each frame
mx, my = (zoom - 1) * W / 2, (zoom - 1) * H / 2         # room the fixed zoom gives us (ignoring rotation's corner cost)
clamped = int(((np.abs(corr[:, 0]) > mx * 0.85) | (np.abs(corr[:, 1]) > my * 0.85)).sum())
corr[:, 2] = np.clip(corr[:, 2], -np.radians(MAXDEG), np.radians(MAXDEG))
# shrink each frame's translation until all four corners of the output still sample inside the source (no edge ever shows)
def inside(dx, dy, da):
    R = cv2.getRotationMatrix2D((W / 2, H / 2), -np.degrees(da), zoom); R[0, 2] += dx; R[1, 2] += dy
    Ri = cv2.invertAffineTransform(R); c = np.array([[0, 0, 1], [W, 0, 1], [0, H, 1], [W, H, 1]], float) @ Ri.T
    return (c[:, 0] >= 0).all() and (c[:, 0] <= W).all() and (c[:, 1] >= 0).all() and (c[:, 1] <= H).all()
shrunk = 0
for i in range(len(corr)):
    k = 1.0
    while not inside(corr[i, 0] * k, corr[i, 1] * k, corr[i, 2] * min(1, k + 0.3)) and k > 0: k -= 0.05
    if k < 1: shrunk += 1
    corr[i, 0] *= max(k, 0); corr[i, 1] *= max(k, 0); corr[i, 2] *= min(1, max(k, 0) + 0.3)
corr[:, :] = gaussian_filter1d(corr, 1.0, axis=0, mode="nearest")   # no sudden steps where a limit kicked in
clamped = shrunk
np.save(dst + ".corr.npy", corr)
fps = cv2.VideoCapture(src).get(cv2.CAP_PROP_FPS)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                        "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p",
                        "-c:a", "copy", dst], stdin=subprocess.PIPE)
cap = cv2.VideoCapture(src); i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    dx, dy, da = corr[i]
    R = cv2.getRotationMatrix2D((W / 2, H / 2), -np.degrees(da), zoom)   # add rotation da (image coords) about the centre, scale by zoom
    R[0, 2] += dx; R[1, 2] += dy
    enc.stdin.write(cv2.warpAffine(f, R, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT).tobytes()); i += 1
enc.stdin.close(); enc.wait()
print(dst.split("/")[-1], "frames", i, "max correction", np.abs(corr[:, :2]).max(0).round(1), "px", round(float(np.degrees(np.abs(corr[:, 2]).max())), 3), "deg",
      "frames at the limit", clamped, "median inliers", int(np.median(inl)))
