# Builds mg12/MG12a_four_options_v1.jpg and mg12/MG12b_four_options_v1.jpg from mg12/stills (rendered by src/sb12_render.sh).
# Same layout as mg10/MG10_four_options_v1.jpg. Times are new-base (BASE_v2.md).
from PIL import Image, ImageDraw, ImageFont
import textwrap
ROOT = 'C:/VOLTAI/boards/storyboard_v1/mg12/'
FONT = 'C:/Users/chord/AppData/Local/Microsoft/Windows/Fonts/Geist-VariableFont_wght.ttf'
def F(sz, wt=400):
    f = ImageFont.truetype(FONT, sz)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f

BOARDS = {
 '12a': dict(
  title='MG12a · Safety vs liveness · 2:40.5 to 2:48.4 (new base) · four options',
  sub='Storyboard only. Her real lines, real timings, her frames from the new proxy. Graphic on the right (the door sits behind it). Pick one, or mix.',
  keys=['2:40.9 "What safety proves"', '2:42.8 "nothing bad ever happens"', '2:45.6 "what liveness proves is something good"', '2:47.6 "will eventually happen"'],
  rows=[
   ('A · Two loops, one canvas', 'A run laps a ring of states. Safety: a red "bad" state waits outside; the run laps forever and never takes the edge to it. On "liveness" the camera travels down: safety shrinks to the top and a second ring opens with a green exit. The run leaves and lands on green.', 'Ref: Hermes one-take camera (R66-R70), bolt status line to check (R10).'),
   ('B · Every run, through time', 'Runs are lines moving right through time. Safety: no line ever enters the red band, all the way out to infinity. Liveness: every line wanders, then each one touches the green line, the last one late. That late touch is "eventually".', 'Ref: line chart labelled at the ends (R29), slope chart with one hero line (R36).'),
   ('C · The floor, partly behind her', 'The MG05 test floor comes back in 3D. Safety: the bad tile is fenced off and the run loops around it, again and again. Liveness: the floor turns, a green tile sits far off, the run wanders and lands, and the tile rises.', 'Ref: MG05 floor (LOCKED), Hermes climb (R66-R70).'),
   ('D · Always and eventually', 'The two operators of the real logic (the box "always not bad" and the diamond "eventually good"). A scanner checks every step out to infinity, then passes plain steps until one far step turns green. Her key words land big: "nothing bad", "eventually" (letter by letter in motion).', 'Ref: Vercel type-spec lines (W2), bolt scanner slab (pick 2), Pause word highlight (R52).'),
  ]),
 '12b': dict(
  title='MG12b · Deadlocks, livelocks, starvation · 2:48.4 to 3:00.2 (new base) · four options',
  sub='Storyboard only. Her real lines, real timings, her frames from the new proxy. Same right side as MG12a, so the two read as one canvas. Pick one, or mix.',
  keys=['2:52.1 "deadlocks"', '2:53.6 "livelocks"', '2:54.7 "starvation"', '2:59.6 "as well as it can scale safety"'],
  rows=[
   ('A · One spine, three rows', 'Each problem lands on her word as a row on one hairline spine, with a small working drawing: two waiting on each other, a dot that shuffles forever, a queue where one is never served. Earlier rows dim. At the end all three tick green, and two equal green bars (Safety, Liveness) reach the same mark.', 'Ref: Pause step list with a spine (R82), bolt stepper (R06). Pick 9 in the reference doc.'),
   ('B · One shape, three failures', 'One drawing morphs on her words: two processes and two locks jam in a red cycle; the same two shuffle side to side forever; they become four requesters at one resource, and D is never served. At the end the proof serves everyone: "Every request, eventually served", Safety and Liveness both ticked.', 'Ref: Vercel shape-grammar morph (R24, wild card W3).'),
   ('C · On the chip (network-on-chip)', 'Real hardware: a 3 × 3 router mesh in 3D. Four packets each wait on the next (deadlock); one packet bounces and never reaches its destination (livelock); one router\'s packet never gets through while others pass (starvation). On "scales" the mesh grows and turns green.', 'Ref: Hermes circuit city (R69), MG07 growth callback.'),
   ('D · Words that do what they mean', 'Kinetic type: DEAD and LOCK slam together and jam; LIVELOCK shudders side to side; STARVATIO waits for its last letter, which never arrives. Then Liveness and Safety stand the same size, both green: bitlevel scales both. Every word comes in letter by letter.', 'Ref: bolt strike and rewrite (R12), Krea word into line (R64); your letter-by-letter rule.'),
  ]),
}

for m, B in BOARDS.items():
    W, H = 2600, 1370
    im = Image.new('RGB', (W, H), (246, 246, 243)); d = ImageDraw.Draw(im)
    d.text((30, 26), B['title'], font=F(38, 600), fill=(17, 17, 17))
    d.text((30, 76), B['sub'], font=F(21), fill=(110, 110, 110))
    tw, th, x0, y0, gap = 480, 270, 590, 150, 14
    for i, k in enumerate(B['keys']):
        d.text((x0 + i * (tw + gap), y0 - 30), k, font=F(17), fill=(60, 60, 60))
    for r, (name, desc, ref) in enumerate(B['rows']):
        y = y0 + r * (th + 28)
        d.text((30, y + 2), name, font=F(25, 600), fill=(17, 17, 17))
        yy = y + 42
        for line in textwrap.wrap(desc, 58):
            d.text((30, yy), line, font=F(18), fill=(55, 55, 55)); yy += 25
        yy += 6
        for line in textwrap.wrap(ref, 60):
            d.text((30, yy), line, font=F(16), fill=(10, 122, 83)); yy += 22
        o = 'ABCD'[r]
        for k in range(4):
            st = Image.open(f'{ROOT}stills/MG{m}_{o}_k{k+1}.png').convert('RGB').resize((tw, th), Image.LANCZOS)
            im.paste(st, (x0 + k * (tw + gap), y))
    im.save(f'{ROOT}MG{m}_four_options_v1.jpg', quality=90)
    print('saved', m)
