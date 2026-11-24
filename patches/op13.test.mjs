import {readFileSync} from 'node:fs';import {createHash} from 'node:crypto';
import test from 'node:test';import assert from 'node:assert/strict';import vm from 'node:vm';
const root=process.env.ROTA_TEST_ROOT||'app',patch=process.env.ROTA_TEST_PATCH||'patches';
const parse=f=>JSON.parse(readFileSync(root+'/'+f,'utf8').match(/<script>const DATA=([\s\S]*?);<\/script>/)[1]);
const d=parse('private/app.html'),l=d.opLessons[12],qs=d.questions.filter(q=>q.lesson==='OP13');
test('Thirteenth lesson preserves all twelve earlier OP lessons, all OE lessons and the single official DC4 topic',()=>{
 assert.equal(d.opLessons.length,13);assert.equal(l.number,13);assert.equal(l.id,'OP13');assert.equal(l.topic,'DC4');
 for(const id of ['op01','op02','op03','op04','op05','op06','op07','op08','op09','op10','op11','op12',...Array.from({length:17},(_,i)=>'oe'+String(i+1).padStart(2,'0'))]){const old=JSON.parse(readFileSync(patch+'/'+id+'.json','utf8'));assert.deepEqual([...d.opLessons,...d.oeLessons].find(x=>x.id===old.lesson.id),old.lesson);for(const q of old.questions)assert.deepEqual(d.questions.find(x=>x.id===q.id),q)}
 assert.equal(d.opMeta.planComplete,false);assert.equal(d.opMeta.questions,156);assert.equal(d.opMeta.cards,104);assert.equal(d.oeMeta.questions,204);assert.equal(d.oeMeta.planComplete,true);
 assert.equal(new Set(d.questions.map(q=>q.id)).size,d.questions.length);assert.equal(d.curriculum.filter(c=>c.t==='DC4').length,1);assert(d.curriculum.find(c=>c.t==='DC4').detail.includes('Aulas 1 a 13 disponíveis'));
});
test('Six blocks and twelve authored questions have valid sources, answers and eight review cards',()=>{
 assert.equal(l.units.length,6);assert.equal(qs.length,12);assert.equal(l.cards.length,8);assert.equal(qs.filter(q=>q.stage==='inline').length,6);assert.equal(qs.filter(q=>q.stage==='final').length,6);
 l.units.forEach((u,i)=>{const q=qs.find(q=>q.id===u.quiz[0]);assert.equal(q.unit,i);assert.equal(q.stage,'inline');for(const id of u.sources)assert(d.opSources.some(s=>s.id===id))});
 for(const q of qs){assert.equal(q.natureza,'autoral');assert.equal(q.t,'DC4');assert.equal(q.w.length,4);assert(q.a>=0&&q.a<4);assert(q.w[q.a].startsWith('Correta.'))}
 assert.equal(new Set(l.cards.map(c=>c.id)).size,8);
});
test('Guest catalogue withholds study content, scripts parse and installed PDF matches the asset hash',()=>{
 const p=parse('public/index.html'),pl=p.opLessons[12];assert.equal(p.questions.length,0);assert.equal(p.opMeta.lessons,13);assert.equal(pl.id,'OP13');assert.deepEqual(pl.units,[]);assert.deepEqual(pl.cards,[]);assert.deepEqual(pl.reviewRows,[]);
 for(const file of ['private/app.html','public/index.html'])for(const m of readFileSync(root+'/'+file,'utf8').matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);
 const pdf=readFileSync(root+'/private/pdfs/OP13.pdf');assert.equal(pdf.subarray(0,5).toString(),'%PDF-');assert.equal(createHash('sha256').update(pdf).digest('hex'),JSON.parse(readFileSync(patch+'/op13-pdf.json','utf8')).sha256);
});
function context(){const ctx={V:{lesson:'OP13',topic:'DC4',sub:'study',qFilter:'OP13'},LM:{},OP:[],OE:d.oeLessons,TOPICS:{},CARDS:[],DATA:d,ACT:{maptopic:()=>{},study:()=>{},filterlesson:()=>{},lessontrain:o=>{ctx.trained=o.id}},ROTA_AUTH:{user:{id:'test'}},allLessons:()=>d.oeLessons,courseForTopic:()=>null,availableCourses:()=>[],listFor:(k,t)=>d.questions.filter(q=>q.t===t),unitSourcesHTML:()=>'',a5Next:()=>'<p>OTHER COURSE</p>',a5SessionLinks:()=>'<button data-act="a5block">Sessão</button>',a5Lesson:x=>'<main>'+x.id+' Art. 5º · Aula <button data-act="a5final">Treino</button></main>',viewDisc:()=>'<p>OTHER DISCIPLINE</p>',dcOverview:()=>'<article class="card dc-topic-card"><span class="eyebrow">Tópico 4 do edital</span>Aulas em preparação · 20 exercícios<button data-t="DC4">Abrir tópico</button></article>',firstOpen:()=>3,savePos:()=>{},render:()=>{},window:{scrollTo:()=>{}},esc:s=>s,lessonStats:()=>({an:0,t:12}),lstate:()=>({read:false}),practicePane:()=>'<p>PRACTICE</p>',openLesson:id=>{ctx.opened=id},go:()=>{},document:{getElementById:id=>({scrollIntoView:()=>{ctx.scrolled=id}})},openModal:h=>{ctx.modal=h},lessonTopic:x=>x.topic};
 vm.createContext(ctx);for(const file of ['op01-ui.js','op02-ui.js','op03-ui.js','op04-ui.js','op05-ui.js','op06-ui.js','op07-ui.js','op08-ui.js','op09-ui.js','op10-ui.js','op11-ui.js','op12-ui.js','op13-ui.js'])vm.runInContext(readFileSync(patch+'/'+file,'utf8'),ctx);return ctx}
