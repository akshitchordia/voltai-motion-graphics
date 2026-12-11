// Fast frame renderer (11 Dec 2026): one headless Chrome per worker, frames captured over the DevTools protocol (no relaunch per frame).
// node cdp_render.mjs <page url without w> <first> <last> <out dir> <port> [step]
import {spawn} from 'node:child_process';import fs from 'node:fs';import path from 'node:path';import os from 'node:os';
const [url,a,b,out,port,stepArg]=process.argv.slice(2),first=+a,last=+b,step=+(stepArg||1);
const ud=fs.mkdtempSync(path.join(os.tmpdir(),'cdp'));
const ch=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--allow-file-access-from-files','--window-size=1920,1080',`--remote-debugging-port=${port}`,`--user-data-dir=${ud}`,'about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let list;for(let i=0;i<100;i++){try{list=await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();if(list.find(t=>t.type=='page'))break}catch{}await sleep(200)}
const ws=new WebSocket(list.find(t=>t.type=='page').webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
let id=0;const pend={};ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend[m.id]){pend[m.id](m);delete pend[m.id]}};
const send=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}))});
await send('Page.enable');await send('Emulation.setDeviceMetricsOverride',{width:1920,height:1080,deviceScaleFactor:+(process.env.DSF||1),mobile:false});
fs.mkdirSync(out,{recursive:true});
for(let f=first;f<=last;f+=step){const n=String(f).padStart(3,'0'),file=path.join(out,`o_${n}.png`);if(fs.existsSync(file))continue;
 const w=Math.round((f-1)/23.976*1e4)/1e4;await send('Page.navigate',{url:`${url}&w=${w}`});
 let t='';for(let i=0;i<300;i++){const r=await send('Runtime.evaluate',{expression:'document.title'});t=r.result?.result?.value||'';if(t=='done'||t.startsWith('ERR'))break;await sleep(25)}
 if(t.startsWith('ERR'))console.error(f,t);
 const s=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync(file,Buffer.from(s.result.data,'base64'))}
ws.close();ch.kill();setTimeout(()=>{try{fs.rmSync(ud,{recursive:true,force:true})}catch{}process.exit(0)},500);
