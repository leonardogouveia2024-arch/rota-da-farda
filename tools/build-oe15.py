import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/'patches'
CF='https://www.planalto.gov.br/ccivil_03/constituicao/constituicaocompilado.htm'
S21='https://portal.stf.jus.br/jurisprudencia/sumariosumulas.asp?base=30&sumula=2106'
STF41='https://portal.stf.jus.br/constituicao-supremo/artigo.asp?abrirArtigo=41&abrirBase=CF'
T1022='https://portal.stf.jus.br/jurisprudenciaRepercussao/verAndamentoProcesso.asp?classeProcesso=RE&incidente=4245763&numeroTema=1022'
LAW9801='https://www.planalto.gov.br/ccivil_03/leis/l9801.htm'
units=[]
def unit(title,explain,case,answer,traps,tip,sources,law=None):
 i=len(units)
 units.append(dict(key=f'OE15-U{i+1}',title=title,refs=[],lawParts={},explain=explain,cases=[dict(title='Aplique ao caso',text=case,answer=answer)],traps=traps,tips=[tip],sources=sources,supportLaw=law or [],quiz=[f'OE15-A{i+1:02}']))
unit(
 'Estabilidade: o que é e quais requisitos precisam ser reunidos',
 [
 'Esta é a **Aula 15 do tópico 3**, sobre **estabilidade dos servidores públicos — art. 41**. Seguimos o **corte legislativo de 29/09/2026**, com conferência das fontes em **20/11/2026**. Os arts. 169 e 247, o art. 19 do ADCT e a jurisprudência aparecem como conexões identificadas para compreender a regra e suas exceções.',
 '**Estabilidade** é uma proteção do vínculo com o serviço público: a Administração não pode afastar o servidor estável apenas porque uma chefia mudou de preferência. Há requisitos para adquirir essa proteção e hipóteses constitucionais para perder o cargo. Estável não significa intocável nem dispensado de trabalhar adequadamente.',
 '**Art. 41, caput:** a regra exige servidor **nomeado para cargo de provimento efetivo**, **em virtude de concurso público**, e **três anos de efetivo exercício**. Acrescente a condição do **§ 4º**: **avaliação especial de desempenho por comissão instituída para essa finalidade**. Leia os dispositivos em conjunto.',
 '**Cargo efetivo não é estabilidade imediata.** Efetividade diz respeito ao modo de provimento do cargo. A pessoa pode estar regularmente nomeada em cargo efetivo e ainda não ter adquirido estabilidade. Aprovação no concurso, nomeação, posse e exercício são etapas distintas; o prazo constitucional usa **efetivo exercício**, não a data da inscrição ou da publicação do resultado.',
 '**Estágio probatório** é o período de avaliação da aptidão e da capacidade para o cargo. **Estabilidade** é a garantia adquirida quando atendidos os requisitos constitucionais. Os assuntos se relacionam, mas as palavras não são sinônimas. Não trate o cumprimento do tempo como dispensa da avaliação exigida pelo § 4º.',
 'Exemplo: Júlia, aprovada em concurso e já em exercício de cargo efetivo, ainda está sendo avaliada. Ela é efetiva, mas não pode afirmar que ficou estável no primeiro dia. Ao analisar tempo, também não some automaticamente todo afastamento como se todo dia do calendário fosse necessariamente dia de efetivo exercício; observe as regras aplicáveis.',
 '**Não generalize o destinatário:** ocupação exclusivamente em comissão e contratação temporária não geram, por simples passagem de três anos, a estabilidade do art. 41. Empregados de empresas estatais e a estabilidade excepcional do ADCT têm distinções próprias, retomadas no bloco 6. Os militares estaduais também possuem disciplina própria, estudada na próxima aula.',
 '**Fórmula para a prova:** concurso + nomeação para **cargo efetivo** + **três anos de efetivo exercício** + **avaliação especial obrigatória por comissão**. A Constituição fala em três anos; o prazo antigo de dois anos não substitui a redação vigente do caput.'
 ],
 'Júlia foi aprovada em concurso, tomou posse e entrou em exercício em cargo efetivo. Após seis meses, sustenta que já é estável porque seu cargo não é comissionado.',
 'Ela já ocupa cargo efetivo, mas isso não reúne os requisitos de estabilidade. São necessários três anos de efetivo exercício e a avaliação especial prevista no § 4º, além do ingresso no cargo na forma constitucional.',
 ['Confundir efetividade com estabilidade.','Contar o prazo desde a aprovação ou a posse em qualquer caso.','Usar dois anos como prazo constitucional atual.','Dispensar a avaliação especial pelo simples decurso do tempo.'],
 '**Cargo efetivo é o vínculo; estabilidade exige tempo e avaliação, nos termos da Constituição.**',
 ['oe15_cf','oe15_stf41'],
 [dict(title='Lei seca | art. 41, caput e § 4º',text='Art. 41. São estáveis após três anos de efetivo exercício os servidores nomeados para cargo de provimento efetivo em virtude de concurso público. § 4º Como condição para a aquisição da estabilidade, é obrigatória a avaliação especial de desempenho por comissão instituída para essa finalidade.')]
)
unit(
 'Avaliação especial, avaliação periódica e defesa no estágio probatório',
 [
 '**Avaliação especial do § 4º:** serve como condição para **adquirir estabilidade**. É obrigatória e realizada por **comissão instituída para essa finalidade**. Não é uma conversa informal em que a chefia decide, sem critérios, quem deve continuar no serviço.',
 '**Avaliação periódica do § 1º, III:** é uma hipótese constitucional de **perda do cargo pelo servidor já estável**. Exige procedimento na forma de **lei complementar** e **ampla defesa**. A palavra especial e a palavra periódica indicam funções diferentes nesta comparação.',
 'Em linguagem simples: a especial participa da verificação para adquirir a garantia; a periódica permite verificar o desempenho depois, com o procedimento constitucionalmente exigido. Não troque o § 4º pelo § 1º, III, nem atribua a este a função de conceder estabilidade.',
 '**Durante o estágio probatório também há proteção contra arbitrariedade.** A **Súmula 21 do STF** exige apuração e formalidades legais para exoneração ou demissão nessa fase. A jurisprudência selecionada do STF assegura procedimento administrativo com **contraditório e ampla defesa** quando se apura a capacidade para justificar o desligamento.',
 '**Contraditório** é poder conhecer e contestar o que é usado contra a pessoa; **ampla defesa** é poder se defender pelos meios admitidos. Ainda não ser estável não transforma o ocupante de cargo efetivo em comissionado de livre exoneração. O resultado desfavorável da avaliação deve ter fundamento e seguir as garantias cabíveis.',
 '**Exoneração e demissão não são sinônimos perfeitos.** No recorte estatutário, demissão é sanção disciplinar; exoneração pode ocorrer sem caráter punitivo, por exemplo pela não aprovação no estágio, observados os requisitos e garantias. Não chame toda saída de punição nem conclua que saída não punitiva dispensa motivação e procedimento.',
 'A Súmula 21 não significa que todo caso de não aprovação no estágio exige exatamente o mesmo rito de um processo disciplinar por infração. Deve haver o **procedimento adequado à situação**, com as formalidades e a defesa exigidas. Apuração de capacidade e apuração de falta disciplinar são perguntas diferentes.',
 '**Cuidado com a omissão administrativa:** o dever de avaliar não pode ser substituído por uma frase genérica de que ninguém precisa ser avaliado. Casos de atraso ou falta de avaliação exigem análise da legislação e da jurisprudência; esta aula não transforma a ausência de um documento em autorização para a chefia dispensar livremente o servidor.'
 ],
 'Após avaliação desfavorável no estágio, a chefia pretende desligar Rafael sem permitir que conheça os fundamentos ou apresente defesa, alegando que ele ainda não tem estabilidade.',
 'A falta de estabilidade não afasta as garantias de apuração da capacidade e defesa. A Súmula 21 e a jurisprudência do STF impedem tratar esse cargo efetivo como função de livre exoneração.',
 ['Trocar avaliação especial por periódica.','Esquecer comissão no § 4º ou lei complementar e ampla defesa no § 1º, III.','Achar que probatório pode sair por mera vontade pessoal da chefia.','Exigir um único rito idêntico para toda apuração de capacidade e toda infração disciplinar.'],
 '**Especial: adquirir estabilidade. Periódica: pode fundamentar perda do cargo do estável. Estágio também exige garantias.**',
 ['oe15_cf','oe15_s21','oe15_stf41']
)
unit(
 'Perda do cargo: as hipóteses do art. 41 e a conexão com o art. 169',
 [
 '**Art. 41, § 1º, I:** o servidor estável pode perder o cargo em virtude de **sentença judicial transitada em julgado**. Trânsito em julgado é a situação em que já não cabe recurso contra aquela decisão. Uma notícia, investigação ou decisão ainda recorrível não se confunde com a hipótese descrita no inciso.',
 '**Inciso II:** perda mediante **processo administrativo em que seja assegurada ampla defesa**. Logo, é errado dizer que toda perda de cargo de estável depende necessariamente de sentença judicial. A via administrativa prevista na Constituição não precisa, por regra, aguardar uma condenação judicial para existir.',
 '**Inciso III:** perda mediante **procedimento de avaliação periódica de desempenho**, na forma de **lei complementar**, assegurada **ampla defesa**. Uma nota isolada dada informalmente por uma chefia não substitui esse procedimento. Também não troque essa avaliação pela especial de aquisição da estabilidade.',
 '**Conexão com art. 169, §§ 3º e 4º:** há possibilidade de perda do cargo de estável por **excesso de despesa com pessoal**, obedecidos os requisitos constitucionais e legais. Portanto, as três hipóteses expressas do § 1º do art. 41 não esgotam, sozinhas, toda a disciplina constitucional da perda do cargo.',
 '**Antes de alcançar o estável no art. 169:** devem ser adotadas as providências do § 3º: **redução em pelo menos 20% das despesas com cargos em comissão e funções de confiança** e **exoneração dos servidores não estáveis**, no recorte e nos prazos aplicáveis. O percentual se refere a despesas, não necessariamente a demitir 20% de todos os servidores.',
 '**Se essas medidas não forem suficientes**, o § 4º permite a perda do cargo do estável, mediante **ato normativo motivado de cada um dos Poderes**, especificando atividade funcional, órgão ou unidade administrativa objeto da redução. Não basta alegar genericamente falta de dinheiro nem selecionar pessoas por preferência política. A **Lei 9.801/1999** estabelece normas gerais e critérios impessoais para essa hipótese.',
 '**Art. 169, § 5º:** quem perde o cargo nessa forma tem direito a **um mês de remuneração por ano de serviço**. Exemplo didático: remuneração de R$ 5 mil e 12 anos de serviço correspondem a R$ 60 mil pela fórmula constitucional, consideradas as premissas do exemplo. Essa indenização não é uma promessa universal para toda demissão disciplinar.',
 '**§ 6º:** o cargo da redução será considerado **extinto**, e é vedado criar **cargo, emprego ou função com atribuições iguais ou assemelhadas durante quatro anos**. Não basta mudar o nome para recriar imediatamente a mesma atividade. O § 7º remete às normas gerais de lei federal.',
 '**Conexão com art. 247:** as leis ali indicadas devem prever critérios e garantias especiais para perda do cargo de quem exerce **atividades exclusivas de Estado**; na insuficiência de desempenho, o parágrafo único exige processo administrativo com contraditório e ampla defesa. Isso não é imunidade absoluta à perda do cargo.',
 '**Recorte especial do art. 198, § 6º:** há previsão própria para quem exerce funções equivalentes às de agente comunitário de saúde ou de combate às endemias, em caso de descumprimento de requisitos específicos legais. É uma conexão para evitar a afirmação de que só existem três hipóteses em toda a Constituição; não cria uma nova hipótese aplicável indistintamente a qualquer servidor.'
 ],
 'Um gestor quer começar o ajuste da despesa exonerando servidores estáveis, sem adotar as medidas do art. 169, § 3º. Também pretende recriar no mês seguinte os mesmos cargos com nomes diferentes.',
 'O ajuste não pode saltar os requisitos para alcançar o estável. A redução do § 4º depende da insuficiência das medidas anteriores e de ato normativo motivado; o § 6º veda por quatro anos cargos, empregos ou funções com atribuições iguais ou assemelhadas.',
 ['Afirmar que o estável só sai por decisão judicial.','Confundir o rol do art. 41, § 1º, com toda a Constituição.','Aplicar 20% ao número total de servidores em vez das despesas indicadas.','Pular medidas do § 3º ou trocar um mês por ano por um salário por mês trabalhado.','Recriar atividade igual com outro nome antes dos quatro anos.'],
 '**Art. 41: judicial, administrativo e avaliação periódica. Art. 169: ajuste de despesa com condições, indenização própria e vedação de recriação.**',
 ['oe15_cf','oe15_9801'],
 [dict(title='Lei seca | art. 41, § 1º',text='O servidor público estável só perderá o cargo: I - em virtude de sentença judicial transitada em julgado; II - mediante processo administrativo em que lhe seja assegurada ampla defesa; III - mediante procedimento de avaliação periódica de desempenho, na forma de lei complementar, assegurada ampla defesa.')]
)
unit(
 'Reintegração e destino do ocupante da vaga: quem retorna para onde?',
 [
 '**Art. 41, § 2º:** se a **demissão do servidor estável for invalidada por sentença judicial**, ele será **reintegrado**. Em linguagem simples, o servidor que havia sido retirado indevidamente retorna. A palavra constitucional para esse retorno é reintegração.',
 'Agora observe a segunda pessoa do caso: enquanto o primeiro estava fora, alguém pode ter ocupado a vaga. A Constituição distingue o **servidor reintegrado** do **eventual ocupante da vaga, se estável**. Trocar essas pessoas costuma levar à alternativa errada.',
 'Para o **ocupante estável da vaga**, o § 2º prevê: **recondução ao cargo de origem, sem direito a indenização**, **aproveitamento em outro cargo** ou **disponibilidade com remuneração proporcional ao tempo de serviço**. Não existe uma ordem para punir esse ocupante apenas porque o anterior retornou.',
 '**Reintegração:** retorno de quem teve a demissão invalidada. **Recondução:** retorno do ocupante da vaga ao seu cargo de origem, no recorte desta hipótese. A primeira resolve a demissão invalidada; a segunda organiza a situação do outro servidor protegido pela estabilidade.',
 'Exemplo: João, estável, foi demitido. Ana, também estável, passou a ocupar a vaga. Uma sentença invalida a demissão de João. **João é reintegrado**; **Ana** fica sujeita às soluções constitucionais destinadas ao ocupante estável. Não diga que João será reconduzido e Ana reintegrada.',
 '**Sem direito a indenização:** no encadeamento do § 2º, essa expressão se refere à solução do **ocupante estável da vaga**, não a uma regra de que o servidor cuja demissão foi invalidada nunca possa ter reparação ou efeitos financeiros. As consequências concretas da invalidação dependem do caso e das normas aplicáveis.',
 'A condição **se estável** é relevante. Não aplique automaticamente as mesmas três soluções a qualquer ocupante, sem identificar seu vínculo e sua situação. Também não crie uma garantia de indenização para o ocupante que o texto, nesse recorte, expressamente afasta.',
 'Para questões de caso concreto, faça duas perguntas separadas: **quem sofreu a demissão invalidada?** e **quem ocupava a vaga quando veio o retorno?** Depois atribua a cada pessoa o instituto correto.'
 ],
 'João, servidor estável, teve a demissão invalidada judicialmente. Ana, também estável, ocupa a vaga e tem cargo de origem para o qual pode retornar. Quem é reintegrado e quem pode ser reconduzido?',
 'João é reintegrado. Ana pode ser reconduzida ao cargo de origem, sem direito a indenização no recorte do § 2º. Aproveitamento e disponibilidade são outras soluções constitucionais para o ocupante estável, conforme a situação.',
 ['Inverter reintegrado e reconduzido.','Esquecer se estável para o ocupante.','Obrigar a demissão do ocupante estável.','Atribuir sem indenização indiscriminadamente ao servidor reintegrado.'],
 '**Demitido com invalidação retorna por reintegração; ocupante estável recebe o tratamento da segunda parte do § 2º.**',
 ['oe15_cf'],
 [dict(title='Lei seca | art. 41, § 2º',text='Invalidada por sentença judicial a demissão do servidor estável, será ele reintegrado, e o eventual ocupante da vaga, se estável, reconduzido ao cargo de origem, sem direito a indenização, aproveitado em outro cargo ou posto em disponibilidade com remuneração proporcional ao tempo de serviço.')]
)
unit(
 'Disponibilidade e aproveitamento: cargo extinto não é aposentadoria',
 [
 '**Art. 41, § 3º:** se o cargo for **extinto** ou declarada sua **desnecessidade**, o servidor **estável** ficará em **disponibilidade**, com **remuneração proporcional ao tempo de serviço**, até seu **adequado aproveitamento em outro cargo**.',
 '**Disponibilidade**, aqui, é a situação de aguardar o aproveitamento constitucionalmente adequado, com a remuneração prevista. Não é férias indefinidas, aposentadoria nem punição por falta disciplinar. O fato gerador é a situação do cargo, e a garantia está ligada à estabilidade.',
 '**Aproveitamento** é o retorno ao exercício de outro cargo adequado, encerrando aquela disponibilidade. Não troque a palavra por reintegração: no § 3º, não é necessário haver demissão invalidada. Também não substitua por recondução, que aparece para outra situação do § 2º.',
 'O texto usa **tempo de serviço**, não a expressão tempo de contribuição da previdência. Também não diz remuneração integral em todo caso. Nesta aula não vamos inventar uma fórmula de cálculo: a literalidade constitucional é remuneração **proporcional ao tempo de serviço**.',
 '**Compare com a Aula 14:** aposentadoria está no art. 40 e tem regras previdenciárias. Disponibilidade do art. 41 mantém a situação jurídica própria de espera pelo aproveitamento. A Constituição não transforma automaticamente o servidor em aposentado porque seu cargo deixou de existir.',
 '**Compare com readaptação:** no art. 37, § 13, a readaptação decorre de limitação da capacidade física ou mental, com atribuições compatíveis e requisitos próprios, mantendo a remuneração do cargo de origem. Isso é diferente de cargo extinto e disponibilidade do § 3º.',
 '**Mapa de quatro palavras:** reintegração = retorno de quem teve demissão invalidada; recondução = retorno ao cargo de origem no caso estudado; disponibilidade = situação de espera protegida do estável; aproveitamento = exercício em outro cargo adequado que encerra essa espera.',
 '**Não confunda o art. 41, § 3º, com a perda do cargo por ajuste do art. 169, § 4º.** No primeiro, o estável fica em disponibilidade até o aproveitamento. No segundo, a Constituição disciplina perda do cargo com as condições e a indenização específicas já explicadas. A palavra extinto aparece em contextos que precisam ser diferenciados.'
 ],
 'O cargo de Marina, servidora estável, foi extinto na hipótese do art. 41, § 3º. A Administração afirma que ela foi automaticamente aposentada e só poderá voltar se obtiver sentença de reintegração.',
 'Não. Na hipótese apresentada, Marina fica em disponibilidade com remuneração proporcional ao tempo de serviço até adequado aproveitamento em outro cargo. Não se trata, por esse único fato, de aposentadoria nem de retorno após demissão invalidada.',
 ['Disponibilidade como aposentadoria ou sanção.','Remuneração integral obrigatória em lugar de proporcional.','Tempo de contribuição em lugar de tempo de serviço na transcrição do § 3º.','Reintegração em lugar de aproveitamento.','Tratar toda extinção mencionada na Constituição como uma única situação.'],
 '**Cargo extinto ou desnecessário + estável: disponibilidade proporcional até adequado aproveitamento.**',
 ['oe15_cf'],
 [dict(title='Lei seca | art. 41, § 3º',text='Extinto o cargo ou declarada a sua desnecessidade, o servidor estável ficará em disponibilidade, com remuneração proporcional ao tempo de serviço, até seu adequado aproveitamento em outro cargo.')]
)
unit(
 'Conexões de prova: estabilidade excepcional, empresas estatais e revisão',
 [
 '**Conexão histórica — art. 19 do ADCT:** o Ato das Disposições Constitucionais Transitórias trouxe estabilidade excepcional para os servidores civis nele abrangidos, da Administração direta, autárquica e de fundações públicas, em exercício na promulgação da Constituição, **em 5/10/1988**, havia **pelo menos cinco anos continuados**, sem o ingresso na forma do art. 37 ali referido.',
 'Essa é uma regra **vinculada à situação existente na promulgação**, com as condições e exclusões de seus parágrafos. Não significa que qualquer contratado sem concurso se torne estável ao completar cinco anos hoje. Os §§ 2º e 3º tratam de exclusões, inclusive vínculos de confiança ou comissão e professores de nível superior nos termos da lei.',
 '**Estabilidade excepcional não equivale à efetivação automática em cargo efetivo.** O próprio art. 19, § 1º, menciona concurso para fins de efetivação. Portanto, não use a exceção transitória como autorização geral para investir pessoas em cargo efetivo sem concurso.',
 '**Conexão com empresas estatais:** empregado concursado de **empresa pública ou sociedade de economia mista** não adquire a estabilidade do art. 41 apenas por fazer concurso e trabalhar três anos. É necessário distinguir **emprego público celetista** de **cargo efetivo**; as palavras concurso e público não eliminam a diferença.',
 '**STF, Tema 1022:** as empresas públicas e sociedades de economia mista têm o dever de **motivar, em ato formal**, a dispensa de seus empregados concursados. O fundamento deve ser **razoável**; a tese **não exige processo administrativo** nem que a razão se enquadre necessariamente em **justa causa trabalhista**. A decisão teve efeitos prospectivos, a partir da publicação da ata do julgamento de 2024.',
 'Exigir motivação formal nessa hipótese **não transforma o empregado em servidor estável do art. 41**. E a tese não autoriza dispensa discriminatória ou motivo fictício. Compare com o bloco 2: o regime do servidor efetivo em estágio e o recorte do empregado de estatal não devem receber, sem distinção, a mesma solução.',
 '**Sobre a Polícia Militar:** esta aula trata do art. 41 e das conexões civis identificadas. Não transporte automaticamente os três anos e todo o sistema de perda do cargo do servidor civil para o militar estadual. A **Aula 16** estudará o **art. 42**, com as remissões constitucionais pertinentes.',
 '**Revisão integrada:** para adquirir, confira cargo efetivo, concurso, três anos de exercício e avaliação especial. Para perder, identifique a hipótese e as garantias. Para retornar, separe reintegração do demitido e tratamento do ocupante. Para cargo extinto no § 3º, disponibilidade termina com aproveitamento.',
 '**Como resolver a questão:** identifique primeiro quem é a pessoa e qual seu vínculo; depois encontre o fato do enunciado; escolha a regra correspondente; por fim confira prazo, fonte normativa, defesa e consequência. Uma palavra trocada — especial por periódica, serviço por contribuição, aproveitamento por reintegração — pode alterar toda a conclusão.',
 '**Próximo passo:** **Aula 16 — Militares dos Estados, do Distrito Federal e dos Territórios, art. 42**, com conexões expressas com os arts. 14, 37, 40 e 142. O tópico 3 permanece aberto até a conclusão do percurso e de sua revisão.'
 ],
 'Carlos trabalha há três anos como empregado concursado de sociedade de economia mista. A empresa afirma que pode dispensá-lo sem indicar razão; Carlos sustenta que já tem exatamente a estabilidade do art. 41.',
 'As duas conclusões precisam ser corrigidas. Concurso e três anos de emprego na estatal não geram, por si, a estabilidade do art. 41; o Tema 1022 exige motivação formal e razoável da dispensa no seu recorte, sem exigir processo administrativo pela própria tese.',
 ['Transformar cinco anos atuais sem concurso na exceção de 1988.','Igualar estabilidade excepcional e efetivação.','Atribuir estabilidade do art. 41 a todo empregado de estatal.','Confundir motivação formal, PAD, justa causa e estabilidade.','Aplicar automaticamente toda a regra civil aos militares.'],
 '**ADCT 19 tem marco histórico; Tema 1022 exige motivação sem criar estabilidade do art. 41.**',
 ['oe15_cf','oe15_adct','oe15_stf41','oe15_t1022']
)
cards_text=[
 ('Quais requisitos formam a estabilidade do art. 41?','Concurso público, nomeação para cargo de provimento efetivo, três anos de efetivo exercício e avaliação especial obrigatória por comissão instituída para essa finalidade (§ 4º). Cargo efetivo não gera estabilidade no primeiro dia; não contar automaticamente desde aprovação ou posse.'),
 ('Qual a diferença entre avaliação especial e periódica?','Especial (§ 4º): condição para adquirir estabilidade, por comissão. Periódica (§ 1º, III): pode fundamentar perda do cargo do estável, na forma de lei complementar e com ampla defesa. Não são a mesma etapa nem substituem uma à outra.'),
 ('Servidor em estágio probatório pode ser desligado arbitrariamente?','Não. Súmula 21 e jurisprudência do STF exigem apuração, formalidades e defesa cabíveis. Exoneração por não aprovação e demissão disciplinar não são sinônimos; o procedimento deve corresponder à situação, sem exigir um rito único para todo caso.'),
 ('Quais são as hipóteses do § 1º e a conexão fiscal?','Sentença judicial transitada em julgado; processo administrativo com ampla defesa; avaliação periódica na forma de LC com ampla defesa. Art. 169 acrescenta hipótese de ajuste de despesa: medidas prévias do § 3º, insuficiência e ato normativo motivado. Indenização: um mês de remuneração por ano de serviço; vedação de recriar atribuições iguais/semelhantes por quatro anos.'),
 ('Quem é reintegrado e o que ocorre com o ocupante estável?','Quem teve a demissão invalidada por sentença é reintegrado. O ocupante da vaga, se estável, pode ser reconduzido ao cargo de origem sem indenização, aproveitado em outro cargo ou colocado em disponibilidade proporcional ao tempo de serviço. Não inverter as pessoas nem aplicar sem indenização a qualquer reparação do reintegrado.'),
 ('Quando há disponibilidade e como ela termina?','Art. 41, § 3º: cargo extinto ou desnecessário e servidor estável; remuneração proporcional ao tempo de serviço até adequado aproveitamento em outro cargo. Disponibilidade não é aposentadoria, readaptação ou punição. Não trocar serviço por contribuição nem aproveitamento por reintegração.'),
 ('O art. 19 do ADCT efetiva todo contratado após cinco anos?','Não. É exceção histórica para os servidores abrangidos, em exercício em 5/10/1988 havia pelo menos cinco anos continuados, com as condições e exclusões do artigo. Estabilidade excepcional não é efetivação automática; o § 1º menciona concurso para efetivação.'),
 ('O que o Tema 1022 exige da dispensa em estatal?','Para empregados concursados de empresas públicas e sociedades de economia mista, motivação em ato formal com fundamento razoável, sem exigir processo administrativo nem enquadramento necessário em justa causa trabalhista pela tese. Não cria estabilidade do art. 41; efeitos prospectivos desde a publicação da ata de 2024.')
]
cards=[dict(id=f'OE15-F{i+1}',q=q,a=a,lesson='OE15') for i,(q,a) in enumerate(cards_text)]
lesson=dict(id='OE15',topic='DC3',number=15,title='Estabilidade dos servidores públicos — art. 41',goal='Compreender aquisição e perda da estabilidade, avaliação especial e periódica, defesa no estágio, reintegração, recondução e disponibilidade; identificar as conexões com art. 169, ADCT 19 e Tema 1022.',minutes=90,units=units,cards=cards,sessions=[dict(title='Sessão 1 · aquisição, avaliação e perda do cargo',start=0,end=2),dict(title='Sessão 2 · reintegração, disponibilidade e conexões',start=3,end=5)],practiceMeta=dict(questions=12,inline=6,final=6,authoral=12,adapted=0,cards=8),reviewRows=[[q,a] for q,a in cards_text])
questions=[]
def question(u,stem,options,correct,whys,summary,trap,stage='inline',source=CF):
 i=len(questions)+1
 assert len(options)==len(whys)==4
 whys[correct]='Correta. '+whys[correct]
 questions.append(dict(id=f'OE15-A{i:02}',d='DC',t='DC3',lesson='OE15',unit=u,q=stem,o=options,a=correct,w=whys,e=summary,i=summary,p=trap,c='CORRETA',x=None,ref=None,natureza='autoral',origin='Autoral · Organização do Estado · Aula 15 · '+('fixação' if stage=='inline' else 'treino final'),source=source,format='mc',stage=stage))
