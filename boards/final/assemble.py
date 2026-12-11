# Lay every clip in manifest.json over the 1080p proxy and write one full video with the proxy audio.
# python -I assemble.py [out.mp4]   -> default boards/final/VOLTAI_full_proxy_vN.mp4 (next free N)
# Clips whose file is missing are skipped and listed. Later clips win where they overlap.
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
FPS = 24000 / 1001

def dur(f):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries',
                        'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
    return int(o) / FPS

use, miss = [], []
for c in M['clips']:
    (use if os.path.exists(c['file']) else miss).append(c)
for c in use:
    c['dur'] = dur(c['file'])
use.sort(key=lambda c: c['start'])
print('USING:')
for c in use:
    print(f"  {c['start']:8.3f} -> {c['start'] + c['dur']:8.3f}  {c['id']}")
print('MISSING (plain footage there):')
for c in miss:
    print(f"  {c['start']:8.3f}  {c['id']}  [{c['status']}]")

if len(sys.argv) > 1:
    out = sys.argv[1]
else:
    n = 1
    while os.path.exists(os.path.join(HERE, f'VOLTAI_full_proxy_v{n}.mp4')):
        n += 1
    out = os.path.join(HERE, f'VOLTAI_full_proxy_v{n}.mp4')

args = ['ffmpeg', '-v', 'error', '-stats', '-y', '-i', M['base']]
for c in use:
    args += ['-i', c['file']]
fl, last = [], '0:v'
for k, c in enumerate(use, 1):
    s, e = c['start'], c['start'] + c['dur']
    fl.append(f"[{k}:v]scale=1920:1080,setpts=PTS-STARTPTS+{s}/TB[c{k}]")
    fl.append(f"[{last}][c{k}]overlay=eof_action=pass:enable='between(t,{s:.4f},{e - 0.001:.4f})'[v{k}]")
    last = f'v{k}'
args += ['-filter_complex', ';'.join(fl), '-map', f'[{last}]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'medium',
         '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '24000/1001', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]
subprocess.run(args, check=True)
print('WROTE', out)
