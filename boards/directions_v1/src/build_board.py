# Builds boards/directions_v1/index.html from src/board.html with every still embedded,
# so the page works anywhere (published artifact, browser pane, offline).
import base64, glob, json, os, sys
root = sys.argv[1]
imgs = {}
for f in sorted(glob.glob(os.path.join(root, 'jpg', '*.jpg'))):
    imgs[os.path.basename(f)[:-4]] = 'data:image/jpeg;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
html = open(os.path.join(root, 'src', 'board.html'), encoding='utf-8').read()
tag = '<script>window.IMG=' + json.dumps(imgs) + '</script>\n<script>\n{'
assert html.count('<script>\n{') == 1
html = html.replace('<script>\n{', tag, 1)
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(html)
print(len(imgs), 'images,', round(len(html) / 1e6, 2), 'MB')
