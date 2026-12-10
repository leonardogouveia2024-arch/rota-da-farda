import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/'patches'
CF='https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm'
units=[];questions=[]
def dry(t,x):return dict(title='Lei seca | '+t,text=x)
def unit(title,law,explain,case,answer,traps,tip,blocks=None):
 i=len(units);units.append(dict(key=f'OP14-U{i+1}',title=title,refs=[],lawParts={},supportLaw=law,explain=explain,blocks=blocks or [],cases=[dict(title='Exemplo prático',text=case,answer=answer)],traps=traps,tips=[tip],sources=['op14_cf']+(['op14_stf'] if i==1 else []),quiz=[f'OP14-A{i+1:02}']))
def tab(head,rows):return dict(t='table',head=head,rows=rows)

unit('O que são as espécies normativas',
[dry('art. 59','Art. 59. O processo legislativo compreende a elaboração de: I - emendas à Constituição; II - leis complementares; III - leis ordinárias; IV - leis delegadas; V - medidas provisórias; VI - decretos legislativos; VII - resoluções.\nParágrafo único. Lei complementar disporá sobre a elaboração, redação, alteração e consolidação das leis.')],
['Esta aula pertence ao item 4 do edital de Soldado, **Organização dos Poderes: Poder Legislativo**. Fazer normas é a função principal desse Poder.',
 '**Em outras palavras:** processo legislativo é o caminho para criar normas. **Espécie normativa** é o tipo de norma que sai desse caminho.',
 'São **sete**. Para memorizar: **E**mendas, leis **C**omplementares, leis **O**rdinárias, leis **D**elegadas, **M**edidas provisórias, **D**ecretos legislativos e **R**esoluções.',
 '**Fora da lista:** decreto do Presidente ou do Governador, portaria e instrução normativa. São atos do Poder Executivo ou da administração, não espécies do art. 59.'],
'O comandante de um batalhão publica uma portaria sobre a escala de serviço.','A portaria organiza o serviço interno. Ela **não** é espécie normativa do art. 59.',
['Incluir decreto do Executivo ou portaria no art. 59.','Trocar decreto legislativo por decreto presidencial.'],'**São 7 espécies. Decreto do Presidente não está entre elas.**')

unit('Lei complementar e lei ordinária',
[dry('art. 69','Art. 69. As leis complementares serão aprovadas por maioria absoluta.'),dry('art. 47','Art. 47. Salvo disposição constitucional em contrário, as deliberações de cada Casa e de suas Comissões serão tomadas por maioria dos votos, presente a maioria absoluta de seus membros.')],
['**Lei ordinária** é a lei comum. Quando a Constituição diz apenas "a lei disporá", em regra está falando dela. É aprovada por **maioria simples**: mais votos a favor que contra, desde que esteja presente a maioria absoluta dos membros.',
 '**Lei complementar** é usada só nos assuntos que a Constituição **reservou expressamente** a ela. Exige **maioria absoluta**: mais da metade de **todos** os membros. Na Câmara (513), são 257 votos; no Senado (81), 41.',
 '**Não há hierarquia** entre elas, segundo o entendimento que prevalece no STF (RE 377.457). A diferença está no **assunto** e no **quórum** (número mínimo para aprovar). A Constituição está acima das duas.'],
'No Senado, estão presentes 50 senadores. Um projeto recebe 30 votos a favor e 20 contra.','Se for **lei ordinária**, está aprovado nessa votação. Se for **lei complementar**, não: faltaram votos para chegar a 41.',
['Dizer que lei complementar é superior à lei ordinária.','Calcular maioria absoluta sobre os presentes.','Dizer que lei complementar pode ser exigida de forma implícita para qualquer assunto importante.'],'**Complementar: assunto reservado + maioria absoluta. Ordinária: regra geral + maioria simples.**',
[tab(['Ponto','Lei ordinária','Lei complementar'],[['Assunto','Regra geral','Só o reservado pela Constituição'],['Aprovação','Maioria simples (art. 47)','Maioria absoluta (art. 69)'],['Hierarquia entre si','Não há','Não há']])])

