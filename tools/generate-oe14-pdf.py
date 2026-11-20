import json,re,html,hashlib,base64,sys
from pathlib import Path
from pypdf import PdfReader
root=Path(__file__).resolve().parents[1]
payload=json.loads((root/'patches/oe14.json').read_text())
data=dict(questions=payload['questions'],pfLessons=[],a5Lessons=[],lessons=[payload['lesson']],sources=payload['sources'],ecaLaw={},cfLaw={},meta={'cutoff':'29/09/2026'})
out=root/'output/pdf'
out.mkdir(parents=True,exist_ok=True)
input_path=root/'output/oe14-pdf-input.json'
input_path.write_text(json.dumps(data,ensure_ascii=False))
source=(root/'tools/generate-lesson-pdfs.py').read_text()
source=source.replace("discipline='Direito Constitucional' if id.startswith(('C','A5')) else 'Direitos Humanos e Legislação Extravagante'","discipline='Direito Constitucional'")
source=source.replace("topic='Princípios Fundamentais' if id.startswith('C') else 'Art. 5º - Direitos e garantias fundamentais' if id.startswith('A5') else 'Estatuto da Criança e do Adolescente'","topic='Organização do Estado, Administração Pública e militares dos Estados'")
source=source.replace("Aula 17 conferida em 15/11/2026. Nas aulas anteriores, preservado o conteúdo da edição disponível. Corte legislativo: ","Aula 14 conferida em 19/11/2026. EC 140 posterior ao corte identificada separadamente. Corte legislativo: ")
source=source.replace("colWidths=[(W-92)/len(headers)]*len(headers)","colWidths=([.32*(W-92),.68*(W-92)] if len(headers)==2 else [(W-92)/len(headers)]*len(headers))")
source=source.replace("  for card in l['cards']:story +=[para(card['q'],'SubR'),para(card['a'])]", "  for ci,card in enumerate(l['cards']):\n   if ci==4:story +=[PageBreak(),para('CARTÕES DE REVISÃO | CONTINUAÇÃO','HeadingR')]\n   story +=[para(card['q'],'SubR'),para(card['a'])]")
sys.argv=[str(root/'tools/generate-lesson-pdfs.py'),str(input_path),str(root/'output')]
exec(compile(source,'generate-lesson-pdfs.py','exec'))
pdf=root/'output/pdf/OE14.pdf'
b=pdf.read_bytes()
(root/'patches/oe14-pdf.b64').write_text(base64.b64encode(b).decode()+'\n')
(root/'patches/oe14-pdf.json').write_text(json.dumps(dict(sha256=hashlib.sha256(b).hexdigest()),ensure_ascii=False)+'\n')
r=PdfReader(pdf)
print('PDF pronto:',len(r.pages),'páginas,',len(b),'bytes.')

