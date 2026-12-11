# GRID BACKGROUND SPEC (Voltai "warped grid")
Status: PROPOSED as the only background in the system (Akshit, 11 Dec 2026: "this is sort of like the background that we'll be using if we want to use a background anywhere").
Source: voltai.com light theme, canvas `.mission__grid-canvas` (also `.team__grid-canvas`), code in the site chunk `29s2u5o1mphgf.js`, function `m()`. Screen recording: 01_intake/website_grid_cursor_recording.mkv. Stills: boards/breakdown_v1/img/site/grid_warp.jpg

## What it does
A hairline square grid. Around a focus point (the cursor) the vertices are pushed outward like a lens bulge, nearby segments darken, vertices within range get small dots, and a soft grey radial glow sits under the point. When the point moves away, vertices spring back. With no cursor, a virtual point wanders slowly on its own, so the grid is always alive.

## Numbers (site at 1440 px wide; x1.33 for a 1920 frame)
| Property | Site value | 1920 frame |
|-|-|-|
| Columns | 22 across content width (content = width minus 2 x section padding 48px). Mobile: 9, no padding | cell about 81 px |
| Rows | ceil(height / cell) + 3, starting one cell above the top | |
| Base lines | 0.5 px, ink alpha 0.18 (mobile 0.11) | 0.67 px |
| Glow | radial gradient r 280: alpha 0.06 at 0, 0.02 at 50%, 0 at edge | r 373 |
| Lit segments | segments whose midpoint is within 280: lineWidth 0.8, alpha (0.38 - base) x g^2, g = 1 - d/280; skip if alpha <= 0.01 | r 373, 1.07 px |
| Vertex dots | radius 1.5 px, within 168: alpha (1 - d/168)^2 x 0.5; skip if <= 0.02 | r 224, dot 2 px |
| Bulge | vertices within 220 of the point: pushed AWAY from it by (1 - d/220)^3 x 60 px along the radial | r 293, push 80 px |
| Spring back | outside 220: move 10% of the remaining gap per frame | |
| Point follow | focus point lerps 8% per frame toward its target | |
| Cursor hand-off | blend A toward 1 at 4%/frame while hovering, toward 0 at 2%/frame after leaving | |
| Wander | step 0.4 px/frame; heading += random(-0.075, 0.075) rad per frame; heading turns 0.08 rad when within 80 px of an edge | |
| Colour | rgba(0,0,0,a) on light. rgba(255,255,255,a) on dark | |
| Text clear zone | site cuts grid lines behind text blocks (data-grid-clear) with 32 px margin, at least 2 cells | use behind our panel text |

Site runs these per animation frame (about 60 fps). At 25 fps video, multiply per-frame rates: follow 8% -> about 18%, spring 10% -> about 22%, wander step 0.4 -> about 1 px.

## How we use it in the video (PROPOSED)
- Lives inside the side panel only (brief: never full frame).
- The focus point is driven by the animation, not a cursor: it follows the head of whatever line is drawing, or rests on the subject (the bug, the proof). Idle = wander.
- The grid-tile wipe (reference M02) flips this grid's own cells.

