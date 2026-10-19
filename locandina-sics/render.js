process.env.NODE_PATH='/opt/node22/lib/node_modules';require('module')._initPaths();
const {chromium}=require('playwright');
const [,,url,out,w,h,scale]=process.argv;
(async()=>{
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+(scale||2)});
  await p.goto(url,{waitUntil:'networkidle'});
  await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(400);
  await p.screenshot({path:out});
  await b.close();
  console.log('->',out);
})();
