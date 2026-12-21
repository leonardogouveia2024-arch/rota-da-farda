import {readFileSync} from 'node:fs';import {createHash} from 'node:crypto';
import test from 'node:test';import assert from 'node:assert/strict';import vm from 'node:vm';
const root=process.env.ROTA_TEST_ROOT||'app',patch=process.env.ROTA_TEST_PATCH||'patches';
const parse=f=>JSON.parse(readFileSync(root+'/'+f,'utf8').match(/<script>const DATA=([\s\S]*?);<\/script>/)[1]);
const d=parse('private/app.html'),l=d.opLessons[15],qs=d.questions.filter(q=>q.lesson==='OP16');
test('Lesson 16 is added to DC4 without changing lesson 15',()=>{
 assert.equal(d.opLessons.length,16);assert.equal(l.id,'OP16');assert.equal(l.topic,'DC4');
 const old=JSON.parse(readFileSync(patch+'/op15.json','utf8'));assert.deepEqual(d.opLessons[14],old.lesson);
 assert.equal(new Set(d.questions.map(q=>q.id)).size,d.questions.length);assert.equal(d.opMeta.questions,192);assert.equal(d.opMeta.cards,128);
});
test('Six blocks, twelve five-option questions, eight cards',()=>{
 assert.equal(l.units.length,6);assert.equal(qs.length,12);assert.equal(l.cards.length,8);
 for(const q of qs){assert.equal(q.o.length,5);assert.equal(q.w.length,5);assert(q.w[q.a].startsWith('Correta.'))}
});
test('Guest content withheld, PDF matches and server serves OP16',()=>{
 const p=parse('public/index.html');assert.equal(p.questions.length,0);assert.deepEqual(p.opLessons[15].units,[]);assert.deepEqual(p.opLessons[15].cards,[]);
 const pdf=readFileSync(root+'/private/pdfs/OP16.pdf');assert.equal(createHash('sha256').update(pdf).digest('hex'),JSON.parse(readFileSync(patch+'/op16-pdf.json','utf8')).sha256);
 assert(readFileSync(root+'/server.mjs','utf8').includes('OP(?:0[1-9]|1[0-6])'));
});
test('OP16 mantém referências de questões, gabaritos e cartões',()=>{
 assert.deepEqual(qs.map(q=>q.a),[1,3,0,4,2,1,3,2,0,4,1,3]);
 assert.equal(l.reviewRows.length,8);
 assert.equal(qs.filter(q=>q.stage==='final').length,6);
 l.units.forEach((u,i)=>{assert.deepEqual(u.quiz,[qs[i].id]);assert.equal(qs[i].unit,i);assert(u.sources.every(id=>d.opSources.some(s=>s.id===id)))});
 for(const q of qs)assert.equal(q.w.filter(t=>t.startsWith('Correta.')).length,1);
 assert.deepEqual(d.opLessons[13],JSON.parse(readFileSync(patch+'/op14.json')).lesson);
});