question(0,'Júlia entrou em exercício de cargo efetivo após concurso. Segundo o art. 41, caput e § 4º, a aquisição da estabilidade exige:',
 ['dois anos desde a publicação do resultado, sem necessidade de avaliação.','três anos da posse, ainda que não tenha havido exercício, e decisão informal da chefia.','três anos de efetivo exercício e avaliação especial obrigatória por comissão, além do ingresso na forma constitucional.','apenas ocupar cargo efetivo, pois estabilidade acompanha a nomeação.'],2,
 ['O caput vigente fala em três anos de efetivo exercício e o § 4º exige avaliação.','A referência é efetivo exercício, e a avaliação exige comissão para essa finalidade.','A alternativa reúne tempo, forma de ingresso e avaliação especial.','Efetividade e estabilidade são conceitos distintos.'],
 'Cargo efetivo, concurso, três anos de exercício e avaliação especial devem ser lidos em conjunto.','A data de aprovação ou posse não substitui automaticamente efetivo exercício.')
question(1,'A chefia pretende desligar servidor efetivo em estágio probatório por avaliação de capacidade, sem permitir que conheça os fundamentos ou apresente defesa. À luz da Súmula 21 do STF:',
 ['a ausência de estabilidade não afasta a apuração e as garantias procedimentais e de defesa cabíveis.','o desligamento é sempre livre, como em cargo exclusivamente em comissão.','a reprovação no estágio é necessariamente condenação penal.','a avaliação especial do § 4º é a avaliação periódica para perda do cargo de quem já é estável.'],0,
 ['A Súmula 21 e a jurisprudência selecionada impedem desligamento arbitrário na apuração da capacidade.','Cargo efetivo em estágio não se transforma em cargo comissionado de livre exoneração.','Não aprovação na avaliação não se confunde com condenação penal.','Especial e periódica possuem funções distintas no art. 41.'],
 'Mesmo no estágio, a Administração precisa apurar a capacidade e respeitar as formalidades e a defesa cabíveis.','Não estável não significa livremente descartável.','inline',S21)
