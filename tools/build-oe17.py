import json
from pathlib import Path

P=Path(__file__).resolve().parents[1]/'patches'
CF='https://www.planalto.gov.br/ccivil_03/constituicao/constituicaocompilado.htm'
CAMARA='https://www2.camara.leg.br/legin/fed/consti/1988/constituicao-1988-5-outubro-1988-322142-normaatualizada-pl.html'
EC132='https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc132.htm'
units=[]

def unit(title,explain,case,answer,traps,tip,sources,law=None):
 i=len(units)
 units.append(dict(key=f'OE17-U{i+1}',title=title,refs=[],lawParts={},explain=explain,cases=[dict(title='Aplique ao caso',text=case,answer=answer)],traps=traps,tips=[tip],sources=sources,supportLaw=law or [],quiz=[f'OE17-A{i+1:02}']))

unit(
 'Regiões: ação administrativa da União e redução de desigualdades',
 [
 'Esta é a **Aula 17 e o fechamento do percurso de Organização do Estado**, tópico 3. Primeiro estudaremos o **art. 43**, inclusive seu § 4º; depois faremos uma revisão orientada dos **arts. 18 a 42**. O corte legislativo permanece em **29/09/2026**, com conferência das fontes em **21/11/2026**. A conclusão do material não registra automaticamente sua leitura, seus acertos ou o domínio dos temas.',
 '**Art. 43, caput:** para **efeitos administrativos**, a **União poderá articular sua ação** em um mesmo complexo **geoeconômico e social**, visando ao seu desenvolvimento e à **redução das desigualdades regionais**. A palavra poderá expressa a autorização constitucional; não a substitua por uma obrigação de criar uma região em toda situação.',
 '**Traduzindo o complexo geoeconômico e social:** é uma área considerada a partir de características econômicas e sociais relacionadas. A atuação pública pode ser coordenada para enfrentar dificuldades semelhantes de desenvolvimento. Essa explicação ajuda a entender a ideia, mas não cria um requisito constitucional de identidade absoluta entre todas as localidades.',
 '**Não nasce outro ente federativo.** O art. 18 enumera União, Estados, Distrito Federal e Municípios como autônomos. A articulação regional do art. 43 não acrescenta uma quinta categoria, não dá soberania à região e não retira por si só a autonomia dos entes envolvidos.',
 '**Não confunda três usos da palavra região:** no art. 43, há articulação administrativa da União para desenvolvimento regional; no **art. 25, § 3º**, os Estados podem instituir regiões metropolitanas, aglomerações urbanas e microrregiões por **lei complementar**, com Municípios limítrofes e funções públicas de interesse comum; já uma divisão administrativa interna do DF não se transforma em Município, pois o **art. 32 veda essa divisão municipal**.',
 '**Conexão com o art. 3º, III:** reduzir desigualdades sociais e regionais é objetivo fundamental da República. O art. 43 fornece um instrumento administrativo ligado a essa finalidade. Objetivo fundamental, competência de um ente e mecanismo de execução são ideias relacionadas, com funções diferentes no texto.',
 'Exemplo didático: a União coordena ações de desenvolvimento em uma área com problemas econômicos e sociais comuns. Isso pode ilustrar o art. 43; não significa que surgiu um Estado, um novo Município ou um governo regional dotado de autonomia política constitucional.'
 ],
 'Um programa federal coordena medidas em uma área com características econômicas e sociais comuns. Um resumo afirma que a região criada passa a ter a mesma autonomia constitucional de um Estado.',
 'A conclusão não decorre do art. 43. A articulação é para efeitos administrativos e busca desenvolvimento e redução de desigualdades; ela não acrescenta ente autônomo à enumeração do art. 18.',
 ['Trocar União por Estado no caput do art. 43.','Transformar poderá em dever de criar toda região.','Confundir coordenação administrativa com autonomia política ou soberania.','Usar art. 43 e art. 25, § 3º, como procedimentos idênticos.'],
 '**Art. 43: União + efeitos administrativos + complexo geoeconômico e social + desenvolvimento e redução de desigualdades.**',
 ['oe17_cf','oe17_camara'],
 [dict(title='Lei seca | art. 43, caput',text='Para efeitos administrativos, a União poderá articular sua ação em um mesmo complexo geoeconômico e social, visando a seu desenvolvimento e à redução das desigualdades regionais.')]
)

