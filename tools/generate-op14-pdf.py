import json,re,html,hashlib,base64
from pathlib import Path
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle,KeepTogether,HRFlowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
F='/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('R',F+'DejaVuSans.ttf'));pdfmetrics.registerFont(TTFont('RB',F+'DejaVuSans-Bold.ttf'))
pdfmetrics.registerFontFamily('R',normal='R',bold='RB',italic='R',boldItalic='RB')
root=Path(__file__).resolve().parents[1];D=json.loads((root/'patches/op14.json').read_text());L=D['lesson'];Q=D['questions']
W,H=landscape(A4);O=colors.HexColor('#FF5C00');K=colors.HexColor('#0d0d0d')
def st(n,size=13,font='R',color=K,**kw):return ParagraphStyle(n,fontName=font,fontSize=size,leading=size*1.5,textColor=color,spaceAfter=8,**kw)
B=st('b');HD=st('h',18,'RB',keepWithNext=True);SUB=st('s',14,'RB',colors.HexColor('#c24600'),keepWithNext=True);COVER=st('c',28,'RB')
def box(name,fill):return st(name,backColor=colors.HexColor(fill),borderColor=O,borderWidth=1,borderPadding=10,leftIndent=11,rightIndent=11,spaceBefore=10)
LAW=box('l','#fff1e8');EX=box('e','#f1f1f1')
def rich(t):return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(str(t))).replace('\n','<br/>')
def p(t,s=B):return Paragraph(rich(t),s)
def table(head,rows):
 n=len(head);w=W-92;cols=[.3*w,.7*w] if n==2 else [w/n]*n
 t=Table([[p('**'+x+'**') for x in head]]+[[p(x) for x in r] for r in rows],colWidths=cols,repeatRows=1)
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#ffe0cc')),('GRID',(0,0),(-1,-1),.5,colors.HexColor('#bbbbbb')),('VALIGN',(0,0),(-1,-1),'TOP')]));return t
def question(q,n):return KeepTogether([p(f'Questão {n}',SUB),p(q['q'])]+[p(chr(65+j)+') '+o) for j,o in enumerate(q['o'])]+[p('Questão autoral no estilo AOCP.')])
s=[Spacer(1,50),p('ROTA DA FARDA',SUB),p('DIREITO CONSTITUCIONAL',COVER),p('Organização dos Poderes · Poder Legislativo (item 4 do edital)',HD),HRFlowable(width='100%',thickness=3,color=O),Spacer(1,20),p('AULA 14',SUB),p(L['title'],COVER),p('PMPE · Soldado · corte legislativo: 29/09/2026'),PageBreak(),p('Objetivos de aprendizagem',HD),p(L['goal'])]
for i,u in enumerate(L['units']):
 s.append(p(f'{i+1}. {u["title"]}',HD))
 for x in u['supportLaw']:s+=[p(x['title'],SUB),p(x['text'],LAW)]
 s+=[p('Em linguagem simples',SUB)]+[p(x) for x in u['explain']]
 for b in u['blocks']:s+=[table(b['head'],b['rows']),Spacer(1,10)]
 for c in u['cases']:s+=[KeepTogether([p(c['title'],SUB),p(c['text']+'\n**Entenda:** '+c['answer'],EX)])]
 s+=[p('Atenção: pegadinhas',SUB)]+[p('• '+x) for x in u['traps']]+[p('**Bizu:** '+u['tips'][0].replace('**',''))]
s+=[PageBreak(),p('Resumo estratégico',HD),table(['Pergunta','Resposta'],L['reviewRows']),PageBreak(),p('Questões para fixação',HD)]
s+=[question(q,n+1) for n,q in enumerate(Q)]
s+=[PageBreak(),p('Gabarito comentado',HD)]
for n,q in enumerate(Q):
 s+=[KeepTogether([p(f'Questão {n+1} · Resposta: {chr(65+q["a"])}',SUB),p(q['e'])]+[p(chr(65+j)+') '+w) for j,w in enumerate(q['w'])]+[p('**Pegadinha:** '+q['p'])])]
s+=[PageBreak(),p('Cartões de revisão',HD),table(['Pergunta','Resposta'],[[c['q'],c['a']] for c in L['cards']]),PageBreak(),p('Minhas anotações',HD)]
for _ in range(6):s+=[Spacer(1,38),HRFlowable(width='100%',thickness=.8,color=colors.HexColor('#888888'))]
out=root/'output/op14';out.mkdir(parents=True,exist_ok=True);pdf=out/'OP14.pdf'
def page(c,d):
 c.setStrokeColor(O);c.line(46,H-32,W-46,H-32);c.setFont('RB',9);c.drawString(46,H-25,'ROTA DA FARDA');c.setFont('R',9);c.drawRightString(W-46,24,str(d.page))
SimpleDocTemplate(str(pdf),pagesize=(W,H),leftMargin=46,rightMargin=46,topMargin=50,bottomMargin=44,title=L['title'],author='Rota da Farda',invariant=1).build(s,onFirstPage=page,onLaterPages=page)
b=pdf.read_bytes();(root/'patches/op14-pdf.b64').write_text(base64.b64encode(b).decode()+'\n');(root/'patches/op14-pdf.json').write_text(json.dumps(dict(sha256=hashlib.sha256(b).hexdigest()))+'\n')
print(len(PdfReader(pdf).pages),'páginas')