question(2,'Sobre perda do cargo de servidor estável, conforme o art. 41, § 1º, assinale a correta:',
 ['toda perda exige necessariamente sentença judicial, excluída a via administrativa.','o inciso I exige apenas investigação judicial ainda sem decisão definitiva.','uma avaliação informal da chefia substitui a lei complementar e a ampla defesa do inciso III.','há hipóteses distintas de sentença transitada em julgado, processo administrativo com ampla defesa e avaliação periódica na forma de lei complementar com ampla defesa.'],3,
 ['O inciso II prevê processo administrativo e o III avaliação periódica nas condições constitucionais.','O inciso I exige sentença judicial transitada em julgado.','O inciso III exige procedimento na forma de LC e ampla defesa.','A alternativa diferencia as três hipóteses expressamente previstas no § 1º.'],
 'Não é preciso afirmar que toda perda depende de sentença; as vias administrativas têm previsão constitucional e garantias próprias.','Não eliminar os incisos II e III nem seus requisitos.')
question(3,'João, estável, teve a demissão invalidada por sentença. Ana, estável e ocupante da vaga, pode retornar ao cargo de origem. Conforme o art. 41, § 2º:',
 ['João será reconduzido e Ana reintegrada.','João será reintegrado; Ana poderá ser reconduzida ao cargo de origem, sem indenização no recorte do dispositivo.','a estabilidade de Ana impede qualquer retorno de João.','Ana deverá ser punida com demissão porque João retornou.'],1,
 ['Os institutos foram invertidos entre as pessoas.','Reintegração corresponde a João; a recondução ao cargo de origem é solução para a ocupante estável.','O § 2º determina a reintegração e disciplina o destino do ocupante estável.','A Constituição prevê soluções de proteção ao ocupante estável, não punição automática.'],
 'Identifique separadamente o demitido com invalidação e o ocupante estável da vaga.','Quem sofreu a demissão invalidada é reintegrado.')