unit(
 'Lei complementar, organismos regionais e integração dos planos',
 [
 '**Art. 43, § 1º:** a Constituição reserva à **lei complementar** duas matérias: as **condições para integração de regiões em desenvolvimento** e a **composição dos organismos regionais**. Uma alternativa que substitui essa reserva por simples decreto altera o instrumento exigido.',
 '**Inciso I — condições de integração:** guarde o conteúdo da reserva, e não apenas a sigla LC. Não basta uma questão mencionar lei complementar se depois atribuir a ela assunto diferente ou negar que as condições de integração dependam desse instrumento.',
 '**Inciso II — composição dos organismos:** são os organismos regionais que **executarão, na forma da lei, os planos regionais**. O texto distingue composição do organismo e execução do plano. Não exige, por essa frase, que cada providência operacional seja aprovada mediante nova lei complementar.',
 '**Planos regionais integram os planos nacionais de desenvolvimento econômico e social** e são **aprovados juntamente com estes**. A expressão juntamente impede tratar os planos regionais como planejamento inteiramente separado dos planos nacionais mencionados no dispositivo.',
 '**Regional não significa soberano ou isolado.** O organismo regional não recebe, por esse artigo, poder constituinte, competência legislativa geral de um Estado ou autorização para contrariar a Constituição e as competências dos demais entes.',
 'Exemplo: uma alternativa acerta ao citar a LC para a composição dos organismos, mas erra ao afirmar que o plano regional deve ser aprovado de forma desvinculada do plano nacional. Em questão de múltipla escolha, uma parte correta não salva a conclusão incompatível com o texto.',
 '**Método de leitura:** identifique o instrumento normativo, o assunto regulado, quem executa e a relação entre os planos. Esse mesmo cuidado com sujeito, verbo e objeto foi usado nas aulas de repartição de competências.'
 ],
 'Uma proposta deixa a composição dos organismos regionais exclusivamente para decreto e determina que seus planos sejam aprovados sem integração aos planos nacionais de desenvolvimento econômico e social.',
 'Há dois problemas no recorte do art. 43, § 1º: a composição é matéria de lei complementar; os planos regionais integram os planos nacionais indicados e são aprovados juntamente com eles.',
 ['Decreto como substituto da LC nas matérias do § 1º.','Organismo regional como novo ente político.','Planos regionais inteiramente desligados dos nacionais.','Exigir LC para toda operação, ampliando a reserva sem apoio no texto.'],
 '**§ 1º: LC para condições de integração e composição dos organismos; planos regionais integram os nacionais e são aprovados junto deles.**',
 ['oe17_cf','oe17_camara'],
 [dict(title='Lei seca | art. 43, § 1º',text='§ 1º Lei complementar disporá sobre: I - as condições para integração de regiões em desenvolvimento; II - a composição dos organismos regionais que executarão, na forma da lei, os planos regionais, integrantes dos planos nacionais de desenvolvimento econômico e social, aprovados juntamente com estes.')]
)

unit(
 'Incentivos regionais: custos públicos, juros e tributos federais',
 [
 '**Art. 43, § 2º:** os incentivos regionais compreenderão, **além de outros, na forma da lei**, as medidas enumeradas. A lista não é fechada. Isso também não permite criar qualquer benefício sem fundamento legal ou ignorar outras exigências constitucionais.',
 '**Inciso I — igualdade de custos e preços:** tarifas, fretes, seguros e outros itens de custos e preços **de responsabilidade do Poder Público**. Não transforme essa redação em uma obrigação de igualar todos os preços privados de qualquer produto em todo o território.',
 '**Inciso II — juros favorecidos:** financiamento de **atividades prioritárias**. Favorecido não significa obrigatoriamente juros iguais a zero, perdão do empréstimo ou financiamento automático de qualquer atividade. A finalidade e a disciplina legal continuam relevantes.',
 '**Inciso III — incentivos tributários:** **isenções, reduções ou diferimento temporário** de **tributos federais**, devidos por **pessoas físicas ou jurídicas**. Memorize os três instrumentos e os dois grupos de contribuintes.',
 '**Diferimento temporário**, em linguagem de estudo, é o adiamento para momento posterior nos termos da disciplina aplicável. Não equivale por si só a perdão definitivo da dívida. Isentar, reduzir e adiar são técnicas diferentes; a alternativa não pode tratar as três palavras como sinônimas.',
 '**Federais é a palavra decisiva.** O inciso III não dá à União uma autorização genérica para dispensar tributos estaduais ou municipais. A questão sobre benefícios de outro ente exige seu fundamento próprio; não se resolve apagando o adjetivo federais do art. 43.',
 '**Pessoas físicas também aparecem.** É errado dizer que o inciso III somente permite benefícios para sociedades empresárias. O texto não obriga concessão universal a toda pessoa; identifica a possibilidade de os tributos serem devidos por pessoas físicas ou jurídicas, conforme a lei.',
 'O inciso IV trata de água e seca e será estudado no próximo bloco. Separar os quatro incisos evita uma troca frequente em exercícios: usar requisito de um incentivo como se fosse a definição de todos os outros.'
 ],
 'Um item afirma que os incentivos regionais são apenas tributários, limitados às empresas, e autorizam a União a perdoar definitivamente todo tributo municipal em regiões de baixa renda.',
 'O item reúne erros. Há incentivos de custos, juros e aproveitamento de água; o inciso III menciona tributos federais de pessoas físicas ou jurídicas; e diferimento temporário não é sinônimo de perdão definitivo.',
 ['Lista do § 2º como rol exaustivo.','Toda tarifa ou preço privado como responsabilidade do Poder Público.','Juros favorecidos como crédito sem condições e sem juros.','Tributos federais trocados por estaduais ou municipais.','Diferimento temporário como extinção definitiva da obrigação.'],
 '**§ 2º: outros incentivos cabem na forma da lei. Inciso III: isentar, reduzir ou adiar tributos federais de pessoas físicas ou jurídicas.**',
 ['oe17_cf','oe17_camara'],
 [dict(title='Lei seca | art. 43, § 2º, caput e I a III',text='§ 2º Os incentivos regionais compreenderão, além de outros, na forma da lei: I - igualdade de tarifas, fretes, seguros e outros itens de custos e preços de responsabilidade do Poder Público; II - juros favorecidos para financiamento de atividades prioritárias; III - isenções, reduções ou diferimento temporário de tributos federais devidos por pessoas físicas ou jurídicas;')]
)

