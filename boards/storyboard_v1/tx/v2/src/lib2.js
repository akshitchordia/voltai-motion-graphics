/* bitsWord, tiles, tileClip, tileFronts, alphaBox: copied from v2.html */
/* bits-into-word (from TD): each letter is first a 3x3 cluster of green 0/1, then resolves to ink */
function bitsWord(str,cx,y,px,u0,u1,u,seed,opt={}){const tr=opt.track||-2;font(px,opt.wt||300);let w=0;for(const ch of str)w+=ctx.measureText(ch).width+tr;let x=opt.align==='l'?cx:cx-w/2;const r=rng(seed);
  for(let i=0;i<str.length;i++){const ch=str[i],cw=ctx.measureText(ch).width,ur=u1+r()*(opt.spread||.2),a=cl((u-ur)/.06),b=cl((u-u0-r()*.05)/.05)*(1-a);
    if(ch!==' '&&b>0){const bp=Math.round(px*.37);font(bp,400,MONO);const rr=rng(i*31+I*7);ctx.fillStyle=opt.bit||GRN;for(let p=0;p<3;p++)for(let k=0;k<3;k++){ctx.globalAlpha=b*(.4+.6*rr());ctx.fillText(rr()<.5?'0':'1',x+p*cw/3,y-px*.62+k*bp*1.15)}ctx.globalAlpha=1}
    if(a>0){ctx.save();ctx.globalAlpha=a;ctx.filter=`blur(${(1-a)*6}px)`;font(px,opt.wt||300);ctx.fillStyle=opt.col||INK;ctx.fillText(ch,x,y);ctx.restore()}
    font(px,opt.wt||300);x+=cw+tr}return x}
/* grid-flip tiles with a bit-wash front: tiles turning white carry green bits */
function tiles(u,cfg){const c=cfg.c,ox=(W%c)/2,oy=(H%c)/2,cols=Math.ceil(W/c),rows=Math.ceil(H/c),tin=cl((u-cfg.in0)/cfg.inD),tout=cl((u-cfg.out0)/cfg.outD),T=[];
  for(let i=-1;i<=cols;i++)for(let j=-1;j<=rows;j++){const d=(i+j+2)/(cols+rows+2),d2=((cols-i)+(rows-j))/(cols+rows+2);
    const pin=cl((tin*1.6-d)/.6),pout=cl((tout*1.6-d2)/.6),p=EIO(pin)*(1-EIO(pout));if(p>0||(pin>0&&pin<1))T.push({x:ox+i*c,y:oy+j*c,p,front:(pin>0&&pin<1)||(pout>0&&pout<1),i,j})}
  return {T,c}}
function tileClip(TT){const c=TT.c;ctx.beginPath();TT.T.forEach(o=>{const s=c*o.p;if(s>0)ctx.rect(o.x+(c-s)/2,o.y+(c-s)/2,s,s)})}
function tileFronts(TT){const c=TT.c;TT.T.forEach(o=>{if(!o.front)return;const s=c*Math.max(o.p,.35),r=rng(o.i*97+o.j*13+I*5);
  ctx.save();ctx.strokeStyle=GRN;ctx.globalAlpha=.75*(1-o.p*.6);ctx.lineWidth=1.3;ctx.strokeRect(o.x+(c-s)/2,o.y+(c-s)/2,s,s);
  font(Math.round(c*.2),400,MONO);ctx.fillStyle=o.p>.5?GRN:GRNF;for(let a=0;a<3;a++)for(let b=0;b<2;b++){ctx.globalAlpha=(.35+.65*r())*(1-o.p*.5);ctx.fillText(r()<.5?'0':'1',o.x+c*.2+a*c*.24,o.y+c*.42+b*c*.26)}ctx.restore()})}

/* her clean cut-out (RGBA png, frame-aligned) */
function alphaBox(C){const c=document.createElement('canvas');c.width=W/4;c.height=H/4;const x=c.getContext('2d');x.drawImage(C,0,0,W/4,H/4);const d=x.getImageData(0,0,W/4,H/4).data;let x0=1e9,x1=-1,y0=1e9,y1=-1;
  for(let j=0;j<H/4;j++)for(let i=0;i<W/4;i++)if(d[(j*W/4+i)*4+3]>128){x0=Math.min(x0,i);x1=Math.max(x1,i);y0=Math.min(y0,j);y1=Math.max(y1,j)}
  let sx=0,n=0;for(let j=y0;j<y0+(y1-y0)*.12;j++)for(let i=x0;i<=x1;i++)if(d[(j*W/4+i)*4+3]>128){sx+=i;n++}return{x0:x0*4,x1:x1*4,y0:y0*4,y1:y1*4,hx:sx/n*4,bh:(y1-y0)*4}}