question(4,'Extinto o cargo na hipótese do art. 41, § 3º, o servidor estável:',
 ['fica em disponibilidade, com remuneração proporcional ao tempo de serviço, até adequado aproveitamento em outro cargo.','é aposentado automaticamente pelo mesmo motivo.','recebe remuneração sempre integral até reintegração judicial obrigatória.','perde o vínculo sem disponibilidade porque o cargo deixou de existir.'],0,
 ['A alternativa mantém fato gerador, garantia, referência remuneratória e forma de encerramento do § 3º.','Disponibilidade não é aposentadoria.','O texto prevê proporcionalidade e aproveitamento, não a formulação apresentada.','O § 3º protege o estável por meio da disponibilidade até o aproveitamento.'],
 'Cargo extinto ou desnecessário leva, nessa hipótese, à disponibilidade proporcional até aproveitamento.','Não trocar disponibilidade por aposentadoria ou aproveitamento por reintegração.')
question(5,'Carlos é empregado concursado de sociedade de economia mista há três anos. Quanto à estabilidade do art. 41 e ao Tema 1022 do STF:',
 ['ele adquire automaticamente estabilidade do art. 41 e só pode sair por sentença judicial.','a empresa pode dispensá-lo sem qualquer indicação formal de motivo, por não haver estabilidade.','o vínculo não gera por si a estabilidade do art. 41; a tese exige motivação formal e razoável da dispensa, sem exigir processo administrativo nem justa causa trabalhista como condição necessária.','a motivação formal é equivalente a PAD e transfere automaticamente todo o regime estatutário ao empregado.'],2,
 ['Emprego em estatal não adquire por esse simples decurso a estabilidade do art. 41.','O Tema 1022 exige motivação em ato formal no seu recorte.','A alternativa separa emprego, estabilidade e o alcance específico da tese.','Motivação formal não é sinônimo de PAD nem cria regime estatutário.'],
 'O dever de motivar a dispensa não transforma o empregado de estatal em servidor estável do art. 41.','Não confundir motivação, processo administrativo, justa causa e estabilidade.','inline',T1022)
