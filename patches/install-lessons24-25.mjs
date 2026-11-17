import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import vm from 'node:vm';
const root=process.argv[2]||'app',patch=process.argv[3]||'patches';
const payloads=JSON.parse(readFileSync(patch+'/lessons24-25.json','utf8')),pdfs=JSON.parse(readFileSync(patch+'/lessons24-25-pdfs.json','utf8'));
if(payloads.map(p=>p.lesson.id).join()!=='A524,A525')throw Error('Ordem inesperada');
for(const p of payloads){const pdf=Buffer.from(pdfs[p.lesson.id].base64,'base64');if(pdf.subarray(0,5).toString()!=='%PDF-'||createHash('sha256').update(pdf).digest('hex')!==pdfs[p.lesson.id].sha256)throw Error('PDF inválido');writeFileSync(root+'/private/pdfs/'+p.lesson.id+'.pdf',pdf)}
for(const [file,full]of [['private/app.html',true],['public/index.html',false]]){
 let h=readFileSync(root+'/'+file,'utf8');const re=/<script>const DATA=([\s\S]*?);<\/script>/,m=h.match(re);if(!m)throw Error('Dados não encontrados');const d=JSON.parse(m[1]);
 if(d.a5Lessons.length!==23||d.a5Lessons.some(l=>['A524','A525'].includes(l.id)))throw Error('Base deve conter exatamente 23 aulas');
 for(const payload of payloads){const l=structuredClone(payload.lesson);if(!full){l.units=[];l.cards=[]}d.a5Lessons.push(l);if(full){d.questions.push(...payload.questions);d.a5Sources.push(...payload.sources)}for(const k of ['lessons','units','questions','inline','final','cards','authoral'])d.a5Meta[k]+=k==='lessons'?1:k==='units'?payload.lesson.units.length:payload.lesson.practiceMeta[k]}
 d.a5Meta.scope=d.a5Meta.scope.replace('As demais aulas estão em preparação.','Aulas 24 e 25: cumprimento da pena, integridade dos presos e amamentação (XLVIII a L); extradição e proteção de brasileiros e estrangeiros (LI e LII). Cada aula contém 12 questões autorais e 8 cartões. As demais aulas estão em preparação.');
 h=h.replace(re,()=>'<script>const DATA='+JSON.stringify(d)+';</script>');
 if(full){const marker='\napplyTheme();render();';if(h.split(marker).length!==2)throw Error('Inicialização inesperada');const ui="var coverBefore2425=a5Cover;a5Cover=function(l){var current=l||a5ActiveLesson(),h=coverBefore2425(current);return ['A524','A525'].includes(current.id)?h.replace('Conferência: 07/11/2026','Conferência: 16/11/2026'):h};";new vm.Script(ui);h=h.replace(marker,()=> '\n'+ui+marker)}writeFileSync(root+'/'+file,h)
}
console.log('Aulas 24 e 25 instaladas com PDFs, 24 questões e 16 cartões.');