unit(
 'Água, recuperação de terras áridas e sustentabilidade ambiental',
 [
 '**Art. 43, § 2º, IV:** prioridade para o aproveitamento **econômico e social** dos rios e das massas de água **represadas ou represáveis**, nas regiões de **baixa renda sujeitas a secas periódicas**. Não substitua essa localização por qualquer região sem relação com o recorte constitucional.',
 '**Represada ou represável:** o texto alcança a água já represada e aquela passível de represamento no contexto da norma. A menção constitucional não dispensa as exigências ambientais e legais aplicáveis à obra ou ao uso da água.',
 '**§ 3º — nas áreas do inciso IV:** a **União incentivará a recuperação de terras áridas** e **cooperará com os pequenos e médios proprietários rurais** para o estabelecimento, **em suas glebas**, de **fontes de água e de pequena irrigação**. Gleba, aqui, é a área de terra do imóvel rural.',
 'Observe os sujeitos e o alcance: o dispositivo cita pequenos e médios proprietários; não diz exclusivamente grandes proprietários nem determina transferência da propriedade da terra à União. A cooperação prevista não muda automaticamente a titularidade dos imóveis.',
 '**§ 4º, incluído pela EC 132/2023:** **sempre que possível**, a concessão dos incentivos regionais do **§ 2º, III** considerará critérios de **sustentabilidade ambiental e redução das emissões de carbono**. Essa atualização já está dentro do corte de 29/09/2026 e faz parte da aula, não de um apêndice posterior ao corte.',
 '**Cuidado com dois detalhes do § 4º:** a remissão expressa é aos **incentivos tributários do inciso III**; a locução é **sempre que possível**. Não cite o inciso IV como destinatário textual dessa remissão nem troque a locução por uma dispensa geral de critérios ambientais.',
 'A remissão específica do § 4º também não significa que outras ações públicas estejam livres da proteção ambiental constitucional. Para resolver um item de literalidade, preserve a referência exata; para analisar uma política concreta, considere as demais normas pertinentes.',
 'Exemplo: um projeto combina pequena irrigação nas áreas do inciso IV e um incentivo tributário federal do inciso III. A cooperação com proprietários é estudada pelo § 3º; os critérios ambientais expressamente ligados ao incentivo tributário são lidos no § 4º. As duas previsões podem coexistir, com funções diferentes.'
 ],
 'Uma alternativa liga a cooperação hídrica exclusivamente aos grandes proprietários e afirma que o § 4º trata somente de tarifas e fretes, sem relação com incentivos tributários.',
 'O § 3º menciona pequenos e médios proprietários rurais nas áreas do inciso IV. O § 4º remete ao inciso III, que trata de incentivos relativos a tributos federais, considerando os critérios ambientais sempre que possível.',
 ['Omitir baixa renda e secas periódicas no inciso IV.','Trocar pequenos e médios por exclusivamente grandes proprietários.','Atribuir ao § 3º transferência automática da terra à União.','Excluir o § 4º do corte, apesar de ter sido incluído em 2023.','Trocar a remissão ao inciso III ou eliminar sempre que possível.'],
 '**Água e seca: § 2º, IV + § 3º. Incentivos tributários e critérios ambientais: § 2º, III + § 4º.**',
 ['oe17_cf','oe17_camara','oe17_ec132'],
 [dict(title='Lei seca | art. 43, § 2º, IV, e §§ 3º e 4º',text='IV - prioridade para o aproveitamento econômico e social dos rios e das massas de água represadas ou represáveis nas regiões de baixa renda, sujeitas a secas periódicas. § 3º Nas áreas a que se refere o § 2º, IV, a União incentivará a recuperação de terras áridas e cooperará com os pequenos e médios proprietários rurais para o estabelecimento, em suas glebas, de fontes de água e de pequena irrigação. § 4º Sempre que possível, a concessão dos incentivos regionais a que se refere o § 2º, III, considerará critérios de sustentabilidade ambiental e redução das emissões de carbono.')]
)

