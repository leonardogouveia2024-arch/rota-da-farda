import {readFileSync} from 'node:fs';
import test from 'node:test';import assert from 'node:assert/strict';import vm from 'node:vm';
const root=process.env.ROTA_TEST_ROOT||'app',patch=process.env.ROTA_TEST_PATCH||'patches';
const parse=file=>JSON.parse(readFileSync(root+'/'+file,'utf8').match(/<script>const DATA=([\s\S]*?);<\/script>/)[1]);
const d=parse('private/app.html'),l=d.oeLessons.find(x=>x.id==='OE17'),qs=d.questions.filter(q=>q.lesson==='OE17');
test('Aula 17 closes the course while preserving the sixteen earlier lessons and question IDs',()=>{
 assert.equal(d.oeLessons.length,17);assert.equal(l.number,17);assert.equal(l.topic,'DC3');
 for(let i=1;i<=16;i++){const id='oe'+String(i).padStart(2,'0'),old=JSON.parse(readFileSync(patch+'/'+id+'.json','utf8'));assert.deepEqual(d.oeLessons[i-1],old.lesson);for(const q of old.questions)assert.deepEqual(d.questions.find(x=>x.id===q.id),q)}
 assert.equal(new Set(d.questions.map(q=>q.id)).size,d.questions.length);assert.equal(d.curriculum.filter(x=>x.t==='DC3').length,1);
 assert.equal(d.oeMeta.planComplete,true);assert.equal(d.oeMeta.questions,204);assert.equal(d.oeMeta.questions,d.questions.filter(q=>q.lesson?.startsWith('OE')).length);assert.equal(d.oeMeta.cards,136);assert.equal(d.oeMeta.cards,d.oeLessons.reduce((n,x)=>n+x.cards.length,0));
 assert(d.curriculum.find(x=>x.t==='DC3').detail.includes('arts. 18 a 43'));
});
test('Six blocks, twelve authorial questions, answer explanations and eight cards form a consistent lesson',()=>{
 assert.equal(l.units.length,6);assert.equal(qs.length,12);assert.equal(l.cards.length,8);assert.equal(qs.filter(q=>q.stage==='inline').length,6);assert.equal(qs.filter(q=>q.stage==='final').length,6);
 l.units.forEach((u,i)=>{assert.equal(u.quiz.length,1);const q=qs.find(q=>q.id===u.quiz[0]);assert.equal(q.unit,i);assert.equal(q.stage,'inline');for(const s of u.sources)assert(d.oeSources.some(x=>x.id===s))});
 for(const q of qs){assert(q.a>=0&&q.a<q.o.length);assert.equal(q.w.length,q.o.length);assert(q.w[q.a].startsWith('Correta.'));assert.equal(q.natureza,'autoral')}
 assert.equal(new Set(l.cards.map(c=>c.id)).size,8);
});
test('Public catalogue withholds new study content; both app scripts and the protected PDF are valid',()=>{
 const p=parse('public/index.html'),pl=p.oeLessons.find(x=>x.id==='OE17');
 assert.equal(p.questions.length,0);assert.deepEqual(pl.units,[]);assert.deepEqual(pl.cards,[]);assert.deepEqual(pl.reviewRows,[]);assert.equal(p.oeMeta.lessons,17);
 for(const file of ['private/app.html','public/index.html'])for(const m of readFileSync(root+'/'+file,'utf8').matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);
 assert.equal(readFileSync(root+'/private/pdfs/OE17.pdf').subarray(0,5).toString(),'%PDF-');
});
test('Previous lesson reaches Aula 17, final navigation identifies DC4, and practice retains the selected lesson',()=>{
 const ui=readFileSync(patch+'/oe17-ui.js','utf8'),state={lesson:'OE17'},ctx={V:state,LM:{OE17:l},OE:[l],ACT:{},DATA:{oeSources:[]},courseForTopic:()=>({}),a5Next:()=>'<p>O tópico 3 segue para regiões e revisão de fechamento.</p><p>Próxima aula: regiões administrativas e revisão de fechamento — art. 43, ainda em preparação.</p>',dcOverview:()=>'',firstOpen:()=>5,listFor:()=>[],savePos:()=>{},render:()=>{},window:{scrollTo:()=>{}},esc:s=>s,lessonStats:()=>({an:0,t:12}),lstate:()=>({read:false}),orgLesson:()=>'<main>AULA17</main>',practicePane:()=>'<main>PRATICA17</main>'};
 vm.createContext(ctx);vm.runInContext(ui,ctx);
 const previous=ctx.a5Next({id:'OE16'});assert(previous.includes('data-id="OE17"'));assert(!previous.includes('ainda em preparação'));
 const end=ctx.a5Next(l);assert(end.includes('Organização dos Poderes'));assert(end.includes('data-t="DC4"'));assert(end.includes('data-s="topicreview"'));
 ctx.ACT.orgsub({s:'prac'});assert.equal(state.lesson,'OE17');assert.equal(state.qFilter,'OE17');assert.equal(state.sub,'prac');assert.equal(state.idx,5);assert(ctx.orgPane().includes('PRATICA17'));
 state.sub='study';const study=ctx.orgPane();assert(study.includes('204 questões'));assert(study.includes('136 cartões'));assert(study.includes('AULA17'));
 ctx.ACT.orgsub({s:'topicreview'});const review=ctx.orgPane();assert(review.includes(l.cards[0].q));assert(review.includes('Abrir aula 17'));
});
