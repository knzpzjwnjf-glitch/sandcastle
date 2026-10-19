process.env.NODE_PATH='/opt/node22/lib/node_modules';require('module')._initPaths();
const {chromium}=require('playwright');
(async()=>{
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1169,height:1654}});
  await p.goto('file:///home/user/sandcastle/locandina-sics/poster.html',{waitUntil:'networkidle'});
  await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
  const sel=['.head','.rule','.kick','h1','.sub','.date','.hero','.card','.lead','.kit','.kit .row','.venue','.foot'];
  const r=await p.evaluate(ss=>ss.map(s=>{
    const e=document.querySelector(s); if(!e) return [s,'MISSING'];
    const b=e.getBoundingClientRect();
    return [s, Math.round(b.top), Math.round(b.bottom), Math.round(b.left), Math.round(b.right)];
  }),sel);
  const leadLines = await p.evaluate(()=>{
    const e=document.querySelector('.lead');
    const r=document.createRange(); r.selectNodeContents(e);
    return r.getClientRects().length;
  });
  for(const x of r) console.log(String(x[0]).padEnd(11), 'y', String(x[1]).padStart(5),'→',String(x[2]).padStart(5),
                                '   x', String(x[3]).padStart(5),'→',String(x[4]).padStart(5));
  console.log('lead line-boxes:', leadLines);
  await b.close();
})();
