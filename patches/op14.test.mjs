import {readFileSync} from 'node:fs';import {createHash} from 'node:crypto';
import test from 'node:test';import assert from 'node:assert/strict';import vm from 'node:vm';
const root=process.env.ROTA_TEST_ROOT||'app',patch=process.env.ROTA_TEST_PATCH||'patches';
const parse=f=>JSON.parse(readFileSync(root+'/'+f,'utf8').match(/<script>const DATA=([\s\S]*?);<\/script>/)[1]);
const d=parse('private/app.html'),l=d.opLessons[13],qs=d.questions.filter(q=>q.lesson==='OP14');
test('Lesson 14 is added to DC4 without changing lesson 13',()=>{
 assert.equal(d.opLessons.length,14);assert.equal(l.id,'OP14');assert.equal(l.topic,'DC4');
 const old=JSON.parse(readFileSync(patch+'/op13.json','utf8'));assert.deepEqual(d.opLessons[12],old.lesson);
 assert.equal(new Set(d.questions.map(q=>q.id)).size,d.questions.length);assert.equal(d.opMeta.questions,168);assert.equal(d.opMeta.cards,112);
});
test('Six blocks, twelve five-option questions, eight cards',()=>{
 assert.equal(l.units.length,6);assert.equal(qs.length,12);assert.equal(l.cards.length,8);
 for(const q of qs){assert.equal(q.o.length,5);assert.equal(q.w.length,5);assert(q.w[q.a].startsWith('Correta.'))}
});
test('Guest content withheld, PDF matches and server serves OP14',()=>{
 const p=parse('public/index.html');assert.equal(p.questions.length,0);assert.deepEqual(p.opLessons[13].units,[]);assert.deepEqual(p.opLessons[13].cards,[]);
 const pdf=readFileSync(root+'/private/pdfs/OP14.pdf');assert.equal(createHash('sha256').update(pdf).digest('hex'),JSON.parse(readFileSync(patch+'/op14-pdf.json','utf8')).sha256);
 assert(readFileSync(root+'/server.mjs','utf8').includes('OP(?:0[1-9]|1[0-4])'));
});
