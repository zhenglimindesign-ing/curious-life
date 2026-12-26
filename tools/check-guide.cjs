/* Exercise the offline form logic with a small in-memory DOM. No network. */
const {readFileSync}=require('node:fs');
const {resolve}=require('node:path');
const {strict: assert}=require('node:assert');
const vm=require('node:vm');
const html=readFileSync(resolve(__dirname, '../dist/start.html'),'utf8');
const catalog=JSON.parse(readFileSync(resolve(__dirname,'../catalog.json'),'utf8'));
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
assert(!/\b(fetch|localStorage|eval|XMLHttpRequest|WebSocket|innerHTML)\b/.test(script));
assert(!/\ssrc=|\shref=/.test(html));
class Elem {
  constructor(){this.nodes=[];this.events={};this.value='';this.hidden=false;}
  addEventListener(key,f){this.events[key]=f}
  append(...nodes){this.nodes.push(...nodes)}
  replaceChildren(){this.nodes=[]}
  setAttribute(key,v){this[key]=v}
  checkValidity(){
    return this.type!=='number'||(Number.isInteger(+this.value)&&+this.value>=+this.min&&+this.value<=+this.max);
  }
  focus(){}
  select(){this.selected=true}
}
const fields=Object.fromEntries([...html.matchAll(/\bid="([^"]+)"/g)].map(m=>[m[1],new Elem()]));
const document={getElementById(id){assert(id in fields,id);return fields[id]},createElement:()=>new Elem()};
let copied='';
const ctx={document,navigator:{clipboard:{writeText:async t=>{copied=t}}}};
vm.runInNewContext(script,ctx,{timeout:1500});
function complete(){
  for(const row of fields.fields.nodes){
    const field=row.nodes[1];
    if(!field.value){
      assert(fields.copy.disabled);
      field.value='Example';field.events.input();
    }
  }
  assert(!fields.copy.disabled);
  assert(!/\[[^\]]+\]|undefined/.test(fields.prompt.value));
}
(async()=>{
 let scheduled=0;
 assert.equal(fields.nav.nodes.length,catalog.length);
 for(let i=0;i<catalog.length;i++){
   const item=catalog[i];
   fields.nav.nodes[i].events.click();
   assert.equal(fields.question.textContent,item.question);
   assert.equal(fields.repeat.hidden,!item.routine);
   complete();await fields.copy.events.click();
   assert(copied.length>40 && copied===fields.prompt.value);
   assert(!copied.includes('Prepare one proposed task'));
   if(!item.routine)continue;
   fields.repeat.events.click();
   complete();
   assert(fields.prompt.value.includes('until I explicitly confirm'));
   assert(fields.prompt.value.includes('Stop after 2 run(s)'));
   for(const row of fields.fields.nodes){
     const field=row.nodes[1];
     if(field.type==='number'){
       field.value='0';field.events.input();assert(fields.copy.disabled);
       field.value='4';field.events.input();assert(!fields.copy.disabled);
       assert(fields.prompt.value.includes('Stop after 4 run(s)'));
     }
   }
   fields.once.events.click();
   assert(!fields.prompt.value.includes('Prepare one proposed task'));
   scheduled++;
 }
 fields.pick.events.change({target:{value:'0'}});
 assert.equal(fields.question.textContent,catalog[0].question);
 ctx.navigator.clipboard=null;
 await fields.copy.events.click();assert(fields.prompt.selected);
 console.log('OK:',catalog.length,'one-off paths,',scheduled,'recurring drafts, limits, mobile selection and manual copy fallback');
})().catch(err=>{console.error(err);process.exitCode=1});
