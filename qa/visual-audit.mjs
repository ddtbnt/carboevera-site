import { chromium, firefox, webkit } from 'playwright';
import { AxeBuilder } from '@axe-core/playwright';
import fs from 'node:fs/promises';
const base=process.env.BASE_URL||'http://127.0.0.1:8000';
const routes=['/en/','/en/preface/','/en/read/','/en/wiki/','/en/wiki/good-luck/','/en/observatory/','/en/observatory/story-001/','/en/learn/','/adventure/','/en/about/','/vi/','/vi/wiki/','/vi/observatory/','/fr/','/fr/about/'];
const widths=[320,390,768,1024,1366,1920,2560,3840];
const themes=['blue','white','dark'];
const errors=[];let count=0;
await fs.mkdir('qa-results',{recursive:true});
for(const engine of [chromium,firefox,webkit]){
 const browser=await engine.launch();
 for(const width of (engine===chromium?widths:[390,1366])){
  for(const theme of (engine===chromium?themes:['blue','dark'])){
   const context=await browser.newContext({viewport:{width,height:width<768?844:1000}});
   await context.addInitScript(t=>{localStorage.setItem('carboevera.preferences.v2',JSON.stringify({version:2,theme:t,reader:{fontScale:1,mode:'continuous',lineHeight:'comfortable',width:'comfortable',fontFamily:'serif'}}))},theme);
   const page=await context.newPage();
   for(const route of routes){
    const key=engine.name()+'-'+width+'-'+theme+'-'+route.replaceAll('/','_');
    try{
     const res=await page.goto(base+route,{waitUntil:'domcontentloaded',timeout:30000});
     if(!res?.ok())throw Error('HTTP '+res?.status());
     await page.evaluate(()=>document.fonts.ready);
     const themeState=await page.evaluate(()=>({actual:document.documentElement.dataset.theme,options:[...document.querySelectorAll('[data-theme-opt]')].map(el=>el.dataset.themeOpt)}));
     if(themeState.actual!==theme)errors.push({key,error:'theme mismatch',themeState});
     if(themeState.options.length && (themeState.options.length!==3||themeState.options.some(t=>!['blue','white','dark'].includes(t))))errors.push({key,error:'unexpected theme options',themeState});
     // Name the elements that reach the far edge of the page, not only that something does.
     const wide=await page.evaluate(()=>{
      const edge=document.documentElement.scrollWidth;
      if(edge<=innerWidth+2)return null;
      return [...document.querySelectorAll('body *')].filter(el=>Math.abs(el.getBoundingClientRect().right-edge)<=1).slice(-3)
       .map(el=>[el.tagName.toLowerCase()+[...el.classList].map(c=>'.'+c).join('')]);
     });
     if(wide)errors.push({key,error:'horizontal overflow',nodes:wide.length?wide:undefined});
     await page.screenshot({path:'qa-results/'+key+'.png',animations:'disabled',timeout:20000});
     if(width===390||width===1366){
      const axe=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21aa']).analyze();
      for(const v of axe.violations)errors.push({key,error:v.id,impact:v.impact,nodes:v.nodes.map(n=>n.target)});
     }
     count++;
    }catch(e){errors.push({key,error:String(e).split('\n')[0]})}
   }
   await context.close();
  }
 }
 await browser.close();
}
await fs.writeFile('qa-results/report.json',JSON.stringify({count,errors},null,2));
// Print each distinct problem once, with where it was seen, so the log is enough to act on.
const groups=new Map();
for(const {key,error,impact,nodes,themeState} of errors){
 for(const target of nodes??[themeState?JSON.stringify(themeState):'page']){
  const id=error+(impact?' ('+impact+')':'')+' | '+[target].flat().join(' ');
  groups.set(id,[...(groups.get(id)??[]),key]);
 }
}
const lines=[...groups].sort((a,b)=>b[1].length-a[1].length).map(([id,keys])=>`${keys.length}x ${id}\n    ${keys.slice(0,3).join(', ')}${keys.length>3?', …':''}`);
const report=`Visual audit: ${count} page views, ${groups.size} distinct problems\n${lines.join('\n')}`;
console.log(report);
if(process.env.GITHUB_STEP_SUMMARY)await fs.appendFile(process.env.GITHUB_STEP_SUMMARY,'```\n'+report.slice(0,60000)+'\n```\n');
if(errors.length)process.exitCode=1;