unit(
 'Revisão integrada: Federação, competências, entes e intervenção',
 [
 '**Arts. 18 e 19 — estrutura e vedações:** União, Estados, DF e Municípios têm autonomia constitucional. **Territórios integram a União**; Brasília é a Capital Federal. A vedação de estabelecer ou subvencionar cultos e igrejas convive com a ressalva constitucional de colaboração de interesse público, na forma da lei. Não troque laicidade por hostilidade obrigatória à religião.',
 '**Arts. 20 e 26 — bens:** relembre que nem toda água ou terra sem uso pertence à União. A titularidade depende da categoria e dos critérios constitucionais. Ao errar uma questão sobre bens, volte aos exemplos e distinções das primeiras aulas, em vez de adotar uma regra universal.',
 '**Arts. 21 e 22 — União:** o art. 21 reúne competências materiais; o art. 22, competências legislativas privativas. Pelo **parágrafo único do art. 22**, **lei complementar pode autorizar os Estados a legislar sobre questões específicas** das matérias relacionadas. A autorização não é uma entrega integral e irrestrita de toda a matéria por decreto.',
 '**Art. 23 — competência comum:** União, Estados, DF e Municípios compartilham tarefas materiais, como cuidar da saúde e proteger o meio ambiente, nos termos constitucionais. **Art. 24 — legislação concorrente:** seu caput enumera União, Estados e DF; a União estabelece normas gerais, sem excluir a suplementação estadual.',
 '**Art. 24, §§ 3º e 4º:** sem lei federal de normas gerais, os Estados exercem competência legislativa plena para suas peculiaridades. Lei federal superveniente de normas gerais **suspende a eficácia** da lei estadual **no que lhe for contrário**; não a revoga automaticamente em toda a extensão. Municípios, embora não listados no caput, têm as competências do **art. 30, I e II**, sobre interesse local e suplementação da legislação federal e estadual no que couber.',
 '**Arts. 25 e 27 a 33 — localização dos entes:** Estados organizam-se por suas Constituições; Municípios regem-se por leis orgânicas, observadas as normas superiores. O DF rege-se por lei orgânica, reúne competências legislativas estaduais e municipais e **não pode ser dividido em Municípios**. Território federal pode ser dividido em Municípios. Não deduza igualdade de regime apenas porque ambos usam organização administrativa.',
 '**Art. 31 — fiscalização municipal:** Câmara Municipal exerce controle externo com auxílio do órgão de contas competente; há também controle interno do Executivo. Para as contas anuais do Prefeito, o parecer prévio só deixa de prevalecer por decisão de **dois terços** dos membros da Câmara. Não confunda auxílio técnico e julgamento político das contas de governo. As distinções e o recorte do artigo foram desenvolvidos na aula correspondente.',
 '**Arts. 34 a 36 — intervenção:** a autonomia é a regra e a intervenção é excepcional, nas hipóteses e pelo procedimento constitucionais. União intervém em Estados e DF; Estado, em seus Municípios; União pode intervir em Municípios de Território Federal. O art. 35 não dá à União intervenção direta genérica em qualquer Município de um Estado.',
 '**Roteiro para a questão:** pergunte quem age, se a ação é material ou legislativa, qual norma é exigida e qual o efeito jurídico. As trocas entre competência comum e concorrente, suspensão e revogação, ente e região explicam os erros destes exemplos autorais, sem afirmar estatística de incidência da banca.'
 ],
 'Depois de uma lei estadual suplementar, surge lei federal de normas gerais incompatível com parte dela. Um colega diz que toda a lei estadual foi revogada e que Municípios estão impedidos de suplementar qualquer legislação.',
 'O art. 24, § 4º, prevê suspensão da eficácia no que for contrário à lei federal superveniente, não revogação total automática. O art. 30, II, permite ao Município suplementar a legislação federal e estadual no que couber.',
 ['Autonomia como soberania de cada ente.','Art. 23 comum como sinônimo de art. 24 concorrente.','Suspensão parcial da eficácia como revogação integral.','Ausência do Município no caput do art. 24 como ausência de toda competência legislativa.','União intervindo diretamente em qualquer Município estadual pelo art. 35.'],
 '**Antes de decorar a resposta: identifique sujeito, verbo, instrumento e efeito. Comum é tarefa material; concorrente é legislação no recorte do art. 24.**',
 ['oe17_cf','oe17_camara'],
 [dict(title='Lei seca | art. 24, § 4º, e art. 30, II',text='Art. 24, § 4º A superveniência de lei federal sobre normas gerais suspende a eficácia da lei estadual, no que lhe for contrário. Art. 30, II - suplementar a legislação federal e a estadual no que couber;')]
)