unit('Emenda à Constituição',
[dry('art. 60, § 2º','§ 2º A proposta será discutida e votada em cada Casa do Congresso Nacional, em dois turnos, considerando-se aprovada se obtiver, em ambos, três quintos dos votos dos respectivos membros.')],
['**Emenda constitucional** é a norma que **muda o texto da Constituição**: acrescenta, altera ou retira regras. Depois de aprovada, passa a ter força de Constituição.',
 '**Na prática:** é muito mais difícil aprová-la. São **dois turnos** em cada Casa, com **três quintos** dos membros em cada votação (308 Deputados e 49 Senadores).',
 'Quem promulga (declara que a norma existe e deve ser cumprida) são as **Mesas da Câmara e do Senado**. Não há sanção nem veto do Presidente. Quem pode propor, os limites e o passo a passo ficam para a aula própria.'],
'Um projeto de lei ordinária tenta mudar uma regra escrita na própria Constituição.','Não pode. Para mudar o texto constitucional é preciso **emenda**.',
['Dizer que o Presidente sanciona emenda.','Trocar três quintos por maioria absoluta ou dois terços.'],'**PEC: 2 Casas, 2 turnos, 3/5, sem sanção.**')

unit('Medida provisória',
[dry('art. 62, caput','Art. 62. Em caso de relevância e urgência, o Presidente da República poderá adotar medidas provisórias, com força de lei, devendo submetê-las de imediato ao Congresso Nacional.')],
['**Medida provisória (MP)** é um ato do **Presidente** que já **vale como lei desde a publicação**, mas precisa ser examinado pelo Congresso. Exige **relevância e urgência**, as duas juntas.',
 '**Prazo:** 60 dias, prorrogáveis uma vez por mais 60. O prazo fica suspenso no recesso. Se não virar lei no prazo, a MP **perde a eficácia desde a edição**, e o Congresso disciplina por **decreto legislativo** os efeitos que ela produziu (§§ 3º, 4º e 11 do art. 62).',
 '**Alguns assuntos proibidos** (art. 62, § 1º): nacionalidade, cidadania, direitos políticos, direito eleitoral, direito **penal**, processual penal e processual civil, e matéria **reservada a lei complementar**. Há outras vedações no mesmo parágrafo.'],
'Diante de uma onda de crimes, o Presidente pensa em criar um novo crime por medida provisória.','Não pode. **MP não trata de direito penal**, mesmo que o caso pareça urgente.',
['Dizer que a MP só vale depois de aprovada.','Trocar "relevância e urgência" por "relevância ou urgência".','Permitir MP em matéria de lei complementar ou penal.'],'**MP: Presidente, relevância E urgência, força de lei imediata, 60 + 60 dias.**')

unit('Lei delegada',
[dry('art. 68, caput e § 2º','Art. 68. As leis delegadas serão elaboradas pelo Presidente da República, que deverá solicitar a delegação ao Congresso Nacional.\n§ 2º A delegação ao Presidente da República terá a forma de resolução do Congresso Nacional, que especificará seu conteúdo e os termos de seu exercício.')],
['**Traduzindo:** o Presidente **pede licença** ao Congresso para fazer uma lei. O Congresso autoriza por **resolução**, dizendo o assunto e os limites.',
 '**Não se delega** (art. 68, § 1º): competências exclusivas do Congresso e privativas da Câmara ou do Senado; matéria de lei complementar; organização do Judiciário e do Ministério Público; nacionalidade, cidadania, direitos individuais, políticos e eleitorais; planos plurianuais, diretrizes orçamentárias e orçamentos.',
 'Se o Presidente passar dos limites, o Congresso pode **sustar** (suspender) a parte que exagerou (art. 49, V).'],
'O Congresso autoriza o Presidente a legislar sobre um tema, mas ele inclui outro assunto no texto.','O Congresso pode sustar o que **ultrapassou a delegação**.',
['Trocar a resolução por decreto legislativo na delegação.','Dizer que o Presidente delega a si mesmo.','Permitir lei delegada sobre direitos individuais.'],'**Delegada: o Presidente pede; o Congresso autoriza por RESOLUÇÃO.**',
[tab(['Ponto','Medida provisória','Lei delegada'],[['Pede autorização antes?','Não','Sim'],['Requisito','Relevância e urgência','Delegação por resolução'],['Quem elabora','Presidente','Presidente']])])

