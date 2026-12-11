# Find where a full-frame clip sits on the new base: match its first frames to the proxy (64x36 grey, MSE), frame-exact.
import sys,subprocess,numpy as np
P='C:/VOLTAI/base_proxy/final_proxy_1080p.mp4';FPS=24000/1001
def frames(src,ss=None,t=None,n=None):
    cmd=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss is not None else [])+['-i',src]+(['-t',str(t)] if t else [])+(['-frames:v',str(n)] if n else [])+['-vf','scale=64:36,format=gray','-f','rawvideo','-']
    b=subprocess.run(cmd,capture_output=True).stdout;return np.frombuffer(b,np.uint8).reshape(-1,36,64).astype(float)
clip,exp=sys.argv[1],float(sys.argv[2]);c=frames(clip,n=6);lo=max(0,exp-12);p=frames(P,ss=lo,t=24)
best=min(range(len(p)-6),key=lambda k:((p[k:k+6]-c)**2).mean())
err=((p[best:best+6]-c)**2).mean();start=round(lo+best/FPS,3)
print(f'{clip.split("/")[-1]} start {start} (err {err:.1f})')