question(0,'Sobre efetividade, estágio e estabilidade, julgue a alternativa correta:',
 ['a nomeação para cargo efetivo já comprova estabilidade adquirida no primeiro dia.','a aprovação em concurso inicia necessariamente, por si só, o efetivo exercício.','o prazo constitucional atual é de dois anos para todos os novos servidores efetivos.','efetividade e estabilidade não se confundem; a regra do art. 41 combina requisitos de ingresso, três anos de exercício e avaliação especial.'],3,
 ['Cargo efetivo pode estar ocupado por servidor ainda não estável.','Aprovação e início do exercício são etapas diferentes.','O caput vigente estabelece três anos de efetivo exercício.','A alternativa mantém as distinções e a leitura conjunta do caput com o § 4º.'],
 'O modo de provimento do cargo não substitui os requisitos da garantia de estabilidade.','Não usar o prazo antigo nem fundir etapas de ingresso.','final')
question(1,'Considere as avaliações do art. 41. Assinale a alternativa que relaciona corretamente suas funções:',
 ['a especial, do § 4º, destina-se a punir o servidor já estável; a periódica concede estabilidade no ingresso.','a especial integra a aquisição da estabilidade; a periódica pode fundamentar a perda do cargo do estável, na forma de lei complementar e com ampla defesa.','ambas são atos informais e facultativos da chefia imediata.','a comissão do § 4º dispensa a avaliação, bastando registrar a passagem de três anos.'],1,
 ['As funções foram invertidas.','A alternativa preserva finalidade e requisitos dos dois dispositivos.','A especial é obrigatória e a periódica do inciso III exige o procedimento constitucional.','A comissão existe para a avaliação obrigatória, não para dispensá-la.'],
 'Especial e periódica são termos de comparação indispensáveis: aquisição e eventual perda não são a mesma etapa.','Leia a finalidade do dispositivo, não apenas a palavra avaliação.','final')
