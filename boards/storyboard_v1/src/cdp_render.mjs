// Fast frame renderer: one headless Chrome, N tabs, frames captured over the DevTools protocol.
// node cdp_render.mjs "<url with {F}>" <outdir> <from> <to> [tabs]
import {spawn} from 'node:child_process';import fs from 'node:fs';
const [,,tpl,out,from,to,tabsArg]=process.argv;const TABS=+(tabsArg||6);fs.mkdirSync(out,{recursive:true});
const port=9300+Math.floor(Math.random()*600),ud=`C:/Users/chord/AppData/Local/Temp/claude/s/455070121690/scratchpad/cdp_${port}`;
const ch=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new',`--remote-debugging-port=${port}`,'--disable-gpu','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows','--hide-scrollbars','--force-device-scale-factor=1','--allow-file-access-from-files',`--user-data-dir=${ud}`,'--window-size=1920,1080','about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let ok=false;for(let i=0;i<100&&!ok;i++){try{await fetch(`http://127.0.0.1:${port}/json/version`);ok=true}catch{await sleep(150)}}
async function tab(){const t=await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`,{method:'PUT'})).json();const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
 let id=0;const pend={};ws.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&pend[d.id]){pend[d.id](d);delete pend[d.id]}};
 const send=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}))});
 await send('Emulation.setDeviceMetricsOverride',{width:1920,height:1080,deviceScaleFactor:1,mobile:false});return send}
const frames=[];if(from.includes(','))frames.push(...from.split(',').map(Number));else for(let f=+from;f<=+to;f++)frames.push(f);let errs=0;const t0=Date.now();
await Promise.all(Array.from({length:TABS},async()=>{const send=await tab();while(frames.length){const f=frames.shift();await send('Page.navigate',{url:tpl.replace('{F}',f)});
 let title='';for(let i=0;i<300;i++){await sleep(25);const r=await send('Runtime.evaluate',{expression:'document.title'});title=r.result?.result?.value||'';if(title=='done'||title.startsWith('ERR'))break}
 if(title!='done'){errs++;console.log('frame',f,title)}
 const s=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync(`${out}/o_${String(f).padStart(3,'0')}.png`,Buffer.from(s.result.data,'base64'))}}));
console.log('rendered',+to-+from+1,'frames in',((Date.now()-t0)/1000).toFixed(1),'s, errors',errs);ch.kill();process.exit(0);
