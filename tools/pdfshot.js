const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs=require('fs'),path=require('path');
(async()=>{
 const [dir,outp]=process.argv.slice(2);
 const idx=JSON.parse(fs.readFileSync(path.join(dir,'project/deck.json'),'utf8'));
 const css=fs.readFileSync(path.join(dir,'project/deck.css'),'utf8');
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--no-sandbox']});
 const p=await b.newPage({viewport:{width:1920,height:1080}});
 let n=0;
 for(const id of idx.order){ n++;
  let h=fs.readFileSync(path.join(dir,'project/slides',id+'.html'),'utf8');
  const fl=`@font-face{font-family:'ZCOOL KuaiLe';src:url(file:///home/claude/vendor/fonts/zk/package/files/zcool-kuaile-chinese-simplified-400-normal.woff2)}`;
  await p.setContent(`<html><head><style>${fl} html,body{margin:0} section{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden} aside{display:none} .fragment{opacity:1!important;visibility:visible!important} .hwfill .ans{visibility:hidden!important} ${css}</style></head><body>${h}</body></html>`);
  await p.waitForTimeout(150);
  const r=await p.evaluate(()=>{const s=document.querySelector('section');let m=0;s.querySelectorAll('*').forEach(e=>{if(e.closest('aside'))return;const b=e.getBoundingClientRect();if(b.height>0)m=Math.max(m,b.bottom)});return Math.round(m)});
  await p.screenshot({path:`${outp}-${String(n).padStart(2,'0')}.png`});
  console.log(n,id,r, r>952?'OVER':'');
 }
 await b.close();
})();
