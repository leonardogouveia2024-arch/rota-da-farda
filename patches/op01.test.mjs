import {readFileSync} from 'node:fs';import {createHash} from 'node:crypto';
import test from 'node:test';import assert from 'node:assert/strict';import vm from 'node:vm';
const root=process.env.ROTA_TEST_ROOT||'app',patch=process.env.ROTA_TEST_PATCH||'patches';
const parse=file=>JSON.parse(readFileSync(root+'/'+file,'utf8').match(/<script>const DATA=([\s\S]*?);<\/script>/)[1]);
const d=parse('private/app.html'),l=d.opLessons[0],qs=d.questions.filter(q=>q.lesson==='OP01');
test('New DC4 course preserves all seventeen OE lessons, old questions and the official topic structure',()=>{
 assert.equal(d.opLessons.length,1);assert.equal(l.number,1);assert.equal(l.id,'OP01');assert.equal(l.topic,'DC4');
 for(let i=1;i<=17;i++){const old=JSON.parse(readFileSync(patch+'/oe'+String(i).padStart(2,'0')+'.json','utf8'));assert.deepEqual(d.oeLessons[i-1],old.lesson);for(const q of old.questions)assert.deepEqual(d.questions.find(x=>x.id===q.id),q)}
 assert.equal(d.oeLessons.length,17);assert.equal(d.oeMeta.planComplete,true);assert.equal(d.oeMeta.questions,204);assert.equal(d.oeMeta.cards,136);
 assert.equal(d.opMeta.planComplete,false);assert.equal(d.opMeta.questions,12);assert.equal(d.opMeta.cards,8);
 assert.equal(new Set(d.questions.map(q=>q.id)).size,d.questions.length);assert.equal(d.curriculum.filter(c=>c.t==='DC4').length,1);assert(d.curriculum.find(c=>c.t==='DC4').detail.includes('Aula 1 disponível'));
});
test('Six inline questions and six final questions have valid references, answers and review cards',()=>{
 assert.equal(l.units.length,6);assert.equal(qs.length,12);assert.equal(qs.filter(q=>q.stage==='inline').length,6);assert.equal(qs.filter(q=>q.stage==='final').length,6);assert.equal(l.cards.length,8);assert.equal(l.reviewRows.length,8);
 l.units.forEach((u,i)=>{const q=qs.find(q=>q.id===u.quiz[0]);assert.equal(q.unit,i);assert.equal(q.stage,'inline');for(const s of u.sources)assert(d.opSources.some(x=>x.id===s))});
 for(const q of qs){assert.equal(q.t,'DC4');assert.equal(q.natureza,'autoral');assert.equal(q.o.length,4);assert.equal(q.w.length,4);assert(q.a>=0&&q.a<4);assert(q.w[q.a].startsWith('Correta.'))}
 assert.equal(new Set(l.cards.map(c=>c.id)).size,8);
});
test('Guest catalogue exposes metadata only, scripts parse, and installed PDF matches its verified asset',()=>{
 const p=parse('public/index.html'),pl=p.opLessons[0];assert.equal(p.questions.length,0);assert.equal(pl.id,'OP01');assert.deepEqual(pl.units,[]);assert.deepEqual(pl.cards,[]);assert.deepEqual(pl.reviewRows,[]);assert.equal(p.opMeta.lessons,1);
 for(const file of ['private/app.html','public/index.html'])for(const m of readFileSync(root+'/'+file,'utf8').matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);
 const pdf=readFileSync(root+'/private/pdfs/OP01.pdf');assert.equal(pdf.subarray(0,5).toString(),'%PDF-');assert.equal(createHash('sha256').update(pdf).digest('hex'),JSON.parse(readFileSync(patch+'/op01-pdf.json','utf8')).sha256);
});
function context(){const state={lesson:'OP01',topic:'DC4',sub:'study'},ctx={V:state,LM:Object.fromEntries(d.oeLessons.map(x=>[x.id,x])),OE:d.oeLessons,OP:[],TOPICS:{DC3:'Organização do Estado'},CARDS:[],ACT:{maptopic:()=>{},study:()=>{},filterlesson:()=>{},lessontrain:o=>{ctx.trained=o.id}},ROTA_AUTH:{user:{id:'test'}},DATA:{opLessons:[l],opSources:d.opSources,oeSources:d.oeSources},allLessons:()=>d.oeLessons,courseForTopic:()=>({topic:'DC3'}),availableCourses:()=>[{topic:'DC1'}],listFor:(k,t)=>t==='DC4'?qs:[{id:'legacy'}],unitSourcesHTML:()=>'<p>old sources</p>',a5Next:()=>'<p>OTHER COURSE</p>',a5SessionLinks:()=>'<button data-act="a5block">Sessão</button>',a5Lesson:()=>'<article>Art. 5º · Aula <button data-act="a5final">Treino</button></article>',viewDisc:()=>'<main>OTHER DISCIPLINE</main>',dcOverview:()=>'<article class="card dc-topic-card"><span class="eyebrow">Tópico 4 do edital</span><p>Aulas em preparação · 20 exercícios</p><button data-t="DC4">Abrir tópico</button></article>',firstOpen:()=>3,savePos:()=>{},render:()=>{},window:{scrollTo:()=>{}},esc:s=>s,lessonStats:()=>({an:0,t:12}),lstate:()=>({read:false}),practicePane:()=>'<main>QUESTIONS</main>',openLesson:id=>{ctx.opened=id},go:tab=>{ctx.went=tab},document:{getElementById:id=>({scrollIntoView:()=>{ctx.scrolled=id}})},openModal:h=>{ctx.modal=h}};
 vm.createContext(ctx);vm.runInContext(readFileSync(patch+'/oe17-ui.js','utf8'),ctx);vm.runInContext(readFileSync(patch+'/op01-ui.js','utf8'),ctx);return ctx}
