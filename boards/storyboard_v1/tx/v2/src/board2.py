rows=[
("X","1 · Transition: grid flip × bit wash (TA + TD)","0:57.20 → 0:58.45 · 30 f · full screen · simulation → formal",
 "TA's grid flip with TD's bits. The site grid's cells turn white in a diagonal wave, and every tile on the moving front carries green 0/1 bits with a green hairline, so the wave reads as a bit wash. On white, <b>Formal methods</b> forms the way 'The team' did in TD: each letter is a little cluster of green bits first, then it resolves to ink, out of order. The tiles leave the other way, and the last bits ride the trailing tiles.",
 ["0:57.25 grid on, first bit tiles","0:57.45 wave: white + bit front","0:57.70 word as bits","0:57.95 'Formal methods' resolved","0:58.25 tiles + bits leave"],["57.25","57.45","57.7","57.95","58.25"]),
("H","2 · Hook transition: she stays, the world flips","0:11.30 → 0:12.55 · 30 f · full screen · right after 'hardware superintelligence.'",
 "The same grid × bits wave, but her clean cut-out stays in front the whole time, so the hallway turns to white tiles <i>behind</i> her while she keeps talking and moving. Her word <b>superintelligence</b> forms from bits as one huge line behind her head (magazine-cover depth), with HARDWARE in mono above it. The tiles bring the hallway back and she never leaves the frame. It sits in the 1.3 s gap before 'Now, getting there…', and MG01's name tag (0:03–0:11) ends just before it.",
 ["0:11.30 hallway, grid on","0:11.50 tiles flip behind her","0:11.80 bits behind her head","0:12.10 'superintelligence'","0:12.45 hallway returns"],["11.3","11.5","11.8","12.1","12.45"]),
("W14","4 · Window style on MG14 · ten bugs, one ECO","3:19.11 → 3:26.0 · left window, canvas on the right",
 "From C1. Her shot shrinks into the window ('Recently'), a trace runs to a big hairline chip, SIGN-OFF DESIGN, with a green ✓ SIGNED OFF. On '10', ten red bugs land in the chip one by one (2 frames apart) while the counter counts to 10; on 'bugs' the tick goes red and SIGNED OFF is struck through. On 'ECO' a green ECO box drops out of the chip and widens into ENGINEERING CHANGE ORDER.",
 ["3:19.40 shot shrinks","3:20.60 'with a customer', trace","3:22.70 '10 bugs'","3:24.00 'sign-off design'","3:25.40 'ECO'"],["199.4","200.6","202.7","204.0","205.4"]),
("W15","5 · Window style on MG15 · months (same canvas)","3:26.0 → 3:33.6 · camera pans down, her window stays",
 "The camera pans down the same canvas and MG14 fades to 20% above. A second, smaller POST-SILICON chip arrives on her trace, one red <b>bug</b> lands in it on 'post-silicon bug', and from 'customers' a long grey CUSTOMER DEBUGGING bar grows until it stops on <b>months</b>. The default for OPEN Q6 is a short green BITLEVEL segment at the start of the bar, with no number (not her words). Then the window grows back to full frame.",
 ["3:26.20 pan down","3:28.90 'post-silicon bug'","3:30.40 'customers'","3:32.50 'debugging for…'","3:33.40 'months' + bitlevel"],["206.2","208.9","210.4","212.5","213.4"]),
]
place=[("11.8","0:11.30","superintelligence","HOOK · with her cut-out (row 2)","REC"),
("40.5","0:39.6","Simulation","kitchen, 2.9 s silence before 'For functional correctness'","OPTIONAL"),
("57.5","0:57.20","Formal methods","she walks between rooms, back to camera, 3.2 s silence (row 1)","REC"),
("84.0","1:24.0","Doesn't scale","walks out to the patio, back to camera, 9 s pause before 'traditional formal doesn't scale' (MG07 starts 1:27.6)","REC"),
("106.0","1:45.9","Three ways","after the bitlevel reveal (MG08 ends 1:46.1), 3 s silence before 'three very specific ways'","REC"),
("135.8","2:15.0","02 · Datapaths","turns away; card carries her words 'the second one is…' (light version, chapter index)","OPTIONAL"),
("153.2","2:32.9","03 · Liveness","chapter 3, she speaks through it (light version, chapter index)","OPTIONAL"),
("181.9","3:01.60","In production","walks through the gate, 3.5 s silence","REC"),
("228.0","3:46.0","AI-generated silicon","6.4 s pause before 'AI is getting better at designing chips'","OPTIONAL"),
("257.3","4:17.00","The team","walks onto the tennis court, 2 s silence","REC")]
h=['''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:G;src:url('file:///C:/Users/chord/AppData/Local/Microsoft/Windows/Fonts/Geist-VariableFont_wght.ttf');font-weight:100 900}
body{margin:0;background:#F7F7F5;font-family:G,sans-serif;color:#0C0C0C;width:2600px;padding:44px 40px 40px;box-sizing:border-box}
h1{font-weight:500;font-size:44px;margin:0}.sub{color:#666;font-size:22px;margin:10px 0 24px;line-height:1.4}
.row{display:flex;gap:16px;margin-bottom:30px;align-items:flex-start}.l{width:560px;flex:none;padding-right:16px}
.l h2{font-size:27px;font-weight:600;margin:0 0 6px}.t{font:15px Consolas,monospace;color:#0A7A53;margin-bottom:10px;line-height:1.4}
.l p{font-size:18px;line-height:1.45;margin:0 0 8px;color:#333}.f{width:376px;flex:none}.f img{width:376px;display:block;border:1px solid #ddd}.c{font-size:14px;color:#555;margin-bottom:6px;height:18px}
.pl{display:flex;flex-wrap:wrap;gap:14px}.p{width:376px;font-size:15px;color:#333;line-height:1.35}.p img{width:376px;display:block;border:1px solid #ddd;margin-bottom:6px}
.tag{font:13px Consolas,monospace;padding:2px 6px;border:1px solid}.rec{color:#0A7A53;border-color:#0A7A53}.opt{color:#888;border-color:#bbb}
</style></head><body>
<h1>Transitions + window style · storyboard v2</h1>
<div class="sub">Akshit's notes on v1: keep the grid flip but use the bit-wash type (TA + TD), add a hook transition with her cut-out in frame, mask her out properly, try the C1 window on MG14 and MG15, and work out where transitions go. All on her real frames, words and timings. Pick per row: keep / change / cut. Videos come after.</div>''']
def row(k,t,tm,d,caps,ts):
  h.append(f'<div class="row"><div class="l"><h2>{t}</h2><div class="t">{tm}</div><p>{d}</p></div>')
  for c,s in zip(caps,ts):h.append(f'<div class="f"><div class="c">{c}</div><img src="../stills/{k}_{s}.png"></div>')
  h.append('</div>')