question(2,'No ajuste de despesa do art. 169, suponha servidor estável que perdeu o cargo nas condições constitucionais, com remuneração de R$ 5 mil e 12 anos de serviço. É correto afirmar:',
 ['a Administração poderia começar pelo estável sem observar o § 3º, e a indenização seria sempre zero.','a regra exige demitir exatamente 20% de todos os servidores, sem referência às despesas.','a perda depende da insuficiência das medidas anteriores e de ato normativo motivado; a fórmula do § 5º corresponde, nas premissas dadas, a R$ 60 mil, com vedação de recriar atribuições iguais ou assemelhadas por quatro anos.','a indenização é um mês de remuneração por mês de serviço, e basta mudar o nome do cargo para recriá-lo imediatamente.'],2,
 ['O § 4º depende da insuficiência das medidas do § 3º e o § 5º assegura indenização nessa hipótese.','Os 20% referem-se às despesas com cargos em comissão e funções de confiança.','A alternativa preserva o procedimento, a conta de um mês por ano e a vedação do § 6º.','A referência é por ano de serviço, e a vedação alcança atribuições iguais ou assemelhadas.'],
 'Um mês de remuneração por ano: R$ 5 mil vezes 12 anos = R$ 60 mil no exemplo; não elimina as medidas prévias nem a vedação de recriação.','Ajuste fiscal tem condições e indenização próprias; 20% de despesas não é 20% de todo o pessoal.','final')