unit(
 'Revisão integrada: Administração, servidores, militares e próximo tópico',
 [
 '**Art. 37 — alcance e princípios:** Administração direta e indireta de **qualquer dos Poderes**, em todos os entes indicados, observa **legalidade, impessoalidade, moralidade, publicidade e eficiência**. Não restrinja o caput ao Executivo federal. Concurso, remuneração, acumulação e responsabilidade têm regras e exceções próprias: o nome de um princípio não dispensa a análise do dispositivo aplicável.',
 '**Art. 38 — servidor civil em mandato eletivo:** mandato federal, estadual ou distrital exige afastamento. Como **Prefeito**, há afastamento com faculdade de optar pela remuneração. Como **Vereador**, a compatibilidade de horários permite perceber as vantagens do cargo e a remuneração do mandato; sem compatibilidade, aplica-se a regra do inciso anterior. Não transporte essa disciplina civil indistintamente à elegibilidade militar.',
 '**Art. 39 — organização e remuneração:** volte à Aula 13 para distinguir o texto constitucional, suas alterações e a decisão do STF sobre a redação do caput. Não use o número do artigo como prova automática de vínculo estatutário de toda pessoa que trabalha para o Estado nem de direito a qualquer vantagem remuneratória.',
 '**Art. 40 — previdência:** o RPPS constitucional dos **titulares de cargos efetivos** tem caráter **contributivo e solidário**, observados equilíbrio financeiro e atuarial. O § 13 disciplina a vinculação ao RGPS de ocupantes exclusivamente de cargo em comissão, de outro cargo temporário, inclusive mandato eletivo, ou de emprego público. **Art. 38, V:** o servidor segurado de RPPS que exerce mandato permanece filiado ao regime do ente de origem. Identifique o vínculo e a regra específica; não importe para todos uma única regra de idade ou benefício.',
 '**Art. 41 — estabilidade:** regra de **três anos de efetivo exercício**, para nomeado em cargo efetivo em virtude de concurso, com **avaliação especial de desempenho por comissão**. Estabilidade não se confunde com aprovação no concurso, simples tempo de posse ou impossibilidade de perder o cargo. Relembre as vias do § 1º e a conexão com art. 169 estudada na Aula 15.',
 '**Art. 42 — militares estaduais:** PMs e Corpos de Bombeiros Militares, baseados em **hierarquia e disciplina**. Não são a Polícia Civil nem as três Forças Armadas do art. 142. As remissões são precisas: não estenda automaticamente todo o regime de previdência ou estabilidade dos servidores civis aos militares.',
 '**Acumulação militar:** o art. 42, § 3º, remete ao art. 37, XVI, com **prevalência da atividade militar** e demais condições constitucionais. A Aula 16 explica as hipóteses e a redação da EC 138/2025, já anterior ao corte. Sindicalização e greve são proibidas pela remissão ao art. 142; candidatura militar deve ser resolvida pelo art. 14, § 8º, com a disciplina eleitoral identificada naquela aula.',
 '**Como concluir esta revisão:** resolva as seis questões de fixação e as seis do treino final sem consultar o gabarito; depois explique a regra correta e o erro de cada alternativa. Use os oito cartões e retorne à aula de origem dos pontos em que não conseguir justificar sua resposta. Este roteiro é didático; não é nota de corte nem previsão de desempenho na prova.',
 '**Fechamento do material:** as 17 aulas percorrem os **arts. 18 a 43**, com conexões indicadas, **204 questões autorais e 136 cartões** no tópico. Esses totais descrevem o acervo, não sua evolução pessoal. A próxima etapa é o **tópico 4 — Organização dos Poderes**, começando pelo **Poder Legislativo e Congresso Nacional, art. 44 e seguintes**, em nova sequência de aulas.'
 ],
 'Uma candidata foi nomeada após concurso para cargo efetivo e completou três anos de efetivo exercício. Seu resumo dispensa a avaliação especial para estabilidade e aplica automaticamente a mesma regra a todo militar estadual.',
 'O art. 41, § 4º, exige avaliação especial de desempenho por comissão. A regra civil não é automaticamente a disciplina de estabilidade militar: o art. 42 remete a disposições próprias, detalhadas na Aula 16.',
 ['Concurso como aquisição imediata da estabilidade.','Três anos desde a posse sem verificar efetivo exercício e avaliação especial.','RPPS do art. 40 aplicado indistintamente a todo vínculo público.','Militar estadual como destinatário automático de todo o art. 41.','Conclusão do acervo como conclusão automática do estudo pessoal.'],
 '**Art. 40: previdência. Art. 41: estabilidade civil no recorte constitucional. Art. 42: militares. Art. 43: regiões. Próximo: Organização dos Poderes.**',
 ['oe17_cf','oe17_camara'],
 [dict(title='Lei seca | art. 41, caput e § 4º',text='São estáveis após três anos de efetivo exercício os servidores nomeados para cargo de provimento efetivo em virtude de concurso público. § 4º Como condição para a aquisição da estabilidade, é obrigatória a avaliação especial de desempenho por comissão instituída para essa finalidade.')]
)

cards_text=[
 ('Qual é a finalidade e quem atua no art. 43?','A União pode articular sua ação, para efeitos administrativos, em um mesmo complexo geoeconômico e social, visando ao desenvolvimento e à redução das desigualdades regionais. Isso não cria outro ente autônomo do art. 18.'),
 ('Como distinguir art. 43 e art. 25, § 3º?','Art. 43: articulação administrativa da União para desenvolvimento regional. Art. 25, § 3º: Estados, mediante LC, podem instituir regiões metropolitanas, aglomerações urbanas e microrregiões de Municípios limítrofes para funções públicas de interesse comum. Nenhuma dessas regiões se torna novo ente federativo.'),
 ('O que a LC regula e como se relacionam os planos?','Art. 43, § 1º: condições de integração de regiões em desenvolvimento e composição dos organismos regionais. Os organismos executam, na forma da lei, planos regionais integrantes dos planos nacionais de desenvolvimento econômico e social, aprovados juntamente com estes.'),
 ('Quais os incentivos e qual o cuidado com diferimento?','Art. 43, § 2º: igualdade de custos e preços de responsabilidade pública; juros favorecidos para atividades prioritárias; isenções, reduções ou diferimento temporário de tributos federais de pessoas físicas ou jurídicas; prioridade hídrica no recorte do inciso IV. A lista admite outros na forma da lei. Adiar não é perdoar definitivamente.'),
 ('Como ligar água, proprietários rurais e sustentabilidade?','§ 2º, IV: regiões de baixa renda com secas periódicas, rios e água represada ou represável. § 3º: recuperar terras áridas e cooperar com pequenos e médios proprietários para água e pequena irrigação. § 4º, EC 132/2023: incentivos tributários do inciso III consideram sustentabilidade e redução de carbono sempre que possível.'),
 ('Como revisar competências, autonomia e intervenção?','Art. 23: tarefas materiais comuns, inclusive dos Municípios. Art. 24: legislação concorrente da União, Estados e DF; lei federal superveniente de normas gerais suspende a eficácia estadual apenas no que lhe for contrário. Art. 30 permite suplementação municipal no que couber. Autonomia é a regra; intervenção depende das hipóteses e procedimentos dos arts. 34 a 36.'),
 ('Quais marcos civis não devem ser confundidos?','Art. 37: princípios também alcançam a Administração indireta e qualquer Poder. Art. 38: mandato e compatibilidade têm regras específicas. Art. 40: RPPS dos titulares de cargos efetivos, com RGPS no recorte do § 13. Art. 41: três anos de efetivo exercício, cargo efetivo por concurso e avaliação especial por comissão; estabilidade não é imunidade contra perda do cargo.'),
 ('O que guardar dos militares e qual é a próxima etapa?','Art. 42 abrange PMs e Corpos de Bombeiros Militares, com hierarquia e disciplina e remissões determinadas. Acumulação: art. 37, XVI, com condições e prevalência militar; não transportar integralmente o regime civil. O material de Organização do Estado fecha nos arts. 18 a 43; a próxima sequência será Organização dos Poderes, começando pelo Legislativo no art. 44.')
]
cards=[dict(id=f'OE17-F{i+1}',q=q,a=a,lesson='OE17') for i,(q,a) in enumerate(cards_text)]
lesson=dict(id='OE17',topic='DC3',number=17,title='Regiões e revisão de Organização do Estado — art. 43',goal='Compreender integralmente o art. 43, comparar as espécies de organização regional e revisar os arts. 18 a 42 para fechar o percurso de Organização do Estado e preparar o início de Organização dos Poderes.',minutes=100,units=units,cards=cards,sessions=[dict(title='Sessão 1 · regiões, planejamento e incentivos',start=0,end=2),dict(title='Sessão 2 · água, sustentabilidade e revisão do percurso',start=3,end=5)],practiceMeta=dict(questions=12,inline=6,final=6,authoral=12,adapted=0,cards=8),reviewRows=[[q,a] for q,a in cards_text])
questions=[]

