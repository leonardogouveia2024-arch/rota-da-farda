from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from pathlib import Path
import json,hashlib,base64,re
P=Path('patches')
d=json.loads((P/'op16.json').read_text());l=d['lesson'];qs=d['questions']
for n,f in [('R','Regular'),('B','Bold'),('X','ExtraBold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/open-sans/OpenSans-'+f+'.ttf'))
fm.registerFontFamily('R',normal='R',bold='B')
c=Canvas('Aula_16_Iniciativa_das_Leis.pdf',pagesize=(595,842),invariant=1);c.setTitle('Rota da Farda | Aula 16 • Iniciativa das leis')
O='#FF5C00';K='#0D0D0D';W='#FFFFFF';G='#53575A';D='#AB3A00'
def box(x,y,w,h,col):
 c.setFillColor(col);c.rect(x,842-y-h,w,h,stroke=0,fill=1)
def txt(x,y,t,s=10,f='B',col=K):
 c.setFont(f,s);c.setFillColor(col);c.drawString(x,842-y,t)
def p(t,s=10.8,f='R',col=K,gap=7,x=42,w=511,bg=None):
 global y
 t=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',t).replace('\n','<br/>')
 a=Paragraph(t,ParagraphStyle('a',fontName=f,fontSize=s,leading=s*1.36,textColor=col));h=a.wrap(w-(22 if bg else 0),800)[1]
 if bg:box(x,y,w,h+16,bg);box(x,y,3,h+16,O);y+=8;x+=11
 y+=h;a.drawOn(c,x,842-y);y+=gap+(8 if bg else 0)
def page(section,title):
 global y
 box(0,0,595,45,K);box(0,45,595,3,O);txt(42,29,'ROTA DA FARDA',13,'X',W);txt(359,28,'DIREITO CONSTITUCIONAL    /    OP 16',10,'B',W)
 txt(42,78,section,10,'B',D);y=88;p(title,20,'X',gap=13)
 box(42,799,511,1,'#DADADA');txt(42,819,'PMPE 2027     /     ORGANIZAÇÃO DOS PODERES                                      ART. 61   •   CF/88',9,'B',G);txt(525,819,'%02d'%c.getPageNumber(),11,'X')
def end():
 print(c.getPageNumber(),int(y));assert y<805;c.showPage()
def question(i):
 q=qs[i];p(f"{i+1:02}   "+q['q'],10.7,'B',gap=5)
 for a,t in zip('ABCDE',q['o']):p('**'+a+'**    '+t,10.3,gap=2,x=52,w=500)
box(0,0,595,842,K);box(42,53,49,6,O);txt(42,94,'ROTA DA FARDA',18,'X',W);txt(42,155,'DIREITO CONSTITUCIONAL     /     ORGANIZAÇÃO DOS PODERES',11,'B',O)
txt(42,233,'Iniciativa',48,'X',W);txt(42,293,'das leis',48,'X',W);txt(42,343,'AULA 16     /     ART. 61     /     100 MIN',16,'B',O)
y=384;p(l['goal'],15,'R',W,24)
for i,(h,t) in enumerate([('01    INICIATIVA','Quem pode apresentar projetos e como identificar a reserva de iniciativa.'),('02    APLICAÇÃO','Cargos, ministérios e os três requisitos da iniciativa popular.'),('03    TREINO','Responda às questões 1 a 6 durante a leitura e 7 a 12 ao final. Confira os comentários a partir da página 10. Revise na página 14.')]):
 p(h,11,'B',O);p(t,12,'R',W,17)
txt(42,799,'É JUSTO QUE MUITO ME CUSTE O QUE MUITO ME VALE',11,'B',W);c.showPage()
for i,u in enumerate(l['units']):
 page('SESSÃO 0%d     /     UNIDADE 0%d     /     '%(1+i//3,i+1)+u['supportLaw'][0]['title'].upper(),u['title'])
 p(u['supportLaw'][0]['text'],10.1,bg='#F3F3F3')
 for t in u['explain']:p(t,10.3)
 a=u['cases'][0];p('**Na prática**   '+a['text']+' '+a['answer'],10.4,bg='#FFF2EA')
 p('**Armadilhas**   '+' '.join(u['traps']),10.2,col=G);p(u['tips'][0],10.3,'B',D,13)
 question(i);end()
for j in [6,9]:
 page('TREINO FINAL     /     QUESTÕES AUTORAIS','Questões %02d a %02d'%(j+1,j+3))
 for i in range(j,j+3):question(i);y+=22
 end()
for j in range(0,12,3):
 page('GABARITO COMENTADO     /     %02d A %02d'%(j+1,j+3),'Confira seu raciocínio')
 for i in range(j,j+3):
  q=qs[i];p('%02d    /    %s      •      '%(i+1,'ABCDE'[q['a']])+q['i'],11,'B',bg='#FFF2EA')
  for a,t in zip('ABCDE',q['w']):p('**'+a+'**    '+t,10.5,gap=4)
  p(q['p'],10,'B',D,19)
 end()
page('REVISÃO ATIVA     /     08 CARTÕES','Cubra a resposta e tente lembrar')
for i,(a,b) in enumerate(l['reviewRows']):p('%02d    '%(i+1)+a,11,'B',D,3);p(b,10.6,gap=12)
p('FONTES E MÉTODO',10,'B',gap=4)
p('Constituição Federal, art. 61. Conexões com os arts. 60, 84, VI, 128, § 5º, 142 e 144. Corte do projeto em 29/09/2026. <link color="#AB3A00" href="'+d['sources'][0]['url']+'">Consultar texto na Câmara dos Deputados.</link>',9.6)
p('Referências de estilo e tema • Instituto AOCP, PMPE Soldado 2024, questão 48, e PMGO Soldado Músico 2022, questão 23 (formato). As doze questões desta aula são autorais.',9.6);end()
c.save()
b=Path('Aula_16_Iniciativa_das_Leis.pdf').read_bytes()
(P/'op16-pdf.b64').write_bytes(base64.b64encode(b));(P/'op16-pdf.json').write_text(json.dumps(dict(sha256=hashlib.sha256(b).hexdigest())))
