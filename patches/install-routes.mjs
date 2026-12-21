import {readFile as readText,writeFile as writeText} from 'node:fs/promises';

const serverPath='app/server.mjs',testsPath='app/server.test.mjs';
let server=await readText(serverPath,'utf8');
const oldRoutes=`  if(req.method==='GET'&&route==='/'){if(config.configured&&getCookie(req)){try{await validate(getCookie(req),res);res.writeHead(303,{Location:'/app'});res.end();return}catch(e){if(e.status!==401)throw e}}send(res,200,page(publicHTML,{user:null,configured:config.configured}),'text/html; charset=utf-8');return}
  if(req.method==='GET'&&route==='/app'){ensureConfigured();let auth;try{auth=await validate(getCookie(req),res)}catch(e){if(e.status!==401)throw e;res.writeHead(303,{Location:'/?entrar=1'});res.end();return}let stored,cloudReady=true;try{stored=await progress(auth)}catch{stored={state:null,revision:0};cloudReady=false}const bootstrap={user:{id:auth.user.id,name:String(auth.user.user_metadata?.display_name||auth.user.user_metadata?.name||'Aluno').slice(0,80)},configured:true,recovery:url.searchParams.get('reset')==='1'&&auth.session.recovery,cloudReady,revision:stored.revision};let html=page(privateHTML,bootstrap),key='rota_farda_online_'+auth.user.id;`;
// Generate only valid combinations from the final curriculum, after the lesson patches.
const privatePage=await readText('app/private/app.html','utf8');
const data=JSON.parse(privatePage.split('<script>const DATA=')[1].split('</script>')[0].trim().replace(/;$/,''));
const subjects={LP:'lingua-portuguesa',HP:'historia-de-pernambuco',RL:'raciocinio-logico',INF:'informatica',DC:'direito-constitucional',DH:'direitos-humanos-e-legislacao'};
const slugs=Object.fromEntries(Object.entries(subjects).map(([k,v])=>[v,k]));
const catalog={};
const slug=value=>value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
for(const [t,title] of Object.entries(data.topics)){
 const d=t.replace(/[0-9]+$/,"");
 if(!subjects[d]||catalog[t])throw Error('Tópico inválido '+t);
 catalog[t]={tab:d,topic:t,path:'/app/disciplinas/'+subjects[d]+'/'+slug(t)+'-'+slug(title)};
}
for(const [key,items] of Object.entries(data)){
 if(!/lessons$/i.test(key)||!Array.isArray(items))continue;
 for(const l of items){
  const topic=l.topic||l.t||data.questions.find(q=>q.lesson===l.id)?.t;
  if(!catalog[topic]||catalog[l.id])throw Error('Aula inválida '+l.id);
  catalog[topic].study=true;
  catalog[l.id]={...catalog[topic],lesson:l.id,path:catalog[topic].path+'/aulas/'+slug(l.id)};
 }
}
const byPath=Object.fromEntries(Object.values(catalog).map(item=>[item.path,item]));
if(Object.keys(byPath).length!==Object.keys(catalog).length)throw Error('URLs duplicadas');
const newRoutes=`  const publicRoutes={'/':'home','/conteudos':'contents','/login':'auth','/cadastro':'auth','/recuperar-senha':'auth'};
  const privateRoutes={'/app':'daily','/app/':'daily','/app/inicio':'daily','/app/conteudos':'contents','/app/disciplinas':'disciplines','/app/questoes':'practice','/app/revisoes':'review','/app/simulados':'sim','/app/progresso':'progress','/app/anotacoes':'notes','/app/redacao':'essay','/app/busca':'search','/app/edital':'edital','/app/caderno-de-erros':'err','/app/metodo-aocp':'raiox','/app/plano':'planning','/app/backup':'backup','/app/menu':'menu'};
  const disciplineSlugs=${JSON.stringify(slugs)};
  let privateTab=privateRoutes[route]||null,disciplineMatch=route.match(/^\\/app\\/disciplinas\\/([a-z0-9-]+)$/);
  if(disciplineMatch&&Object.hasOwn(disciplineSlugs,disciplineMatch[1]))privateTab=disciplineSlugs[disciplineMatch[1]];
  if(req.method==='GET'&&Object.prototype.hasOwnProperty.call(publicRoutes,route)){if(config.configured&&getCookie(req)){try{await validate(getCookie(req),res);res.writeHead(303,{Location:'/app'});res.end();return}catch(e){if(e.status!==401)throw e}}const tab=route==='/'&&url.searchParams.get('entrar')==='1'?'auth':publicRoutes[route],authMode=route==='/recuperar-senha'?'recover':route==='/cadastro'?'register':route==='/login'||(route==='/'&&tab==='auth')?'login':null;send(res,200,page(publicHTML,{user:null,configured:config.configured,route:{path:route,tab,authMode}}),'text/html; charset=utf-8');return}
  const detail=studyPaths[route];
  if(detail)privateTab=detail.tab;
  if(req.method==='GET'&&privateTab){ensureConfigured();let auth;try{auth=await validate(getCookie(req),res)}catch(e){if(e.status!==401)throw e;res.writeHead(303,{Location:'/login'});res.end();return}let stored,cloudReady=true;try{stored=await progress(auth)}catch{stored={state:null,revision:0};cloudReady=false}const recovery=url.searchParams.get('reset')==='1'&&auth.session.recovery,bootstrap={user:{id:auth.user.id,name:String(auth.user.user_metadata?.display_name||auth.user.user_metadata?.name||'Aluno').slice(0,80)},configured:true,recovery,cloudReady,revision:stored.revision,route:{...(recovery?{}:detail),path:route,tab:recovery?'auth':privateTab,authMode:recovery?'newpassword':null}};let html=page(privateHTML,bootstrap),key='rota_farda_online_'+auth.user.id;`;
