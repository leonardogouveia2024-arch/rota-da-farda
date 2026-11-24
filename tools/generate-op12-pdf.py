import json,re,html,hashlib,base64,sys,shutil
from pathlib import Path
from pypdf import PdfReader
root=Path(__file__).resolve().parents[1]
payload=json.loads((root/'patches/op12.json').read_text())
data=dict(questions=payload['questions'],pfLessons=[],a5Lessons=[],lessons=[payload['lesson']],sources=payload['sources'],ecaLaw={},cfLaw={},meta={'cutoff':'29/09/2026'})
destination=root/'output/op12'
destination.mkdir(parents=True,exist_ok=True)
input_path=destination/'pdf-input.json'
input_path.write_text(json.dumps(data,ensure_ascii=False))
source=(root/'tools/generate-lesson-pdfs.py').read_text()
source=source.replace("discipline='Direito Constitucional' if id.startswith(('C','A5')) else 'Direitos Humanos e Legislação Extravagante'","discipline='Direito Constitucional'")
source=source.replace("topic='Princípios Fundamentais' if id.startswith('C') else 'Art. 5º - Direitos e garantias fundamentais' if id.startswith('A5') else 'Estatuto da Criança e do Adolescente'","topic='Organização dos Poderes'")
source=source.replace("Aula 17 conferida em 15/11/2026. Nas aulas anteriores, preservado o conteúdo da edição disponível. Corte legislativo: ","Aula 12 conferida em 24/11/2026. Art. 58, caput e §§ 1º, 2º e 4º, com conexões identificadas. Corte legislativo: ")
source=source.replace("colWidths=[(W-92)/len(headers)]*len(headers)","colWidths=([.32*(W-92),.68*(W-92)] if len(headers)==2 else [(W-92)/len(headers)]*len(headers))")
source=source.replace(" def question(q):\n  number=", " def question(q):\n  question_start=len(story)\n  number=")
source=source.replace("seen.add(q['id'])", "seen.add(q['id']);question_parts=story[question_start:];del story[question_start:];story.append(KeepTogether(question_parts))")
source=source.replace("  for card in l['cards']:story +=[para(card['q'],'SubR'),para(card['a'])]", "  for ci,card in enumerate(l['cards']):\n   if ci==4:story +=[PageBreak(),para('CARTÕES DE REVISÃO | CONTINUAÇÃO','HeadingR')]\n   story +=[para(card['q'],'SubR'),para(card['a'])]")
source=source.replace("index={q['id']:q for q in D['questions']}","for name in ['BodyR','LawR','SmallR','CellR']:styles[name].allowWidows=0;styles[name].allowOrphans=0\nindex={q['id']:q for q in D['questions']}")
source=source.replace("para(l['title'],'CoverR')", "para(l['title'].replace(' — art. 58, caput e §§ 1º, 2º e 4º','\\nArt. 58, caput e §§ 1º, 2º e 4º'),'CoverR')")
source=source.replace(" for qx in lessonqs:\n  a=", " for qx in lessonqs:\n  answer_start=len(story)\n  a=")
source=source.replace("  for j,why in enumerate(qx.get('w',[])):story.append(para(chr(65+j)+') '+str(why)))", "  for j,why in enumerate(qx.get('w',[])):story.append(para(chr(65+j)+') '+str(why)))\n  answer_parts=story[answer_start:];del story[answer_start:];story.append(KeepTogether(answer_parts))")
sys.argv=[str(root/'tools/generate-lesson-pdfs.py'),str(input_path),str(destination)]
exec(compile(source,'generate-lesson-pdfs.py','exec'))
pdf=root/'output/op12/pdf/OP12.pdf'
b=pdf.read_bytes()
(root/'patches/op12-pdf.b64').write_text(base64.b64encode(b).decode()+'\n')
(root/'patches/op12-pdf.json').write_text(json.dumps(dict(sha256=hashlib.sha256(b).hexdigest()))+'\n')
shutil.copyfile(pdf,root/'output/op12/pdf/Direito_Constitucional_Organizacao_Poderes_Aula_12_Comissoes_Permanentes_Temporarias_Art_58.pdf')
r=PdfReader(pdf)
print('PDF pronto:',len(r.pages),'páginas,',len(b),'bytes.')

