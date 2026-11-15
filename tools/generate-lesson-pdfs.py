import json,re,html,tarfile,base64,hashlib,sys
from pathlib import Path
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle,KeepTogether,HRFlowable
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('RotaSans','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('RotaSans-Bold','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
pdfmetrics.registerFontFamily('RotaSans',normal='RotaSans',bold='RotaSans-Bold',italic='RotaSans',boldItalic='RotaSans-Bold')
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader
P=Path(sys.argv[2] if len(sys.argv)>2 else 'pdf-package');P.mkdir(parents=True,exist_ok=True);D=json.loads(Path(sys.argv[1]).read_text());OUT=P/'pdf';OUT.mkdir(exist_ok=True)
W,H=A4;ORANGE=colors.HexColor('#e65400');BLACK=colors.HexColor('#111111');GRAY=colors.HexColor('#555555')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyR',fontName='RotaSans',fontSize=10.3,leading=15.3,spaceAfter=9,textColor=BLACK))
styles.add(ParagraphStyle(name='HeadingR',fontName='RotaSans-Bold',fontSize=17,leading=21,spaceBefore=17,spaceAfter=12,keepWithNext=True,textColor=BLACK))
styles.add(ParagraphStyle(name='SubR',fontName='RotaSans-Bold',fontSize=12,leading=16,spaceBefore=10,spaceAfter=7,keepWithNext=True,textColor=ORANGE))
styles.add(ParagraphStyle(name='SmallR',fontName='RotaSans',fontSize=8.2,leading=11.5,spaceAfter=7,textColor=GRAY,splitLongWords=True))
styles.add(ParagraphStyle(name='LawR',fontName='RotaSans',fontSize=10,leading=15,leftIndent=12,borderColor=ORANGE,borderWidth=1,borderPadding=9,spaceBefore=7,spaceAfter=14))
styles.add(ParagraphStyle(name='CoverR',fontName='RotaSans-Bold',fontSize=28,leading=35,spaceAfter=22,textColor=BLACK))
styles.add(ParagraphStyle(name='CellR',fontName='RotaSans',fontSize=8.5,leading=12,spaceAfter=2))
def clean(t):return str(t).replace('\u2011','-').replace('→',' > ').replace('←',' < ').replace('≠',' diferente de ').replace('✓','').replace('★','').replace('☆','').replace('…','...').replace('—','-').replace('–','-')
def rich(t):
 t=html.escape(clean(t));t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t);t=re.sub(r'==(.+?)==',r'<b>\1</b>',t);return t.replace('\n','<br/>')
def para(t,style='BodyR'):return Paragraph(rich(t),styles[style])
def header(c,doc):
 c.saveState();c.setStrokeColor(ORANGE);c.setLineWidth(1);c.line(46,H-35,W-46,H-35);c.setFont('RotaSans-Bold',8);c.setFillColor(BLACK);c.drawString(46,H-28,'ROTA DA FARDA');c.setFont('RotaSans',8);c.setFillColor(GRAY);c.drawRightString(W-46,H-28,doc.lessonid+' | MATERIAL DE ESTUDO');c.setFont('RotaSans',8);c.drawString(46,28,'Estudo. Constância. Conquista.');c.drawRightString(W-46,28,str(doc.page));c.restoreState()
def cover(c,doc):
 c.saveState();c.setFillColor(ORANGE);c.rect(0,H-12,W,12,fill=1,stroke=0);c.setFillColor(GRAY);c.setFont('RotaSans',9);c.drawString(46,28,'ROTA DA FARDA | preparação PMPE');c.restoreState()