test('Previous lesson links to OP13; selected lesson, final training, sessions and review remain consistent',()=>{
 const c=context();assert.equal(c.CARDS.length,104);assert.equal(c.allLessons().length,30);assert(c.a5Next(d.opLessons[11]).includes('data-id="OP13"'));assert(!c.a5Next(d.opLessons[11]).includes('art. 58, § 3º, ainda em preparação'));assert(c.a5Next(l).includes('art. 59, ainda em preparação'));
 assert(c.powPane().includes('156 questões autorais'));assert(c.powPane().includes('104 cartões'));assert(c.powPane().includes('<main>OP13'));assert(c.dcOverview().includes('13 aulas disponíveis'));
 c.ACT.powsub({s:'prac'});assert.equal(c.V.lesson,'OP13');assert.equal(c.V.qFilter,'OP13');assert.equal(c.listFor('DC','DC4').length,12);assert(c.powPane().includes('PRACTICE'));
 c.ACT.powsub({s:'topicreview'});const review=c.powPane();assert(review.includes(d.opLessons[0].cards[0].q));assert(review.includes(l.cards[0].q));
 c.ACT.powfinal({id:'OP13'});assert.equal(c.trained,'OP13');c.ACT.powblock({u:3});assert.equal(c.scrolled,'OP13-U4');assert(c.unitSourcesHTML(l.units[0]).includes('Constituição Federal'));
});
test('Finishing the twelfth lesson selects the thirteenth lesson, without crossing to another topic',()=>{
 const c=context(),html=readFileSync(root+'/private/app.html','utf8'),start=html.indexOf('function roundLessonContext('),end=html.indexOf('function roundUnsent(',start);assert(start>=0&&end>start);vm.runInContext(html.slice(start,end),c);
 c.V.qFilter='OP12';const first=c.roundLessonContext(d.questions.filter(q=>q.lesson==='OP12'));assert.equal(first.current.id,'OP12');assert.equal(first.next.id,'OP13');
 c.V.qFilter='OP13';const last=c.roundLessonContext(qs);assert.equal(last.current.id,'OP13');assert.equal(last.next,null);
});