def question(u,stem,options,correct,whys,summary,trap,stage='inline',source=CF):
 i=len(questions)+1
 assert len(options)==len(whys)==4
 whys[correct]='Correta. '+whys[correct]
 questions.append(dict(id=f'OE17-A{i:02}',d='DC',t='DC3',lesson='OE17',unit=u,q=stem,o=options,a=correct,w=whys,e=summary,i=summary,p=trap,c='CORRETA',x=None,ref=None,natureza='autoral',origin='Autoral · Organização do Estado · Aula 17 · '+('fixação' if stage=='inline' else 'treino final'),source=source,format='mc',stage=stage))

question(0,'A articulação regional prevista no art. 43 da Constituição permite à União:',
 ['instituir nova categoria de ente federativo autônomo por simples ato administrativo.','articular sua ação, para efeitos administrativos, em complexo geoeconômico e social, visando ao desenvolvimento e à redução das desigualdades regionais.','substituir automaticamente os governos estaduais e municipais em toda região de baixa renda.','atribuir soberania às regiões que integrem um plano nacional de desenvolvimento.'],1,
 ['O art. 43 não acrescenta ente à enumeração do art. 18.','A alternativa conserva o sujeito, o caráter administrativo e a finalidade do caput.','Coordenar ações não é autorização para substituir os entes autônomos.','Regiões administrativas não recebem soberania pelo artigo.'],
 'A União pode coordenar a ação administrativa regional para desenvolvimento e redução de desigualdades, sem criar novo ente federativo.','Não confundir articulação administrativa e autonomia política.')

question(1,'Segundo o art. 43, § 1º, a lei complementar disporá sobre:',
 ['a aprovação de todo ato de execução de qualquer plano regional, sem espaço para outra disciplina legal.','a concessão de soberania às regiões e a retirada de sua integração aos planos nacionais.','as condições para integração de regiões em desenvolvimento e a composição dos organismos regionais que executarão, na forma da lei, os planos regionais.','a composição dos organismos regionais apenas quando não existir decreto federal sobre a matéria.'],2,
 ['A reserva tem objetos determinados; não exige LC nova para toda operação.','Não há soberania regional; os planos regionais integram os nacionais indicados.','São os dois objetos expressamente reservados à LC nos incisos I e II.','Decreto não substitui a reserva constitucional de LC.'],
 'LC: condições de integração e composição dos organismos regionais. Os planos regionais integram os nacionais e são aprovados juntamente com eles.','Memorize o instrumento e também o assunto reservado.')

question(2,'O art. 43, § 2º, III, prevê, como incentivo regional:',
 ['dispensa geral de tributos estaduais pela União, somente para empresas públicas.','exclusivamente perdão definitivo de tributos municipais de pessoas jurídicas.','adiamento permanente de qualquer tributo, sem necessidade de disciplina legal.','isenções, reduções ou diferimento temporário de tributos federais devidos por pessoas físicas ou jurídicas.'],3,
 ['O inciso menciona tributos federais e pessoas físicas ou jurídicas.','Não se limita a pessoas jurídicas nem prevê a fórmula municipal descrita.','O diferimento é temporário e a concessão observa a forma da lei.','A alternativa reproduz os instrumentos, o âmbito federal e os contribuintes indicados.'],
 'O inciso III alcança tributos federais de pessoas físicas ou jurídicas; diferimento temporário não é perdão definitivo.','Não apague federais, temporário ou pessoas físicas.')

