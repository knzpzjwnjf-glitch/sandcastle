process.env.NODE_PATH='/opt/node22/lib/node_modules';require('module')._initPaths();
const {chromium}=require('playwright');
const URL='file:///home/user/sandcastle/locandina-sics/poster.html';
(async()=>{
  const b=await chromium.launch();
  // A3 @ 300 DPI  (1169x1654 css px * 3 = 3507x4962)
  let p=await b.newPage({viewport:{width:1169,height:1653},deviceScaleFactor:3});
  await p.goto(URL,{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(500);
  await p.screenshot({path:'out/locandina_sics_A3_300dpi.png'});
  // web / WhatsApp JPEG
  await p.screenshot({path:'out/locandina_sics_web.jpg', type:'jpeg', quality:92, scale:'css'});
  await p.close();
  // print PDF, scaled so 1169 css px == 297 mm
  p=await b.newPage({viewport:{width:1169,height:1653}});
  await p.goto(URL,{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(500);
  await p.pdf({path:'out/locandina_sics_A3.pdf', width:'1122.52px', height:'1587.32px',
               printBackground:true, scale:1122.52/1169, pageRanges:'1', margin:{top:0,bottom:0,left:0,right:0}});
  await b.close(); console.log('exports done');
})();
