import test from 'node:test';import assert from 'node:assert/strict';import {createApp,configFromEnv} from './server.mjs';
const secret=Buffer.alloc(32,7).toString('base64'),ids={a:'11111111-1111-1111-1111-111111111111',b:'22222222-2222-2222-2222-222222222222'};
const cfg={origin:'http://localhost:3000',secure:false,supabase:'https://example.supabase.co',apiKey:'public-key',secret,configured:true};
async function fixture(config=cfg,recoveryStatus=200){let db={},calls=[];const upstream=async(url,o={})=>{calls.push({url,options:o});const p=new URL(url),body=o.body?JSON.parse(o.body):{},token=o.headers.Authorization?.replace('Bearer ',''),who=token==='token-a'?'a':token==='token-b'?'b':null;let value={},status=200;
 if(p.pathname==='/auth/v1/token'){if(body.password==='correct-long-password')value={access_token:body.email.startsWith('b@')?'token-b':'token-a',refresh_token:'refresh-secret',expires_in:3600};else status=400}
 else if(p.pathname==='/auth/v1/user'){if(who)value={id:ids[who],user_metadata:{display_name:who==='a'?'Leonardo </script>':'Aluno B'}};else status=401}
 else if(p.pathname==='/auth/v1/recover'){status=recoveryStatus;value=status===429?{code:'over_email_send_rate_limit',msg:'email rate limit exceeded'}:status===400?{msg:'Email address not authorized'}:status>=500?{msg:'SMTP internal error'}:{}}
 else if(p.pathname==='/auth/v1/signup')value={user:{id:ids.a}};
 else if(p.pathname==='/rest/v1/rota_study_state'){if(!who)status=401;else value=db[who]?[db[who]]:[]}
 else if(p.pathname==='/rest/v1/rpc/rota_save_study_state'){if(!who)status=401;else if((db[who]?.revision||0)!==body.p_expected){status=400;value={code:'40001'}}else{db[who]={state:body.p_state,revision:body.p_expected+1};value=db[who].revision}}
 return new Response(JSON.stringify(value),{status})};
 const server=await createApp(config,{fetch:upstream,publicHTML:'<html>PUBLIC<script>const DATA={};</script></html>',privateHTML:"<html>PRIVATE-STUDY<script>const DATA={};</script><script>var KEY='rota_farda_online_preview_v1';</script></html>"});await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
 const request=(p,opts={})=>fetch(base+p,{redirect:'manual',...opts,headers:{Origin:config.origin,...opts.headers}});const json=(p,data,headers={})=>request(p,{method:'POST',headers:{'Content-Type':'application/json',...headers},body:JSON.stringify(data)});
 return {server,request,json,calls,db,close:()=>new Promise(r=>{server.close(r);server.closeAllConnections()})};}
test('guest cannot fetch protected app, API, or source paths',async()=>{const f=await fixture();try{const root=await f.request('/');assert((await root.text()).includes('PUBLIC'));const p=await f.request('/app');assert.equal(p.status,303);assert.equal(p.headers.get('location'),'/?entrar=1');assert.equal((await f.request('/api/progress')).status,401);assert.equal((await f.request('/media/art1.mp4')).status,401);assert.equal((await f.request('/private/app.html')).status,404);assert.equal((await f.request('/server.mjs')).status,404)}finally{await f.close()}});
test('login validation, cookie protection, escaped identity, per-account progress and stale-write rejection',async()=>{const f=await fixture();try{const wrong=await f.json('/api/login',{email:'a@example.com',password:'bad-long-password'});assert.equal(wrong.status,401);assert.equal(wrong.headers.get('set-cookie'),null);
 const r=await f.json('/api/login',{email:'a@example.com',password:'correct-long-password'});assert.equal(r.status,200);const set=r.headers.get('set-cookie');assert(set.includes('HttpOnly'));assert(set.includes('SameSite=Lax'));assert(!set.includes('token-a'));assert(!JSON.stringify(await r.json()).includes('token-a'));const Cookie=set.split(';')[0];
 const app=await f.request('/app',{headers:{Cookie}}),html=await app.text();assert(html.includes('PRIVATE-STUDY'));assert(html.includes('Leonardo \\u003c/script>'));assert(html.includes('rota_farda_online_'+ids.a));
 const media=await f.request('/media/art1.mp4',{headers:{Cookie,Range:'bytes=0-15'}});assert.equal(media.status,206);assert.equal((await media.arrayBuffer()).byteLength,16);
 const write=(revision,state)=>f.request('/api/progress',{method:'PUT',headers:{Cookie,'Content-Type':'application/json'},body:JSON.stringify({revision,state})});assert.equal((await write(0,{ans:{q:{ok:true}}})).status,200);assert.equal((await write(0,{ans:{}})).status,409);assert.equal((await write(1,{ans:[]})).status,400);
 const loginB=await f.json('/api/login',{email:'b@example.com',password:'correct-long-password'}),cookieB=loginB.headers.get('set-cookie').split(';')[0],b=await f.request('/api/progress',{headers:{Cookie:cookieB}});assert.deepEqual(await b.json(),{state:null,revision:0});
 const forged=await f.request('/api/progress',{headers:{Cookie:Cookie+'tampered'}});assert.equal(forged.status,401);
 const csrf=await f.json('/api/login',{email:'a@example.com',password:'correct-long-password'},{Origin:'https://attacker.invalid'});assert.equal(csrf.status,403);
 const logout=await f.json('/api/logout',{}, {Cookie});assert.equal(logout.status,200);assert(logout.headers.get('set-cookie').includes('Max-Age=0'));
 }finally{await f.close()}});