question(3,'Sobre água, terras áridas e sustentabilidade no art. 43, assinale a alternativa correta:',
 ['Nas áreas do § 2º, IV, a União incentivará a recuperação de terras áridas e cooperará com pequenos e médios proprietários rurais; o § 4º remete aos incentivos do inciso III e a critérios ambientais sempre que possível.','O § 3º se dirige exclusivamente aos grandes proprietários, para transferência de suas terras à União.','O § 4º remete somente a fretes e seguros do inciso I e impede considerar redução de carbono.','O inciso IV exige regiões de alta renda sujeitas a inundações e dispensa qualquer disciplina ambiental.'],0,
 ['A alternativa distingue corretamente as remissões dos §§ 3º e 4º.','O texto cita pequenos e médios proprietários e cooperação, não transferência automática da terra.','O § 4º remete ao inciso III e expressamente menciona redução de emissões de carbono.','O recorte é baixa renda e secas periódicas; não há dispensa geral de normas ambientais.'],
 'Água e seca: inciso IV e § 3º. Sustentabilidade dos incentivos tributários: inciso III e § 4º, com a locução sempre que possível.','Não troque os destinatários nem os incisos remetidos.')

question(4,'Em matéria de legislação concorrente, sobrevindo lei federal de normas gerais contrária a parte de uma lei estadual, o art. 24, § 4º, determina:',
 ['a revogação integral da lei estadual, inclusive nos pontos compatíveis.','a inexistência jurídica da lei estadual desde sua edição.','a suspensão da eficácia da lei estadual no que lhe for contrário.','a perda definitiva de toda competência legislativa suplementar do Estado.'],2,
 ['O efeito é suspensão da eficácia e somente na parte contrária.','A superveniência da norma federal não equivale à inexistência original da lei estadual.','Esse é o efeito e o limite expressos do § 4º.','A competência suplementar não é eliminada de modo geral.'],
 'A lei federal superveniente de normas gerais suspende a eficácia da estadual apenas na parte incompatível; não ocorre revogação total automática.','Efeito jurídico e extensão da incompatibilidade são dois pontos diferentes.')

question(5,'Para a estabilidade no recorte do art. 41, a Constituição exige:',
 ['apenas aprovação no concurso, antes mesmo do exercício.','três anos de efetivo exercício, nomeação para cargo efetivo em virtude de concurso e avaliação especial de desempenho por comissão.','três anos contados da inscrição no concurso e avaliação exclusivamente informal da chefia.','qualquer vínculo público por três anos, inclusive cargo exclusivamente em comissão, com dispensa de avaliação.'],1,
 ['Aprovação isolada não preenche as condições constitucionais.','A alternativa reúne o caput e a condição do § 4º.','Inscrição no concurso não é efetivo exercício e a avaliação exigida é especial por comissão.','O art. 41 não concede essa estabilidade a todo vínculo público indistintamente.'],
 'Estabilidade: cargo efetivo por concurso, três anos de efetivo exercício e avaliação especial por comissão. Não é mera passagem de tempo desde a posse.','Separe concurso, investidura, exercício e avaliação.')

question(0,'Compare os arts. 25, § 3º, e 43. É correto afirmar que:',
 ['ambos permitem que o Município, por decreto, crie uma região autônoma equivalente a um Estado.','a região do art. 43 tem soberania, enquanto a região metropolitana possui apenas autonomia política municipal.','somente o art. 43 menciona planejamento; o art. 25, § 3º, afasta toda integração de funções públicas.','o art. 25, § 3º, permite aos Estados instituir, por LC, os agrupamentos ali indicados de Municípios limítrofes; o art. 43 trata da articulação administrativa da União para desenvolvimento regional.'],3,
 ['Há troca de sujeito, instrumento e natureza jurídica.','Nenhuma das regiões se torna novo ente dotado dessas prerrogativas pela norma citada.','O art. 25, § 3º, prevê integração da organização, planejamento e execução de funções públicas de interesse comum.','A alternativa diferencia competência estadual de organização metropolitana e articulação administrativa federal.'],
 'O nome região não uniformiza os regimes: art. 25, § 3º, e art. 43 têm sujeitos e objetos específicos, sem criação de novo ente federativo.','Compare sujeitos, instrumentos e finalidades antes de associar nomes iguais.','final')

question(1,'Um plano regional é apresentado como inteiramente separado dos planos nacionais de desenvolvimento econômico e social. À luz do art. 43, § 1º, II:',
 ['a apresentação está errada: os planos regionais integram os planos nacionais indicados e são aprovados juntamente com eles.','a separação é obrigatória porque a palavra regional afasta toda integração nacional.','o plano regional só pode ser executado pelo Congresso Nacional, sem organismos regionais.','a aprovação conjunta transforma a região em entidade federativa autônoma.'],0,
 ['É a relação de integração e aprovação prevista no inciso II.','A Constituição determina integração, em sentido contrário ao afirmado.','O texto prevê organismos regionais para a execução na forma da lei.','A articulação dos planos não altera a enumeração do art. 18.'],
 'Planejamento regional e nacional são articulados no art. 43; aprovação conjunta não cria autonomia federativa.','Regional não significa desvinculado do nacional.','final')