test('DC4 is registered in lessons, cards, course selection, overview and the OE17 transition',()=>{
 const c=context();assert.equal(c.LM.OP01.id,'OP01');assert.equal(c.CARDS.length,8);assert.equal(c.allLessons().length,18);assert.equal(c.courseForTopic('DC4').lessons[0].id,'OP01');assert.equal(c.availableCourses().filter(x=>x.topic==='DC4').length,1);
 const previous=c.a5Next(d.oeLessons[16]);assert(previous.includes('data-id="OP01"'));assert(!previous.includes('nova sequência de aulas ainda está em preparação'));
 assert(c.a5Next(l).includes('arts. 48 e 49, ainda em preparação'));assert(c.a5Next({id:'other',topic:'DC1'}).includes('OTHER COURSE'));
 assert(c.dcOverview().includes('12 questões autorais'));assert(!c.dcOverview().includes('Aulas em preparação'));
 c.ACT.maptopic({t:'DC4'});assert.equal(c.opened,'OP01');c.ROTA_AUTH.user=null;c.ACT.study({t:'DC4'});assert.equal(c.went,'auth');
});
test('Study, practice, review, final training and session links stay on OP01 and DC4',()=>{
 const c=context();assert(c.viewDisc('DC').includes('Poder Legislativo'));assert(c.viewDisc('PT').includes('OTHER DISCIPLINE'));assert(c.powLesson(l).includes('Organização dos Poderes · Aula'));assert(c.powLesson(l).includes('data-act="powfinal"'));
 c.ACT.powsub({s:'prac'});assert.equal(c.V.lesson,'OP01');assert.equal(c.V.qFilter,'OP01');assert.equal(c.V.topic,'DC4');assert.equal(c.V.idx,3);assert(c.powPane().includes('QUESTIONS'));assert(c.powPane().includes('pow-q-lesson'));
 c.ACT.powsub({s:'topicreview'});assert(c.powPane().includes(l.cards[0].q));assert(c.powPane().includes('ainda não está completo'));
 c.ACT.powfinal({id:'OP01'});assert.equal(c.trained,'OP01');assert(c.a5SessionLinks(l).includes('data-act="powblock"'));c.ACT.powblock({u:'3'});assert.equal(c.scrolled,'OP01-U4');
 assert(c.unitSourcesHTML(l.units[0]).includes('Constituição Federal'));assert(c.unitSourcesHTML({key:'OLD'}).includes('old sources'));
});
