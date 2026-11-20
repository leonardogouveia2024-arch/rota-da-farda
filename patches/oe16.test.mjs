import {readFileSync} from 'node:fs';
import test from 'node:test';import assert from 'node:assert/strict';import vm from 'node:vm';
const root=process.env.ROTA_TEST_ROOT||'app',patch=process.env.ROTA_TEST_PATCH||'patches';
const parse=file=>JSON.parse(readFileSync(root+'/'+file,'utf8').match(/<script>const DATA=([\s\S]*?);<\/script>/)[1]);
const d=parse('private/app.html'),l=d.oeLessons.find(x=>x.id==='OE16'),qs=d.questions.filter(q=>q.lesson==='OE16');
test('Aula 16 preserves all earlier lessons, question IDs and curriculum topic',()=>{
 assert.equal(d.oeLessons.length,16);assert.equal(l.number,16);assert.equal(l.topic,'DC3');
 for(let i=1;i<=15;i++){const id='oe'+String(i).padStart(2,'0'),old=JSON.parse(readFileSync(patch+'/'+id+'.json','utf8'));assert.deepEqual(d.oeLessons[i-1],old.lesson);for(const q of old.questions)assert.deepEqual(d.questions.find(x=>x.id===q.id),q)}
 assert.equal(new Set(d.questions.map(q=>q.id)).size,d.questions.length);assert.equal(d.curriculum.filter(x=>x.t==='DC3').length,1);
 assert.equal(d.oeMeta.planComplete,false);assert.equal(d.oeMeta.questions,d.questions.filter(q=>q.lesson?.startsWith('OE')).length);assert.equal(d.oeMeta.cards,d.oeLessons.reduce((n,x)=>n+x.cards.length,0));
});
test('Six blocks connect to six inline questions; twelve questions have valid answers and eight review cards',()=>{
 assert.equal(l.units.length,6);assert.equal(qs.length,12);assert.equal(l.cards.length,8);assert.equal(qs.filter(q=>q.stage==='inline').length,6);assert.equal(qs.filter(q=>q.stage==='final').length,6);
 l.units.forEach((u,i)=>{assert.equal(u.quiz.length,1);const q=qs.find(q=>q.id===u.quiz[0]);assert.equal(q.unit,i);assert.equal(q.stage,'inline');for(const s of u.sources)assert(d.oeSources.some(x=>x.id===s))});
 for(const q of qs){assert(q.a>=0&&q.a<q.o.length);assert.equal(q.w.length,q.o.length);assert(q.w[q.a].startsWith('Correta.'));assert.equal(q.natureza,'autoral')}
 assert.equal(new Set(l.cards.map(c=>c.id)).size,8);
});
test('Public catalogue withholds new lesson body, review answers, cards and questions; PDF and scripts are valid',()=>{
 const p=parse('public/index.html'),pl=p.oeLessons.find(x=>x.id==='OE16');
 assert.equal(p.questions.length,0);assert.deepEqual(pl.units,[]);assert.deepEqual(pl.cards,[]);assert.deepEqual(pl.reviewRows,[]);
 for(const file of ['private/app.html','public/index.html'])for(const m of readFileSync(root+'/'+file,'utf8').matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);
 assert.equal(readFileSync(root+'/private/pdfs/OE16.pdf').subarray(0,5).toString(),'%PDF-');
});
test('Previous lesson opens Aula 16; practice retains selected lesson and filter; last lesson identifies next topic',()=>{
 const ui=readFileSync(patch+'/oe16-ui.js','utf8'),state={lesson:'OE16'},ctx={V:state,LM:{OE16:l},OE:[l],ACT:{},DATA:{oeSources:[]},courseForTopic:()=>({}),a5Next:()=>'<p>Próxima aula: militares dos Estados, do Distrito Federal e dos Territórios — art. 42, ainda em preparação.</p>',dcOverview:()=>'',firstOpen:()=>5,listFor:()=>[],savePos:()=>{},render:()=>{},window:{scrollTo:()=>{}}};
 vm.createContext(ctx);vm.runInContext(ui,ctx);
 assert(ctx.a5Next({id:'OE15'}).includes('data-id="OE16"'));
 assert(ctx.a5Next(l).includes('regiões administrativas e revisão de fechamento — art. 43'));
 ctx.ACT.orgsub({s:'prac'});assert.equal(state.lesson,'OE16');assert.equal(state.qFilter,'OE16');assert.equal(state.sub,'prac');assert.equal(state.idx,5);
});