if(!server.includes(newRoutes)){if(!server.includes(oldRoutes))throw new Error('Bloco original de rotas do servidor não encontrado');server=server.replace(oldRoutes,()=>newRoutes)
 .replace('export async function createApp',()=> 'const studyPaths='+JSON.stringify(byPath)+';\nexport async function createApp')
 .replace("redirect:'/?entrar=1'","redirect:'/login'");await writeText(serverPath,server);}
let tests=await readText(testsPath,'utf8');
tests=tests.replace("assert.equal(p.headers.get('location'),'/?entrar=1')","assert.equal(p.headers.get('location'),'/login')");
tests=tests.replace("if(p.pathname==='/auth/v1/token')", "if(p.pathname==='/auth/v1/verify')value={access_token:'token-a',refresh_token:'mock',expires_in:3600};else if(p.pathname==='/auth/v1/token')");
if(!tests.includes('friendly public URLs render the public shell'))tests+=`

test('friendly public URLs render the public shell with the correct initial screen',async()=>{const f=await fixture();try{
 for(const [route,tab,mode] of [['/','home',null],['/conteudos','contents',null],['/login','auth','login'],['/cadastro','auth','register'],['/recuperar-senha','auth','recover']]){
  const r=await f.request(route),html=await r.text();assert.equal(r.status,200);assert(html.includes('PUBLIC'));assert(html.includes('"path":"'+route+'"'));assert(html.includes('"tab":"'+tab+'"'));if(mode)assert(html.includes('"authMode":"'+mode+'"'));
 }
}finally{await f.close()}});

test('all private friendly routes require a valid session and map to the requested screen',async()=>{const f=await fixture();try{
 for(const route of ['/app','/app/inicio','/app/questoes','/app/revisoes','/app/simulados','/app/progresso','/app/anotacoes','/app/redacao','/app/busca','/app/edital','/app/caderno-de-erros','/app/metodo-aocp','/app/plano','/app/backup','/app/disciplinas','/app/disciplinas/direito-constitucional']){const guest=await f.request(route);assert.equal(guest.status,303,route);assert.equal(guest.headers.get('location'),'/login',route)}
 const login=await f.json('/api/login',{email:'a@example.com',password:'correct-long-password'}),Cookie=login.headers.get('set-cookie').split(';')[0];
 const rootAuth=await f.request('/',{headers:{Cookie}});assert.equal(rootAuth.status,303);assert.equal(rootAuth.headers.get('location'),'/app');
 for(const [route,tab] of [['/app','daily'],['/app/questoes','practice'],['/app/revisoes','review'],['/app/simulados','sim'],['/app/progresso','progress'],['/app/disciplinas/direito-constitucional','DC']]){const r=await f.request(route,{headers:{Cookie}}),html=await r.text();assert.equal(r.status,200,route);assert(html.includes('PRIVATE-STUDY'));assert(html.includes('"path":"'+route+'"'));assert(html.includes('"tab":"'+tab+'"'))}
 assert.equal((await f.request('/app/disciplinas/inexistente',{headers:{Cookie}})).status,404);
}finally{await f.close()}});

test('legacy login query is translated to the login route without changing the root URL response',async()=>{const f=await fixture();try{const r=await f.request('/?entrar=1'),html=await r.text();assert.equal(r.status,200);assert(html.includes('"tab":"auth"'));assert(html.includes('"authMode":"login"'))}finally{await f.close()}});
test('password reset requires a recovery session and returns to login',async()=>{
 const f=await fixture();
 try{
  const login=await f.json('/api/login',{email:'a@example.com',password:'correct-long-password'});
  const data={password:'new-mock-password'};
  const Cookie=login.headers.get('set-cookie').split(';')[0];
  assert.equal((await f.json('/api/password',data,{Cookie})).status,403);
  const confirm=await f.request('/auth/confirm?type=recovery&token_hash=test');
  assert.equal(confirm.headers.get('location'),'/app?reset=1');
  const headers={Cookie:confirm.headers.get('set-cookie').split(';')[0]};
  assert((await (await f.request('/app?reset=1',{headers})).text()).includes('"authMode":"newpassword"'));
  const result=await f.json('/api/password',data,headers);
  assert.equal((await result.json()).redirect,'/login');
  assert(result.headers.get('set-cookie').includes('Max-Age=0'));
 }finally{await f.close()}
});

`;
await writeText(testsPath,tests);
import {readFile,writeFile} from 'node:fs/promises';
const script = `window.ROTA_FRIENDLY_ROUTES=true;
(function(){
 var boot=window.ROTA_BOOTSTRAP||{},route=boot.route||{},slugToTab=${JSON.stringify(slugs)};
 var tabToSlug=${JSON.stringify(subjects)};
 var paths={daily:'/app',home:'/',contents:ROTA_AUTH.user?'/app/conteudos':'/conteudos',disciplines:'/app/disciplinas',practice:'/app/questoes',review:'/app/revisoes',sim:'/app/simulados',progress:'/app/progresso',notes:'/app/anotacoes',essay:'/app/redacao',search:'/app/busca',edital:'/app/edital',err:'/app/caderno-de-erros',raiox:'/app/metodo-aocp',planning:'/app/plano',backup:'/app/backup',menu:'/app/menu'};
 var catalog=${JSON.stringify(catalog)};
 var byPath=Object.fromEntries(Object.values(catalog).map(function(item){return [item.path,item]}));
 function pathForTab(){
  if(V.tab==='auth')return V.authMode==='newpassword'?'/app?reset=1':V.authMode==='recover'?'/recuperar-senha':V.authMode==='register'?'/cadastro':'/login';
  if(tabToSlug[V.tab]){
   var topic=catalog[V.topic],lesson=catalog[V.lesson];
   if(topic&&topic.tab===V.tab){
    if(lesson&&lesson.topic===V.topic&&V.sub==='study')return lesson.path;
    return topic.path;
   }
   return '/app/disciplinas/'+tabToSlug[V.tab];
  }
  return paths[V.tab]||(ROTA_AUTH.user?'/app':'/');
 }
 function restore(target){
  V.tab=target.tab;
  V.authMode=target.authMode||'login';
  V.authMessage='';
  V.topic=target.topic||null;
  V.sub=null;
  V.rev=null;
  if(tabToSlug[V.tab]){
   V.lesson=target.lesson||null;
   V.qFilter=target.lesson||'ALL';
   V.sourceFilter='ALL';
   V.printAll=false;
   V.idx=0;
   if(V.topic){
    V.sub=target.study?'study':'prac';
    V.idx=firstOpen(listFor(V.tab,V.topic));
   }
  }
 }
 function current(){
  var path=location.pathname;
  if(byPath[path])return byPath[path];
  if(path==='/app'&&boot.recovery&&location.search==='?reset=1')return {tab:'auth',authMode:'newpassword'};
  var modes={'/login':'login','/cadastro':'register','/recuperar-senha':'recover'};
  if(modes[path])return {tab:'auth',authMode:modes[path]};
  var tab=Object.keys(paths).find(function(k){return paths[k]===path});
  return {tab:tab||slugToTab[path.split('/').pop()]||'daily'};
 }
 if(route.tab)restore(route);
 // Opening a topic can automatically select the first lesson. Keep the topic URL
 // until the student explicitly chooses a lesson or navigates elsewhere.
 var topicClick=null,lessonClick=false,lastView;
 if(ROTA_AUTH.user&&typeof ACT!=='undefined'){
  ['maptopic','topic','lesson'].forEach(function(key){
   var action=ACT[key];
   if(!action)return;
   ACT[key]=function(d){
    topicClick=key==='lesson'?null:catalog[d.t];
    lessonClick=key==='lesson';
    try{return action.apply(this,arguments)}finally{topicClick=null;lessonClick=false}
   };
  });
 }
 var originalRender=render,suppress=false,initial=true;
 render=function(){
  var next=pathForTab();
  if(topicClick&&topicClick.tab===V.tab)next=topicClick.path;
  else if(!initial&&!lessonClick&&lastView===next)next=location.pathname+location.search;
  originalRender();
  lastView=pathForTab();
  if(!suppress){
   if(initial&&route.topic)next=route.path;
   if(location.pathname+location.search!==next){
    if(initial)history.replaceState({rota:true},'',next);
    else history.pushState({rota:true},'',next);
   }
   initial=false;
  }
 };
 window.addEventListener('popstate',function(){
  suppress=true;
  try{restore(current());render()}finally{suppress=false}
 });
})();`;
for (const file of ['app/public/index.html','app/private/app.html']) {
 const html=await readFile(file,'utf8');
 if(html.includes('window.ROTA_FRIENDLY_ROUTES'))continue;
 const marker='applyTheme();render();';
 const at=html.lastIndexOf(marker);
 if(at<0)throw new Error('Ponto de inicialização não encontrado em '+file);
 await writeFile(file,html.slice(0,at)+(file.includes('/public/')?script.replace(JSON.stringify(catalog),'{}'):script)+'\n'+html.slice(at));
}