unit('Decreto legislativo e resolução',
[dry('art. 49, caput e V','Art. 49. É da competência exclusiva do Congresso Nacional: [...] V - sustar os atos normativos do Poder Executivo que exorbitem do poder regulamentar ou dos limites de delegação legislativa;')],
['**Decreto legislativo** é, em regra, usado nas **competências exclusivas do Congresso** (art. 49), como aprovar tratados internacionais. Também regula os efeitos de MP rejeitada ou que perdeu a eficácia.',
 '**Resolução** é usada, em regra, nas **competências privativas da Câmara e do Senado** (arts. 51 e 52), e também pelo Congresso para **delegar** ao Presidente a lei delegada.',
 '**Ponto comum:** nas competências dos arts. 49, 51 e 52, **não há sanção nem veto** do Presidente (art. 48, caput).'],
'O Senado vai tratar de assunto de sua competência privativa do art. 52; o Congresso vai aprovar um tratado.','Em regra, o Senado usa **resolução**. O Congresso usa **decreto legislativo**.',
['Confundir decreto legislativo (Congresso) com decreto (Chefe do Executivo).','Exigir sanção presidencial.'],'**Art. 49: decreto legislativo. Arts. 51 e 52: resolução. Sem sanção.**',
[tab(['Espécie','Palavra-chave'],[['Emenda','Muda a Constituição; 3/5 em 2 turnos'],['Lei complementar','Matéria reservada; maioria absoluta'],['Lei ordinária','Regra geral; maioria simples'],['Lei delegada','Presidente autorizado por resolução'],['Medida provisória','Relevância e urgência; Presidente'],['Decreto legislativo','Competência do Congresso (art. 49)'],['Resolução','Câmara e Senado; delegação']])])

def q(u,stem,opts,a,whys,basis,trap,stage):
 assert len(opts)==len(whys)==5
 i=len(questions)+1;whys=list(whys);whys[a]='Correta. '+whys[a]
 questions.append(dict(id=f'OP14-A{i:02}',d='DC',t='DC4',lesson='OP14',unit=u,q=stem,o=opts,a=a,w=whys,e=basis,i=basis,p=trap,c='CORRETA',x=None,ref=None,natureza='autoral',origin='Autoral no estilo AOCP · Organização dos Poderes · Aula 14 · '+('fixação' if stage=='inline' else 'treino final'),source=CF,format='mc',stage=stage))
