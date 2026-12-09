import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import vm from 'node:vm';

test('friendly-route client controller parses and is installed once in public and private apps',async()=>{
 for(const file of ['app/public/index.html','app/private/app.html']){
  const html=await readFile(file,'utf8');
  const matches=[...html.matchAll(/<script[^>]*>([\\s\\S]*?)<\\/script>/g)].map(m=>m[1]).filter(s=>s.includes('window.ROTA_FRIENDLY_ROUTES=true;'));
  assert.equal(matches.length,1,file);
  const start=matches[0].indexOf('window.ROTA_FRIENDLY_ROUTES=true;'),end=matches[0].indexOf('})();',start)+4;
  assert(end>start,file);
  new vm.Script(matches[0].slice(start,end),{filename:file+'#friendly-routes'});
  assert(matches[0].includes("addEventListener('popstate'"));
  assert(matches[0].includes('history.pushState'));
  assert(matches[0].includes("V.authMode==='newpassword'?'/app?reset=1'"));
 }
});


test('client controller restores direct routes, pushes navigation and handles browser back/forward',async()=>{
 const html=await readFile('app/private/app.html','utf8');
 const source=[...html.matchAll(/<script[^>]*>([\\s\\S]*?)<\\/script>/g)].map(m=>m[1]).find(s=>s.includes('window.ROTA_FRIENDLY_ROUTES=true;'));
 const start=source.indexOf('window.ROTA_FRIENDLY_ROUTES=true;'),end=source.indexOf('})();',start)+4,code=source.slice(start,end);
 const listeners={},pushed=[];const ctx={V:{tab:'home',authMode:'login',topic:null,sub:null},ROTA_AUTH:{user:{id:'u1'}},location:{pathname:'/app/questoes',search:''},history:{pushState(_s,_t,path){pushed.push(path);const u=new URL(path,'https://example.test');ctx.location.pathname=u.pathname;ctx.location.search=u.search}},window:{ROTA_BOOTSTRAP:{route:{path:'/app/questoes',tab:'practice'}},addEventListener(k,fn){listeners[k]=fn}},render(){}};
 vm.runInNewContext(code,ctx);assert.equal(ctx.V.tab,'practice');ctx.render();assert.equal(pushed.length,0);ctx.V.tab='review';ctx.render();assert.deepEqual(pushed,['/app/revisoes']);ctx.location.pathname='/app/simulados';ctx.location.search='';listeners.popstate();assert.equal(ctx.V.tab,'sim');assert.equal(pushed.length,1);
});