question(3,'Na hipótese do art. 41, § 2º, a expressão sem direito a indenização deve ser lida como:',
 ['parte do tratamento constitucional do eventual ocupante estável reconduzido, sem criar proibição universal de reparação ao servidor reintegrado.','proibição de qualquer efeito financeiro favorável ao servidor cuja demissão foi invalidada, em toda situação.','autorização para indenizar obrigatoriamente o ocupante estável da vaga por qualquer retorno do antigo servidor.','proibição de reintegrar o servidor quando houver ocupante estável na vaga.'],0,
 ['A alternativa identifica corretamente a pessoa alcançada no encadeamento do § 2º e evita ampliar a expressão indevidamente.','O trecho não cria essa proibição universal para o reintegrado.','No recorte indicado, o texto afasta a indenização ao ocupante estável na recondução, em vez de garanti-la automaticamente.','O dispositivo determina a reintegração e prevê o tratamento do ocupante estável.'],
 'Não transfira uma consequência do ocupante da vaga para todo efeito da invalidação da demissão do outro servidor.','Separe as duas pessoas antes de atribuir a consequência jurídica.','final')
question(4,'Uma alternativa usa as expressões tempo de contribuição e reintegração para completar a regra do art. 41, § 3º. A correção adequada é:',
 ['manter as duas expressões porque disponibilidade é uma forma de aposentadoria.','substituí-las por tempo de serviço e adequado aproveitamento em outro cargo, respectivamente.','substituir apenas a segunda por readaptação obrigatória, mantendo contribuição.','retirar qualquer referência a remuneração porque disponibilidade nunca é remunerada.'],1,
 ['Disponibilidade e aposentadoria não são a mesma situação.','São as referências expressas de proporcionalidade e encerramento da disponibilidade no § 3º.','Readaptação tem hipótese e requisitos diferentes; a referência do § 3º é serviço.','O parágrafo prevê remuneração proporcional ao tempo de serviço.'],
 'A redação do § 3º exige atenção a serviço e aproveitamento, sem importar termos da previdência ou de outra forma de retorno.','Uma troca de palavra pode mudar a solução inteira.','final')
