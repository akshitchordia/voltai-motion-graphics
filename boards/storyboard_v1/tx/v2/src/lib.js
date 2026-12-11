/* shared helpers, copied from tx/src/anim.html */
var SANS="'GeistL',sans-serif",MONO="'Space Mono',Consolas,monospace";
const INK='#0C0C0C',BODY='#444444',GREY='#9A9A9A',GRN='#0A7A53',GRNF='#2FB283',RED='#B9472F';
const cl=x=>Math.max(0,Math.min(1,x)),lerp=(a,b,u)=>a+(b-a)*u;
const EO=x=>1-Math.pow(1-cl(x),3),EIO=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const CAM=(()=>{const B=(a,b)=>1-3*b+3*a,C=(a,b)=>3*b-6*a,D=a=>3*a,f=(u,a,b)=>((B(a,b)*u+C(a,b))*u+D(a))*u,d=(u,a,b)=>3*B(a,b)*u*u+2*C(a,b)*u+D(a);return x=>{x=cl(x);let u=x;for(let k=0;k<8;k++){const e=f(u,.7,.2)-x;u-=e/(d(u,.7,.2)||1e-6)}return f(u,0,1)}})(); // locked camera curve (.7,0,.2,1)
function rng(seed){let a=seed>>>0;return()=>{a=a+0x6D2B79F5|0;let x=Math.imul(a^a>>>15,1|a);x=x+Math.imul(x^x>>>7,61|x)^x;return((x^x>>>14)>>>0)/4294967296}}
const img=s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=s});
const pad=n=>String(n).padStart(3,'0');
function grid(o){const c=o.cell||81,ink=o.ink||'0,0,0',base=o.base==null?.18:o.base,A=o.alpha==null?1:o.alpha,fx=o.fx,fy=o.fy,push=o.push==null?80:o.push;
  const ox=o.ox==null?((W%c)/2):o.ox,oy=o.oy==null?((H%c)/2):o.oy,cols=Math.ceil(W/c)+3,rows=Math.ceil(H/c)+3,P=[];if(A<=0)return;
  const i0=Math.floor(ox/c)+1,j0=Math.floor(oy/c)+1;
  for(let i=0;i<cols;i++){P[i]=[];for(let j=0;j<rows;j++){let x=ox+(i-i0)*c,y=oy+(j-j0)*c;
    if(fx!=null){const dx=x-fx,dy=y-fy,d=Math.hypot(dx,dy),r=293*Math.max(1,c/81);if(d<r&&d>0){const h=Math.pow(1-d/r,3);x+=dx/d*h*push;y+=dy/d*h*push}}P[i][j]={x,y}}}
  ctx.save();
  if(fx!=null){const g=ctx.createRadialGradient(fx,fy,0,fx,fy,373);g.addColorStop(0,`rgba(${ink},${.06*A})`);g.addColorStop(.5,`rgba(${ink},${.02*A})`);g.addColorStop(1,`rgba(${ink},0)`);ctx.fillStyle=g;ctx.fillRect(0,0,W,H)}
  ctx.lineWidth=.67;ctx.strokeStyle=`rgba(${ink},${base*A})`;
  for(let j=0;j<rows;j++){ctx.beginPath();for(let i=0;i<cols;i++){const p=P[i][j];i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y)}ctx.stroke()}
  for(let i=0;i<cols;i++){ctx.beginPath();for(let j=0;j<rows;j++){const p=P[i][j];j?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y)}ctx.stroke()}
  if(fx!=null){ctx.lineWidth=1.07;const seg=(a,b)=>{const d=Math.hypot((a.x+b.x)/2-fx,(a.y+b.y)/2-fy);if(d>=373)return;const g=1-d/373,k=(.38-base)*g*g*A;if(k<=.01)return;ctx.strokeStyle=`rgba(${ink},${k})`;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke()};
    for(let i=0;i<cols;i++)for(let j=0;j<rows;j++){if(i<cols-1)seg(P[i][j],P[i+1][j]);if(j<rows-1)seg(P[i][j],P[i][j+1]);const p=P[i][j],d=Math.hypot(p.x-fx,p.y-fy);if(d<224){const f=1-d/224;ctx.fillStyle=`rgba(${ink},${f*f*.5*A})`;ctx.beginPath();ctx.arc(p.x,p.y,2,0,6.283);ctx.fill()}}}
  ctx.restore()}
function font(px,wt=300,fam=SANS){ctx.font=`${wt} ${px}px ${fam}`}
function letters(str,x,y,px,wt,col,n,opt={}){font(px,wt,opt.fam||SANS);let cx=x;const tr=opt.track||0;
  if(opt.align==='c'){let w=0;for(const ch of str)w+=ctx.measureText(ch).width+tr;cx=x-w/2}
  for(let i=0;i<str.length;i++){const ch=str[i],w=ctx.measureText(ch).width,a=cl(n-i);if(a>0){ctx.save();ctx.globalAlpha=a*(opt.alpha==null?1:opt.alpha);if(a<1)ctx.filter=`blur(${(1-a)*6}px)`;ctx.fillStyle=col;ctx.fillText(ch,cx,y+(1-a)*10);ctx.restore()}cx+=w+tr}return cx}
function textW(str,px,wt,fam=SANS,tr=0){font(px,wt,fam);return ctx.measureText(str).width+tr*str.length}
function mono(str,x,y,px,col,alpha=1,align='l',n=999){ctx.save();font(px,400,MONO);ctx.fillStyle=col;const tr=px*.08;let w=0;for(const ch of str)w+=ctx.measureText(ch).width+tr;let cx=align==='c'?x-w/2:align==='r'?x-w:x;let k=0;
  for(const ch of str){const a=cl(n-k);if(a>0){ctx.globalAlpha=alpha*a;ctx.fillText(ch,cx,y)}cx+=ctx.measureText(ch).width+tr;k++}ctx.restore();return w}
function ticks(x,y,w,h,col,len=14,lw=1.4,a=1){ctx.save();ctx.globalAlpha=a;ctx.strokeStyle=col;ctx.lineWidth=lw;ctx.beginPath();[[x,y,1,1],[x+w,y,-1,1],[x,y+h,1,-1],[x+w,y+h,-1,-1]].forEach(([p,r,sx,sy])=>{ctx.moveTo(p+sx*len,r);ctx.lineTo(p,r);ctx.lineTo(p,r+sy*len)});ctx.stroke();ctx.restore()}
function dot(x,y,r,col,a=1){ctx.save();ctx.globalAlpha=a;ctx.fillStyle=col;ctx.beginPath();ctx.arc(x,y,r,0,6.283);ctx.fill();ctx.restore()}
function plate(im,s=1,px=W/2,py=H/2,blur=0,tx=px,ty=py){ctx.save();if(blur>.3)ctx.filter=`blur(${blur}px)`;ctx.translate(tx,ty);ctx.scale(s,s);ctx.translate(-px,-py);ctx.drawImage(im,0,0,W,H);ctx.restore()}
function bitsCol(x,y0,y1,px,col,a,seed){if(a<=0)return;const r=rng(seed);font(px,400,MONO);ctx.save();ctx.fillStyle=col;for(let y=y0;y<y1;y+=px*1.15){ctx.globalAlpha=a*(.3+.7*r());ctx.fillText(r()<.5?'0':'1',x,y)}ctx.restore()}
function mixHex(a,b,m){const p=h=>[1,3,5].map(k=>parseInt(h.substr(k,2),16)),A=p(a),B=p(b);return`rgb(${A.map((v,k)=>Math.round(lerp(v,B[k],m))).join(',')})`}

