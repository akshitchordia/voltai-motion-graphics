# Builds boards/directions_v2/index.html from src/board.html with every still and the test video embedded,
# so the page works anywhere (published artifact, app browser pane, offline). Rule from memory.md, 11 Dec 2026.
import base64, glob, json, os, sys
root = sys.argv[1]
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
imgs = {os.path.basename(f)[:-4]: 'data:image/jpeg;base64,' + b64(f) for f in sorted(glob.glob(os.path.join(root, 'jpg', '*.jpg')))}
vids = {k: 'data:video/mp4;base64,' + b64(os.path.join(root, 'anim', k + '_formal_test_v1.mp4')) for k in ('CL', 'C1')}
html = open(os.path.join(root, 'src', 'board.html'), encoding='utf-8').read()
assert html.count('<script>\n{') == 1
html = html.replace('<script>\n{', '<script>window.IMG=' + json.dumps(imgs) + ';window.VID_CL=' + json.dumps(vids['CL']) + ';window.VID_C1=' + json.dumps(vids['C1']) + '</script>\n<script>\n{', 1)
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(html)
print(len(imgs), 'images + video,', round(len(html) / 1e6, 2), 'MB')