I='inline';F='final'
q(0,'Assinale a alternativa que apresenta uma espécie normativa prevista no art. 59 da Constituição.',['Portaria ministerial.','Decreto regulamentar.','Resolução.','Instrução normativa.','Ordem de serviço.'],2,['É ato administrativo.','É ato do Chefe do Executivo, fora da lista.','Está no inciso VII.','É ato administrativo.','É ato interno da administração.'],'Fundamento: art. 59, VII.','Atos do Executivo parecidos no nome não entram na lista.',I)
q(1,'Sobre leis complementares e ordinárias, é correto afirmar que',['a lei complementar é hierarquicamente superior à ordinária.','ambas exigem maioria absoluta.','a lei ordinária só trata de matéria expressamente reservada.','a lei complementar exige maioria absoluta e trata de matéria reservada pela Constituição.','a maioria absoluta é calculada sobre os parlamentares presentes.'],3,['Não há hierarquia entre elas.','A ordinária segue, em regra, a maioria simples.','A reserva expressa caracteriza a complementar.','Reúne os dois traços da lei complementar.','Calcula-se sobre o total de membros.'],'Fundamento: arts. 47 e 69.','Diferença é de matéria e quórum, não de hierarquia.',I)
q(2,'Uma proposta de emenda à Constituição é aprovada quando obtém, em cada Casa,',['maioria simples, em um turno.','maioria absoluta, em dois turnos.','três quintos dos votos dos respectivos membros, em dois turnos.','dois terços dos presentes, em dois turnos.','três quintos dos presentes, em um turno.'],2,['Quórum e turnos errados.','Quórum errado.','Repete o art. 60, § 2º.','Fração e base erradas.','Base e turnos errados.'],'Fundamento: art. 60, § 2º.','Três quintos dos MEMBROS, nos dois turnos.',I)
q(3,'Em caso de relevância e urgência, o Presidente da República poderá adotar medida provisória, que',['só produz efeitos após aprovação do Congresso.','tem força de lei e deve ser submetida de imediato ao Congresso Nacional.','tem força de emenda constitucional.','depende de delegação prévia por resolução.','é submetida apenas ao Senado Federal.'],1,['Produz efeitos desde a edição.','Repete o art. 62.','Tem força de lei, não de emenda.','Delegação é da lei delegada.','Vai ao Congresso Nacional.'],'Fundamento: art. 62, caput.','Não misture MP com lei delegada.',I)
q(4,'A delegação ao Presidente da República para elaborar lei delegada terá a forma de',['decreto legislativo do Congresso Nacional.','lei complementar.','resolução do Congresso Nacional.','resolução apenas da Câmara dos Deputados.','decreto do próprio Presidente.'],2,['A Constituição indica resolução.','Não é lei.','Repete o art. 68, § 2º.','É ato do Congresso, não de uma só Casa.','Ninguém delega a si mesmo.'],'Fundamento: art. 68, § 2º.','Troca clássica: resolução por decreto legislativo.',I)
q(5,'Se um ato normativo do Poder Executivo ultrapassar os limites da delegação legislativa,',['o Congresso Nacional pode sustá-lo.','apenas o próprio Presidente pode suspendê-lo.','o Senado deve sancioná-lo.','o ato se transforma em emenda.','nenhum controle parlamentar é possível.'],0,['É competência exclusiva do Congresso.','A Constituição dá esse poder ao Congresso.','O Senado não sanciona atos.','Não existe essa transformação.','O art. 49, V, prevê o controle.'],'Fundamento: art. 49, V.','Sustar é suspender o excesso.',I)
q(0,'Um estudante listou: emendas à Constituição, leis ordinárias, medidas provisórias, decretos do Governador e resoluções. Qual item NÃO consta do art. 59?',['Emendas à Constituição.','Leis ordinárias.','Medidas provisórias.','Decretos do Governador.','Resoluções.'],3,['Inciso I.','Inciso III.','Inciso V.','O art. 59 prevê decretos legislativos, não decretos do Executivo.','Inciso VII.'],'Fundamento: art. 59.','Leia o enunciado: ele pede o que NÃO consta.',F)
q(1,'Na Câmara dos Deputados, composta por 513 membros, estão presentes 400. Para aprovar um projeto de lei complementar, são necessários, no mínimo,',['201 votos.','257 votos.','308 votos.','342 votos.','129 votos.'],1,['Seria mais da metade só dos presentes.','Maioria absoluta de 513.','É três quintos, usado em emenda.','É dois terços.','Não corresponde à maioria absoluta.'],'Fundamento: art. 69.','O número de presentes não muda a base.',F)
q(3,'Segundo a Constituição, é vedada a edição de medida provisória sobre',['qualquer assunto administrativo.','direito penal.','assunto que seja urgente.','qualquer assunto econômico.','todo e qualquer direito.'],1,['Não há vedação genérica.','Vedação do art. 62, § 1º, I, b.','Urgência é requisito, ao lado da relevância.','Não há vedação genérica.','Generalização indevida.'],'Fundamento: art. 62, § 1º, I, b.','Desconfie de "qualquer" e "todo".',F)
q(4,'NÃO pode ser objeto de lei delegada a legislação sobre',['direitos individuais.','um tema administrativo não vedado.','matéria autorizada em resolução e fora das proibições.','assunto de lei ordinária não excluído pela Constituição.','tema econômico não excluído pela Constituição.'],0,['Vedação do art. 68, § 1º, II.','Não está vedado.','É o caso normal de delegação.','Pode ser delegado.','Pode ser delegado.'],'Fundamento: art. 68, § 1º, II.','Direitos individuais, políticos e eleitorais ficam fora.',F)
q(5,'Em regra, o Congresso Nacional trata das matérias de sua competência exclusiva, do art. 49, por meio de',['lei ordinária com sanção.','medida provisória.','decreto legislativo, sem sanção presidencial.','portaria.','lei delegada.'],2,['O art. 48 dispensa a sanção nesses casos.','MP é do Presidente.','É o instrumento usual dessas competências.','É ato administrativo.','É elaborada pelo Presidente.'],'Fundamento: arts. 48, caput, 49 e 59, VI.','Decreto legislativo não é decreto do Presidente.',F)
q(3,'Uma medida provisória não foi convertida em lei no prazo constitucional, já considerada a prorrogação. Em regra, ela',['passa a valer definitivamente.','é prorrogada sem limite.','vira lei delegada.','perde a eficácia desde a edição.','vira emenda à Constituição.'],3,['O silêncio não aprova MP.','A prorrogação é uma só.','Não há conversão automática.','Art. 62, § 3º, com ressalva dos §§ 11 e 12 sobre relações já constituídas.','Não há essa conversão.'],'Fundamento: art. 62, § 3º.','Decurso de prazo não é aprovação.',F)