def table(headers,rows):
 data=[[para(x,'CellR') for x in headers]]+[[para(x,'CellR') for x in r]for r in rows];t=Table(data,colWidths=[(W-92)/len(headers)]*len(headers),repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#ffe6d7')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),1,ORANGE),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#dddddd')),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]));return t
index={q['id']:q for q in D['questions']}
all_lessons=D['pfLessons']+D['a5Lessons']+D['lessons'];manifest=[]
for l in all_lessons:
 id=l['id'];story=[];doc=SimpleDocTemplate(str(OUT/(id+'.pdf')),pagesize=A4,rightMargin=46,leftMargin=46,topMargin=54,bottomMargin=48,title=l['title'],author='Rota da Farda',pageCompression=1,invariant=1);doc.lessonid=id
 discipline='Direito Constitucional' if id.startswith(('C','A5')) else 'Direitos Humanos e Legislação Extravagante'
 topic='Princípios Fundamentais' if id.startswith('C') else 'Art. 5º - Direitos e garantias fundamentais' if id.startswith('A5') else 'Estatuto da Criança e do Adolescente'
 story += [Spacer(1,65),para('ROTA DA FARDA','SubR'),Spacer(1,18),para(discipline.upper(),'CoverR'),para(topic,'HeadingR'),Spacer(1,20),HRFlowable(width='100%',thickness=3,color=ORANGE),Spacer(1,28),para(('AULA '+str(l.get('number',int(re.search(r'\d+$',id).group()))))+' | '+id,'SubR'),para(l['title'],'CoverR'),para('Lei seca, explicações, exemplos, exercícios e revisão.','BodyR'),Spacer(1,18),para('Arquivo para leitura e anotações no aplicativo de sua preferência. Não inclui suas respostas ou anotações pessoais da plataforma.','SmallR'),para('Aula 17 conferida em 15/11/2026. Nas aulas anteriores, preservado o conteúdo da edição disponível. Corte legislativo: '+str(D['meta'].get('cutoff','conforme edital'))+'.','SmallR'),PageBreak()]
 story +=[para('Objetivo da aula','HeadingR'),para(l['goal'])]
 lessonqs=[q for q in D['questions'] if q.get('lesson')==id];seen=set();question_numbers={q['id']:i+1 for i,q in enumerate(lessonqs)}
 def question(q):
  number=question_numbers[q['id']];story.append(para(f'Questão {number} | {q["id"]}','SubR'));story.append(para(q['q']));
  for j,a in enumerate(q['o']):story.append(para(chr(65+j)+') '+a))
  origin=q.get('origin') or q.get('origem') or q.get('natureza','');story.append(para(str(origin),'SmallR'));story.append(Spacer(1,8));seen.add(q['id'])
 for i,u in enumerate(l['units']):
  story +=[para(f'BLOCO {i+1} | '+u['title'],'HeadingR')]
  law=D['cfLaw'] if id.startswith(('C','A5')) else D['ecaLaw']
  for ref in u.get('refs',[]):
   lines=law.get(ref,[])
   if isinstance(lines,str):lines=[lines]
   parts=u.get('lawParts',{}).get(ref)
   if parts is not None:lines=[lines[n] for n in parts if n<len(lines)]
   if lines:story.append(para('Lei seca | '+('Constituição' if id.startswith(('C','A5')) else 'ECA')+' | art. '+ref,'SubR'));story.extend(para(x,'LawR') for x in lines)
  for s in u.get('supportLaw',[]):story +=[para(s['title'],'SubR'),para(s['text'],'LawR')]
  for text in u.get('explain',[]):story.append(para(text))
  for b in u.get('blocks',[]):
   t=b['t']
   if t=='table':story.append(table(b['head'],b['rows']));story.append(Spacer(1,10))
   elif t=='ul':
    for x in b['items']:story.append(para('- '+x))
   else:story.append(para(b.get('x','')))
  for c in u.get('cases',[]):story +=[para(c['title'],'SubR'),para(c['text']),para('**Entenda:** '+c['answer'])]
  if u.get('traps'):story.append(para('Atenção às pegadinhas','SubR'));story.extend(para('- '+x) for x in u['traps'])
  if u.get('tips'):story.append(para('Para lembrar','SubR'));story.extend(para(x) for x in u['tips'])
  for qid in u.get('quiz',[]):
   if qid in index:question(index[qid])
  story.append(Spacer(1,10))
 if any(q['id']not in seen for q in lessonqs):
  story +=[PageBreak(),para('TREINO FINAL','HeadingR'),para('Resolva antes de consultar o gabarito comentado. Os itens mantêm a identificação e a origem indicadas no acervo.')]
  for item in lessonqs:
   if item['id']not in seen:question(item)
 if l.get('reviewRows'):story +=[PageBreak(),para('MAPA DE REVISÃO','HeadingR'),table(['Tema','O que lembrar'],l['reviewRows'])]
 story +=[PageBreak(),para('GABARITO COMENTADO','HeadingR')]
 for qx in lessonqs:
  a=qx.get('a');a=a if isinstance(a,int) else 0
  story +=[para(f'Questão {question_numbers[qx["id"]]} | {qx["id"]} | Resposta: {chr(65+a)}','SubR'),para(qx.get('e',''))]
  for j,why in enumerate(qx.get('w',[])):story.append(para(chr(65+j)+') '+str(why)))
 if l.get('cards'):
  story +=[PageBreak(),para('CARTÕES DE REVISÃO','HeadingR'),para('Tente responder antes de ler a explicação de cada cartão.')]
  for card in l['cards']:story +=[para(card['q'],'SubR'),para(card['a'])]
 if id.startswith('A5'):
  ids=set(x for u in l['units'] for x in u.get('sources',[]));ss=[s for s in D['a5Sources'] if s['id'] in ids]
 elif id.startswith('C'):ss=D.get('pfSources',[])
 else:ss=D.get('sources',[])
 if isinstance(ss,list) and ss:
  story +=[PageBreak(),para('FONTES E IDENTIFICAÇÃO','HeadingR')]
  for s in ss:
   if not isinstance(s,dict):continue
   story.append(para(s.get('title',s.get('name','Fonte')),'SubR'))
   story.append(para(s.get('note',''),'SmallR'))
   if s.get('url'):story.append(Paragraph('<link href="'+html.escape(s['url'],quote=True)+'" color="#b94700">'+html.escape(s['url'])+'</link>',styles['SmallR']))
 doc.build(story,onFirstPage=cover,onLaterPages=header)
 r=PdfReader(OUT/(id+'.pdf'));assert l['title'].split()[0] in r.pages[0].extract_text();assert 'Objetivo da aula' in r.pages[1].extract_text();assert len(r.pages)>2
 manifest.append({'id':id,'pages':len(r.pages),'bytes':(OUT/(id+'.pdf')).stat().st_size})
 print(id,len(r.pages))
(P/'pdf-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False))
with tarfile.open(P/'pdfs.tar.gz','w:gz') as tf:
 for f in sorted(OUT.glob('*.pdf')):tf.add(f,arcname=f.name)
b64=base64.b64encode((P/'pdfs.tar.gz').read_bytes()).decode();parts=[]
for i,start in enumerate(range(0,len(b64),200000)):
 name=f'pdfs.{i+1:03}.b64';(P/name).write_text(b64[start:start+200000]);parts.append(name)
(P/'pdf-bundle.json').write_text(json.dumps({'parts':parts,'sha256':hashlib.sha256((P/'pdfs.tar.gz').read_bytes()).hexdigest(),'lessons':len(manifest)}))
print('Pacote',len(b64),'em',len(parts),'partes')
