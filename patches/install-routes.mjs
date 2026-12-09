import {readFile as readText,writeFile as writeText} from 'node:fs/promises';
import {execFileSync} from 'node:child_process';
const serverPath='app/server.mjs',testsPath='app/server.test.mjs';
let server=await readText(serverPath,'utf8');
const oldRoutes=`  if(req.method==='GET'&&route==='/'){if(config.configured&&getCookie(req)){try{await validate(getCookie(req),res);res.writeHead(303,{Location:'/app'});res.end();return}catch(e){if(e.status!==401)throw e}}send(res,200,page(publicHTML,{user:null,configured:config.configured}),'text/html; charset=utf-8');return}
  if(req.method==='GET'&&route==='/app'){ensureConfigured();let auth;try{auth=await validate(getCookie(req),res)}catch(e){if(e.status!==401)throw e;res.writeHead(303,{Location:'/?entrar=1'});res.end();return}let stored,cloudReady=true;try{stored=await progress(auth)}catch{stored={state:null,revision:0};cloudReady=false}const bootstrap={user:{id:auth.user.id,name:String(auth.user.user_metadata?.display_name||auth.user.user_metadata?.name||'Aluno').slice(0,80)},configured:true,recovery:url.searchParams.get('reset')==='1'&&auth.session.recovery,cloudReady,revision:stored.revision};let html=page(privateHTML,bootstrap),key='rota_farda_online_'+auth.user.id;`;
const newRoutes=`  const publicRoutes={'/':'home','/conteudos':'contents','/login':'auth','/cadastro':'auth'};
  const privateRoutes={'/app':'daily','/app/':'daily','/app/inicio':'daily','/app/conteudos':'contents','/app/disciplinas':'disciplines','/app/questoes':'practice','/app/revisoes':'review','/app/simulados':'sim','/app/progresso':'progress','/app/anotacoes':'notes','/app/redacao':'essay','/app/busca':'search','/app/edital':'edital','/app/caderno-de-erros':'err','/app/metodo-aocp':'raiox','/app/plano':'planning','/app/backup':'backup','/app/menu':'menu'};
  const disciplineSlugs={'lingua-portuguesa':'LP','historia-de-pernambuco':'HP','raciocinio-logico':'RL','informatica':'INF','direito-constitucional':'DC','direitos-humanos-e-legislacao':'DH'};
  let privateTab=privateRoutes[route]||null,disciplineMatch=route.match(/^\\/app\\/disciplinas\\/([a-z0-9-]+)$/);
  if(disciplineMatch&&disciplineSlugs[disciplineMatch[1]])privateTab=disciplineSlugs[disciplineMatch[1]];
  if(req.method==='GET'&&Object.prototype.hasOwnProperty.call(publicRoutes,route)){if(config.configured&&getCookie(req)){try{await validate(getCookie(req),res);res.writeHead(303,{Location:'/app'});res.end();return}catch(e){if(e.status!==401)throw e}}const tab=route==='/'&&url.searchParams.get('entrar')==='1'?'auth':publicRoutes[route],authMode=route==='/cadastro'?'register':route==='/login'||(route==='/'&&tab==='auth')?'login':null;send(res,200,page(publicHTML,{user:null,configured:config.configured,route:{path:route,tab,authMode}}),'text/html; charset=utf-8');return}
  if(req.method==='GET'&&privateTab){ensureConfigured();let auth;try{auth=await validate(getCookie(req),res)}catch(e){if(e.status!==401)throw e;res.writeHead(303,{Location:'/login'});res.end();return}let stored,cloudReady=true;try{stored=await progress(auth)}catch{stored={state:null,revision:0};cloudReady=false}const recovery=url.searchParams.get('reset')==='1'&&auth.session.recovery,bootstrap={user:{id:auth.user.id,name:String(auth.user.user_metadata?.display_name||auth.user.user_metadata?.name||'Aluno').slice(0,80)},configured:true,recovery,cloudReady,revision:stored.revision,route:{path:route,tab:recovery?'auth':privateTab,authMode:recovery?'newpassword':null}};let html=page(privateHTML,bootstrap),key='rota_farda_online_'+auth.user.id;`;
