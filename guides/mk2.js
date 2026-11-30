const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+__dirname+'/agent_guide.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
await p.pdf({path:__dirname+'/Ինչպես_սարքեցինք_մարքեթինգային_ագենտը.pdf',format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<div></div>',footerTemplate:'<div style="font-size:8px;width:100%;text-align:center;color:#999"><span class="pageNumber"></span></div>',margin:{top:'16mm',bottom:'18mm',left:'15mm',right:'15mm'}});
await b.close();})();