## Reference implementation (exact port, runs in a browser canvas)
```js
/* live grid, ported from voltai.com mission grid */
const cv=$('#grid'),ctx=cv.getContext('2d');let W=0,H=0,cols=0,rows=0,base=[],cur=[],u=-9999,v=-9999,mx=0,my=0,hov=false,A=0,wx=0,wy=0,ang=Math.random()*6.28,raf=0,init=false;
const dark=()=>{const t=document.documentElement.dataset.theme;return t?t==='dark':matchMedia('(prefers-color-scheme: dark)').matches};
const ink=a=>dark()?`rgba(255,255,255,${a})`:`rgba(0,0,0,${a})`;
const mob=()=>innerWidth<768,al=()=>mob()?.11:.18;
function layout(){const r=cv.getBoundingClientRect(),d=devicePixelRatio||1;cv.width=Math.round(r.width*d);cv.height=Math.round(r.height*d);ctx.setTransform(d,0,0,d,0,0);W=r.width;H=r.height;const pad=mob()?0:Math.max(16,W*.04),n=mob()?9:22,c=(W-2*pad)/n;cols=n+1;rows=Math.ceil(H/c)+3;base=[];cur=[];for(let i=0;i<cols;i++){base[i]=[];cur[i]=[];for(let j=0;j<rows;j++){const x=pad+i*c,y=-c+j*c;base[i][j]={x,y};cur[i][j]={x,y}}}if(!init){wx=W/2;wy=H/2;init=true}}
function seg(a,b){const x=(a.x+b.x)/2,y=(a.y+b.y)/2,d=Math.hypot(x-u,y-v);if(d>=280)return;const g=1-d/280,k=(.38-al())*g*g;if(k<=.01)return;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.strokeStyle=ink(k.toFixed(3));ctx.stroke()}
function paint(){ctx.clearRect(0,0,W,H);const gr=ctx.createRadialGradient(u,v,0,u,v,280);gr.addColorStop(0,ink(.06));gr.addColorStop(.5,ink(.02));gr.addColorStop(1,ink(0));ctx.fillStyle=gr;ctx.fillRect(0,0,W,H);ctx.lineWidth=.5;ctx.strokeStyle=ink(al());for(let j=0;j<rows;j++){ctx.beginPath();for(let i=0;i<cols;i++){const p=cur[i][j];i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y)}ctx.stroke()}for(let i=0;i<cols;i++){ctx.beginPath();for(let j=0;j<rows;j++){const p=cur[i][j];j?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y)}ctx.stroke()}ctx.lineWidth=.8;for(let j=0;j<rows;j++)for(let i=0;i<cols-1;i++)seg(cur[i][j],cur[i+1][j]);for(let i=0;i<cols;i++)for(let j=0;j<rows-1;j++)seg(cur[i][j],cur[i][j+1]);for(let i=0;i<cols;i++)for(let j=0;j<rows;j++){const p=cur[i][j],d=Math.hypot(p.x-u,p.y-v);if(d>=168)continue;const f=1-d/168,g=f*f*.5;if(g<=.02)continue;ctx.fillStyle=ink(g.toFixed(3));ctx.beginPath();ctx.arc(p.x,p.y,1.5,0,6.283);ctx.fill()}}
function step(){ang+=(Math.random()-.5)*.15;wx+=.4*Math.cos(ang);wy+=.4*Math.sin(ang);if(wx<80)ang+=.08;if(wx>W-80)ang-=.08;if(wy<80)ang+=.08;if(wy>H-80)ang-=.08;wx=Math.max(0,Math.min(W,wx));wy=Math.max(0,Math.min(H,wy));A+=hov?(1-A)*.04:(0-A)*.02;A=Math.max(0,Math.min(1,A));const tx=wx*(1-A)+mx*A,ty=wy*(1-A)+my*A;if(u<-1000){u=tx;v=ty}u+=(tx-u)*.08;v+=(ty-v)*.08;for(let i=0;i<cols;i++)for(let j=0;j<rows;j++){const b=base[i][j],c=cur[i][j],dx=b.x-u,dy=b.y-v,d=Math.hypot(dx,dy);if(d<220&&d>0){let h=1-d/220;h=h*h*h;const t=Math.atan2(dy,dx);c.x=b.x+Math.cos(t)*h*60;c.y=b.y+Math.sin(t)*h*60}else{c.x+=(b.x-c.x)*.1;c.y+=(b.y-c.y)*.1}}}
const still=matchMedia('(prefers-reduced-motion: reduce)');
function loop(){raf=0;step();paint();raf=requestAnimationFrame(loop)}
const hero=$('#top');hero.addEventListener('mousemove',e=>{const r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top;hov=true});hero.addEventListener('mouseleave',()=>hov=false);
const gridRO=new ResizeObserver(()=>{layout();if(still.matches)paint()});gridRO.observe(cv);
const gridIO=new IntersectionObserver(es=>{const on=es[es.length-1].isIntersecting;if(on&&!still.matches&&!raf)raf=requestAnimationFrame(loop);if(!on&&raf){cancelAnimationFrame(raf);raf=0}});gridIO.observe(hero);
const themeMO=new MutationObserver(()=>paint());themeMO.observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});

```