question(3,'Quanto ao § 4º do art. 43, incluído pela EC 132/2023, assinale a alternativa correta:',
 ['a concessão de incentivos tributários está expressamente dispensada de considerar sustentabilidade em qualquer situação.','sempre que possível, os incentivos regionais do § 2º, III, considerarão sustentabilidade ambiental e redução das emissões de carbono.','a norma se refere exclusivamente ao inciso IV e somente a obras de grande irrigação.','o dispositivo exclui toda pessoa física dos incentivos do inciso III.'],1,
 ['O § 4º determina a consideração dos critérios sempre que possível, não uma dispensa universal.','A alternativa mantém a remissão, a locução e os dois critérios expressos.','A remissão é ao inciso III; grande irrigação não é seu objeto textual.','O inciso III menciona pessoas físicas ou jurídicas; o § 4º não elimina esse alcance.'],
 'O § 4º associa os incentivos tributários regionais a critérios de sustentabilidade e redução de carbono sempre que possível; a EC 132/2023 já integra o corte adotado.','Guarde inciso III e sempre que possível.','final',EC132)

question(4,'A União pretende autorizar os Estados a legislar sobre questões específicas de matéria do art. 22. Conforme o parágrafo único desse artigo, o instrumento previsto é:',
 ['decreto, com transferência integral e definitiva de toda a matéria.','lei ordinária municipal, pois competência comum e privativa são equivalentes.','lei complementar, limitada à autorização sobre questões específicas das matérias relacionadas.','qualquer ato de organismo regional instituído na forma do art. 43.'],2,
 ['O texto exige LC e fala em questões específicas, sem a transferência geral afirmada.','A competência privativa da União não se confunde com tarefas comuns e não é delegada por lei municipal.','A alternativa preserva o instrumento e o alcance da autorização constitucional.','Organismo regional não recebe esse poder pelo art. 43.'],
 'Art. 22, parágrafo único: lei complementar pode autorizar os Estados a legislar sobre questões específicas das matérias listadas.','Não confunda autorização específica por LC com delegação ilimitada por decreto.','final')

question(5,'Um servidor civil é investido no mandato de Vereador e possui compatibilidade de horários com seu cargo. No recorte do art. 38, III:',
 ['perceberá as vantagens de seu cargo, emprego ou função, sem prejuízo da remuneração do cargo eletivo.','deve sempre se afastar e optar por uma remuneração, ainda que exista compatibilidade.','aplica-se automaticamente a regra de inatividade militar na diplomação.','o mandato elimina as exigências de legalidade, impessoalidade e eficiência no cargo de origem.'],0,
 ['A compatibilidade permite a percepção prevista no inciso III.','Essa não é a solução constitucional para Vereador com horários compatíveis; sem compatibilidade aplica-se a regra do inciso anterior.','A hipótese é civil e regida pelo art. 38, não pela regra eleitoral militar.','O exercício de mandato não dispensa os princípios do art. 37.'],
 'Vereador com compatibilidade: vantagens do vínculo e remuneração do mandato, na forma do art. 38, III. Prefeito e demais mandatos têm disciplina distinta.','Identifique o mandato e a compatibilidade antes de escolher a regra.','final')

question(5,'Ao revisar militares estaduais, uma candidata conclui que todos seguem integralmente a previdência e a estabilidade dos servidores civis e que podem acumular quaisquer dois cargos. A conclusão:',
 ['é correta, pois a remissão a um parágrafo do art. 40 incorpora automaticamente todos os seus dispositivos.','é correta apenas para policiais civis, porque todos pertencem ao art. 42.','é incorreta somente quanto à previdência: o art. 42 dispensa compatibilidade de horários para acumulação.','é incorreta: o art. 42 tem destinatários e remissões determinados, e seu § 3º exige leitura do art. 37, XVI, com prevalência da atividade militar e demais condições.'],3,
 ['Remissão determinada não incorpora indistintamente todo o artigo.','A Polícia Civil não é destinatária do caput do art. 42; a conclusão também erra sobre acumulação.','A compatibilidade e as demais condições não são dispensadas.','A alternativa preserva o regime próprio, as remissões e os limites da acumulação constitucional.'],
 'Militares estaduais: art. 42 e remissões precisas. Acumulação não é irrestrita, e a disciplina civil não é transportada integralmente.','Não transforme remissões específicas em equiparação universal de regimes.','final')

sources=[
 dict(id='oe17_cf',title='Constituição Federal — art. 43 integral e revisão dos arts. 18 a 42; conexões com arts. 3º, 14, 142 e 169',url=CF,note='Texto constitucional como fonte primária. Corte do percurso: 29/09/2026. Conferência em 21/11/2026; a revisão remete às aulas de origem para os detalhes e apoios jurisprudenciais.'),
 dict(id='oe17_camara',title='Câmara dos Deputados — Constituição atualizada; conferência do art. 43, §§ 1º a 4º, e dos dispositivos constitucionais da revisão',url=CAMARA,note='Fonte oficial de cotejo. Alterações posteriores ao corte não são incorporadas silenciosamente ao material.'),
 dict(id='oe17_ec132',title='EC 132/2023 — inclusão do § 4º do art. 43: sustentabilidade e redução das emissões de carbono',url=EC132,note='Alteração anterior ao corte legislativo adotado; integra o conteúdo principal desta aula.')
]
assert len(units)==6 and len(questions)==12 and len(cards)==8
assert sum(q['stage']=='inline' for q in questions)==6
assert all(sum(q['a']==i for q in questions)==3 for i in range(4))
P.mkdir(exist_ok=True)
(P/'oe17.json').write_text(json.dumps(dict(lesson=lesson,questions=questions,sources=sources),ensure_ascii=False,indent=2)+'\n')
print('OE17:',len(units),'blocos,',len(questions),'questões,',len(cards),'cartões.')