row(*rows[0]);row(*rows[1])
h.append('''<div class="row"><div class="l"><h2>3 · Her cut-out, fixed</h2><div class="t">why her head kept clipping in C1, and the new matte</div>
<p><b>Two causes.</b> (1) C1 only let her head rise 80 px above the window, so any time she stood taller her head was cut flat. Now her whole head is free above the frame. (2) The old model (u2net) gave a soft blob around her hair. The new one (BiRefNet portrait) keeps her real curls, plus a 1 px choke, a soft feather and edge colour clean-up, so no grey halo shows on white.</p>
<p style="color:#777">Cost: no GPU on this machine, so it is about 30 s a frame. A 7 s window shot is 170 frames, about 1.5 h, run in the background.</p></div>
<div class="f" style="width:560px"><div class="c">old C1: head flat-cut at the top</div><img style="width:420px" src="../stills/old_clip.jpg"></div>
<div class="f" style="width:560px"><div class="c">new: whole head free, clean edge</div><img style="width:420px" src="../stills/new_clip.jpg"></div>
<div class="f" style="width:740px"><div class="c">hair edge: old (left) vs new (right)</div><img style="width:740px" src="../stills/mask_cmp.jpg"></div></div>''')
row(*rows[2]);row(*rows[3])
h.append('<div class="row"><div class="l"><h2>6 · Where transitions go</h2><div class="t">rule: only at a chapter change, only where she walks, turns away or pauses, never over a locked MG</div><p>Ten places fit the rule. I recommend <b>six</b> (green), so the move stays special: about one a minute. All six use the same family (grid flip × bits), with the hook as the one version where she stays in frame. The card word is always her own word for the chapter. The OPTIONAL ones could be a lighter version: just the bit-front tiles and a mono chapter index, no full white.</p></div><div class="pl" style="width:1960px">')
for f,tm,w,why,tag in place:
  h.append(f'<div class="p"><img src="../place/p_{f}.jpg"><span class="tag {"rec" if tag=="REC" else "opt"}">{tag}</span> <b>{tm}</b> · “{w}”<br>{why}</div>')
h.append('</div></div></body></html>')
open('C:/VOLTAI/boards/storyboard_v1/tx/v2/src/board2.html','w',encoding='utf-8').write(''.join(h))