question(5,'Quanto ao art. 19 do ADCT, assinale a alternativa correta:',
 ['todo contratado atual sem concurso adquire automaticamente estabilidade e efetividade ao completar cinco anos.','a regra se refere a três anos de exercício posteriores a qualquer contratação temporária atual.','a estabilidade excepcional dispensa o marco da promulgação e transforma indistintamente todo vínculo em cargo efetivo.','a exceção depende da situação histórica dos servidores abrangidos na promulgação de 5/10/1988, com cinco anos continuados e as condições e exclusões do artigo; não equivale a efetivação automática.'],3,
 ['A exceção é histórica e não oferece essa regularização automática aos contratados atuais.','A alternativa confunde a exceção de 1988 com a regra de três anos do art. 41.','Marco histórico, alcance e exclusões são essenciais; efetividade não é automática.','A alternativa preserva o recorte temporal, os destinatários e a diferença entre estabilidade excepcional e efetivação.'],
 'O ADCT 19 não cria uma regra móvel de cinco anos para hoje e não dispensa concurso para efetivação nos termos constitucionais.','Exceção histórica não é regra geral de contratação.','final')
sources=[
 dict(id='oe15_cf',title='Constituição Federal — art. 41; conexões com arts. 5º, LV, 37, 42, 169, 198, § 6º, e 247',url=CF),
 dict(id='oe15_s21',title='STF, Súmula 21 — garantias na apuração da capacidade do servidor em estágio probatório',url=S21),
 dict(id='oe15_stf41',title='STF, Constituição e jurisprudência — art. 41; efetividade, estabilidade e estágio',url=STF41),
 dict(id='oe15_9801',title='Lei 9.801/1999 — normas gerais da exoneração de servidor estável por excesso de despesa, como apoio ao art. 169',url=LAW9801),
 dict(id='oe15_adct',title='ADCT, art. 19 — estabilidade excepcional na promulgação; condições, exclusões e concurso para efetivação',url=CF),
 dict(id='oe15_t1022',title='STF, Tema 1022, RE 688267 — motivação formal da dispensa de empregados concursados de empresas estatais; efeitos prospectivos',url=T1022)
]
assert len(units)==6 and len(questions)==12 and len(cards)==8
assert [q['stage'] for q in questions].count('inline')==6
assert [q['a'] for q in questions].count(0)==3
assert [q['a'] for q in questions].count(1)==3
assert [q['a'] for q in questions].count(2)==3
assert [q['a'] for q in questions].count(3)==3
P.mkdir(exist_ok=True)
(P/'oe15.json').write_text(json.dumps(dict(lesson=lesson,questions=questions,sources=sources),ensure_ascii=False,indent=2)+'\n')
print('OE15:',len(units),'blocos,',len(questions),'questões,',len(cards),'cartões.')

