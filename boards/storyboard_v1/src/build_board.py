# Builds boards/storyboard_v1/index.html from src/board.html with every still and both videos embedded,
# so the page works anywhere (published artifact, app browser pane, offline). Rule from memory.md, 11 Dec 2026.
import base64, glob, json, os, sys
root = sys.argv[1]
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
imgs = {os.path.basename(f)[:-4]: 'data:image/jpeg;base64,' + b64(f) for f in sorted(glob.glob(os.path.join(root, 'jpg', '*.jpg')))}
cam = 'data:video/mp4;base64,' + b64(os.path.join(root, 'anim', 'CL_formal_camera_v1.mp4'))
flat = 'data:video/mp4;base64,' + b64(os.path.join(root, '..', 'directions_v2', 'anim', 'CL_formal_test_v1.mp4'))
vid = {'MG01': 'data:video/mp4;base64,' + b64(os.path.join(root, 'anim', 'MG01_nametag_v1_board.mp4')),
       'MG03': 'data:video/mp4;base64,' + b64(os.path.join(root, 'mg03', 'MG03_B_behind3d_v3_board.mp4')),   # MG03 LOCKED 11 Dec 2026
       'MG05': 'data:video/mp4;base64,' + b64(os.path.join(root, 'mg05', 'MG05_testfield_v2_board.mp4')),   # MG05 LOCKED 11 Dec 2026
       'MG07': 'data:video/mp4;base64,' + b64(os.path.join(root, 'mg07', 'MG07_C_v2_board.mp4')),   # MG07 LOCKED 11 Dec 2026
       'MG06': 'data:video/mp4;base64,' + b64(os.path.join(root, 'mg06', 'MG06_F_v2_board.mp4')),   # MG06 LOCKED 11 Dec 2026
       'MG08': 'data:video/mp4;base64,' + b64(os.path.join(root, 'mg08', 'MG08_CB_board.mp4'))}   # MG08 LOCKED 11 Dec 2026
html = open(os.path.join(root, 'src', 'board.html'), encoding='utf-8').read()
assert html.count('<script>\n{') == 1
html = html.replace('<script>\n{', '<script>window.IMG=' + json.dumps(imgs) + ';window.VID_CAM=' + json.dumps(cam) + ';window.VID_FLAT=' + json.dumps(flat) + ';window.VID=' + json.dumps(vid) + '</script>\n<script>\n{', 1)
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(html)
print(len(imgs), 'images + 2 videos,', round(len(html) / 1e6, 2), 'MB')