if(!server.includes(newRoutes)){if(!server.includes(oldRoutes))throw new Error('Bloco original de rotas do servidor não encontrado');server=server.replace(oldRoutes,newRoutes);await writeText(serverPath,server);}
let tests=await readText(testsPath,'utf8');
tests=tests.replace("assert.equal(p.headers.get('location'),'/?entrar=1')","assert.equal(p.headers.get('location'),'/login')");
if(!tests.includes('friendly public URLs render the public shell'))tests+=`

test('friendly public URLs render the public shell with the correct initial screen',async()=>{const f=await fixture();try{
 for(const [route,tab,mode] of [['/','home',null],['/conteudos','contents',null],['/login','auth','login'],['/cadastro','auth','register']]){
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
`;
await writeText(testsPath,tests);
import {readFile,writeFile} from 'node:fs/promises';
const script = `window.ROTA_FRIENDLY_ROUTES=true;
(function(){
 var boot=window.ROTA_BOOTSTRAP||{},route=boot.route||{},slugToTab={'lingua-portuguesa':'LP','historia-de-pernambuco':'HP','raciocinio-logico':'RL','informatica':'INF','direito-constitucional':'DC','direitos-humanos-e-legislacao':'DH'};
 var tabToSlug={LP:'lingua-portuguesa',HP:'historia-de-pernambuco',RL:'raciocinio-logico',INF:'informatica',DC:'direito-constitucional',DH:'direitos-humanos-e-legislacao'};
 var paths={daily:'/app',home:'/',contents:ROTA_AUTH.user?'/app/conteudos':'/conteudos',disciplines:'/app/disciplinas',practice:'/app/questoes',review:'/app/revisoes',sim:'/app/simulados',progress:'/app/progresso',notes:'/app/anotacoes',essay:'/app/redacao',search:'/app/busca',edital:'/app/edital',err:'/app/caderno-de-erros',raiox:'/app/metodo-aocp',planning:'/app/plano',backup:'/app/backup',menu:'/app/menu'};
 function pathForTab(){if(V.tab==='auth')return V.authMode==='newpassword'?'/app?reset=1':V.authMode==='register'?'/cadastro':'/login';if(tabToSlug[V.tab])return '/app/disciplinas/'+tabToSlug[V.tab];return paths[V.tab]|| (ROTA_AUTH.user?'/app':'/');}
 function tabForPath(path){if(path==='/app'&&location.search.indexOf('reset=1')>=0)return 'auth';if(path==='/')return ROTA_AUTH.user?'daily':'home';if(path==='/conteudos'||path==='/app/conteudos')return 'contents';if(path==='/login'||path==='/cadastro')return 'auth';var fixed={'/app':'daily','/app/':'daily','/app/inicio':'daily','/app/disciplinas':'disciplines','/app/questoes':'practice','/app/revisoes':'review','/app/simulados':'sim','/app/progresso':'progress','/app/anotacoes':'notes','/app/redacao':'essay','/app/busca':'search','/app/edital':'edital','/app/caderno-de-erros':'err','/app/metodo-aocp':'raiox','/app/plano':'planning','/app/backup':'backup','/app/menu':'menu'};if(fixed[path])return fixed[path];var m=path.match(/^\\/app\\/disciplinas\\/([a-z0-9-]+)$/);return m?slugToTab[m[1]]||'disciplines':'daily';}
 if(route.tab){V.tab=route.tab;if(route.authMode)V.authMode=route.authMode;else if(route.tab==='auth')V.authMode='login';}
 var originalRender=render,suppress=false;
 render=function(){originalRender();if(!suppress){var next=pathForTab();if(location.pathname+location.search!==next){history.pushState({rota:true},'',next);}}};
 window.addEventListener('popstate',function(){suppress=true;V.tab=tabForPath(location.pathname);if(V.tab==='auth')V.authMode=location.pathname==='/app'?'newpassword':location.pathname==='/cadastro'?'register':'login';V.topic=null;V.sub=null;render();suppress=false;});
})();`;
for (const file of ['app/public/index.html','app/private/app.html']) {
 const html=await readFile(file,'utf8');
 if(html.includes('window.ROTA_FRIENDLY_ROUTES'))continue;
 const marker='applyTheme();render();';
 const at=html.lastIndexOf(marker);
 if(at<0)throw new Error('Ponto de inicialização não encontrado em '+file);
 await writeFile(file,html.slice(0,at)+script+'\n'+html.slice(at));
}
execFileSync(process.execPath,['--test','patches/routes.test.mjs'],{stdio:'inherit'});
console.log('Rotas amigáveis instaladas nos documentos público e privado.');