test('unconfigured server fails closed, registration and recovery never fabricate login',async()=>{let f=await fixture({...cfg,configured:false});try{assert.equal((await f.json('/api/register',{name:'Aluno',email:'a@example.com',password:'long-password'})).status,503)}finally{await f.close()}
 f=await fixture();try{const reg=await f.json('/api/register',{name:'Aluno',email:'a@example.com',password:'long-password'});assert.equal(reg.status,200);assert.equal(reg.headers.get('set-cookie'),null);assert((await reg.json()).message.includes('confirmar'));const recovery=await f.json('/api/recover',{email:'a@example.com'});assert.equal(recovery.status,200);assert((await recovery.json()).message.includes('Se houver'));for(let i=0;i<15;i++)await f.json('/api/login',{email:'a@example.com',password:'incorrect-long-password'});assert.equal((await f.json('/api/login',{email:'a@example.com',password:'incorrect-long-password'})).status,429)}finally{await f.close()}});
test('HTTPS, origin and 256-bit session key are enforced',()=>{assert.throws(()=>configFromEnv({APP_ORIGIN:'http://example.com'}));assert.throws(()=>configFromEnv({APP_ORIGIN:'https://example.com/path'}));assert.throws(()=>configFromEnv({APP_ORIGIN:'https://example.com',SUPABASE_URL:'https://example.supabase.co',SUPABASE_PUBLISHABLE_KEY:'x',SESSION_SECRET:'short'}));});

test('Render origin is automatic and an explicit domain has priority',()=>{const automatic=configFromEnv({RENDER_EXTERNAL_URL:'https://example.onrender.com',PORT:'10000'});assert.equal(automatic.origin,'https://example.onrender.com');assert.equal(automatic.port,10000);assert.equal(automatic.secure,true);assert.equal(configFromEnv({APP_ORIGIN:'https://school.example',RENDER_EXTERNAL_URL:'https://example.onrender.com'}).origin,'https://school.example');assert.throws(()=>configFromEnv({RENDER_EXTERNAL_URL:'http://remote.example'}));});

test('recovery propagates throttling and delivery failures without exposing accounts',async()=>{
 for(const status of [200,429,400,500]){
  const f=await fixture(cfg,status);
  try{
   const r=await f.json('/api/recover',{email:'a@example.com'}),body=await r.json();
   assert.equal(r.status,status===200?200:status===429?429:503);
   assert.equal(r.headers.get('set-cookie'),null);
   if(status===200)assert(body.message.includes('Solicitação recebida'));
   else {assert(!body.message.includes('você receberá'));assert(!body.message.includes('not authorized'));assert(!body.message.includes('SMTP internal'));if(status===429)assert(body.message.includes('limite temporário'));}
  }finally{await f.close()}
 }
});

test('lesson PDFs require login, download as PDF and reject unknown or traversal IDs',async()=>{const f=await fixture();try{
 assert.equal((await f.request('/api/lesson-pdf?id=A517')).status,401);
 const login=await f.json('/api/login',{email:'a@example.com',password:'correct-long-password'}),Cookie=login.headers.get('set-cookie').split(';')[0];
 for(const id of ['C01','A517','A518','A519','A520','A521','A522','A523','A524','A525','A526','A527','A528','RC01','RC02','RC03','RC04','RC05','RC06','RC07','DS01','N01','DP01','PP01','OE01','OE02','OE03','OE04','OE05','OE06','OE07','OE08','OE09','OE10','OE11','OE12','OE13','OE14','OE15','OE16','OE17','OP01','OP02','OP03','OP04','OP05','OP06','OP07','OP08','OP09','OP10','OP11','OP12','OP13','OP14','OP15','OP16','E17']){const r=await f.request('/api/lesson-pdf?id='+id,{headers:{Cookie}});assert.equal(r.status,200);assert.equal(r.headers.get('content-type'),'application/pdf');assert(r.headers.get('content-disposition').includes('attachment;'));assert.equal(Buffer.from(await r.arrayBuffer()).subarray(0,5).toString(),'%PDF-')}
 for(const id of ['../../server','A529','RC00','RC08','DS00','DS02','N00','N02','DP00','DP02','PP00','PP02','OE00','OE18','OP00','OP17','A500','C06','E18',''])assert.equal((await f.request('/api/lesson-pdf?id='+encodeURIComponent(id),{headers:{Cookie}})).status,404);
 assert.equal((await f.request('/private/pdfs/A517.pdf')).status,404);
}finally{await f.close()}});