cards=[('Quais são as 7 espécies do art. 59?','Emendas, leis complementares, ordinárias e delegadas, medidas provisórias, decretos legislativos e resoluções.'),
('Qual a diferença entre lei complementar e ordinária?','Matéria e quórum. Complementar: assunto reservado e maioria absoluta. Ordinária: regra geral e maioria simples.'),
('Há hierarquia entre lei complementar e ordinária?','Não, segundo o entendimento que prevalece no STF.'),
('Como se aprova uma emenda?','Duas Casas, dois turnos, três quintos dos membros. Sem sanção.'),
('Quais os requisitos da MP?','Relevância e urgência.'),
('Qual o prazo da MP?','60 dias, prorrogáveis uma vez por mais 60.'),
('Quem autoriza a lei delegada e como?','O Congresso Nacional, por resolução.'),
('Decreto legislativo ou resolução?','Em regra: art. 49, decreto legislativo; arts. 51 e 52, resolução.')]
review=[[a,b] for a,b in cards]
cards=[dict(id=f'OP14-F{i+1}',q=a,a=b,lesson='OP14') for i,(a,b) in enumerate(cards)]
lesson=dict(id='OP14',topic='DC4',number=14,title='Processo legislativo: espécies normativas — art. 59',goal='Reconhecer as sete espécies normativas, diferenciar lei complementar de ordinária e medida provisória de lei delegada, e saber para que servem emendas, decretos legislativos e resoluções.',minutes=100,units=units,cards=cards,sessions=[dict(title='Sessão 1 · espécies, leis e emenda',start=0,end=2),dict(title='Sessão 2 · MP, delegada, decretos e resoluções',start=3,end=5)],practiceMeta=dict(questions=12,inline=6,final=6,authoral=12,adapted=0,cards=8),reviewRows=review)
sources=[dict(id='op14_cf',title='Constituição Federal — arts. 47 a 49, 59, 60, 62, 68 e 69',url=CF,note='Corte de 29/09/2026; conferência em 10/12/2026. Item 4 do edital: Poder Legislativo.'),dict(id='op14_stf',title='STF — RE 377.457: relação entre lei complementar e lei ordinária',url='https://portal.stf.jus.br/jurisprudenciaRepercussao/tema.asp?num=71',note='Não há hierarquia formal; a distinção é de matéria reservada.')]
assert len(units)==6 and len(questions)==12 and len(cards)==8
(P/'op14.json').write_text(json.dumps(dict(lesson=lesson,questions=questions,sources=sources),ensure_ascii=False,indent=2)+'\n')
print('OP14 ok', [x['a'] for x in questions])
