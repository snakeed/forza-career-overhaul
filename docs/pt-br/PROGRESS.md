# Andamento

> 🌐 **Português** · [English](../en/PROGRESS.md)

**O que é.** A história do projeto até agora, fase por fase: o que foi construído, o
que foi testado no jogo e o que se mostrou fechado. A visão está em
[CAREER_MOD](../guides/CAREER_MOD.md) (em inglês); o mapa alavanca por alavanca em
[MOD_TOOLKIT](MOD_TOOLKIT.md); a evidência em [DISCOVERIES](../project/DISCOVERIES.md)
(em inglês). Rótulos: **verified** (mudança feita, efeito visto no jogo),
**observed** (visto com poucas corridas), **closed** (testado, não funciona).

## Linha do tempo

| fase | quando | o que mudou para o jogador | estado |
|---|---|---|---|
| **v0.1.0 e v0.2.0** | 31/10 | o pipeline: renomear, reordenar e liberar toda a carreira; séries novas a partir de um JSON; aplicação segura (lint, dry-run, backup, verificação, rollback); grids de IA (pool ou lista fixa), corridas de 23 carros de um só modelo, uma série de trackday, a auditoria da carreira vanilla | verified |
| **Baterias de teste 3–5** | início de nov | onde você larga (escolha livre ou último), treino separado da corrida, clima e hora da corrida, parada obrigatória por evento, grids pequenos (8, 12, 16 carros) | observed |
| **Fase 0.2 — prêmios** | 6–9/11 | pagamento e prêmios da carreira mapeados. Editar tabelas de pagamento, bônus ou condições de desafio muda só o que as telas mostram; **créditos e carros são concedidos pelo servidor, contra a lista de desafios dele**. O que funciona: pagamento que cresce com a duração da corrida, desbloqueio por progressão e desafios vanilla ativos que contam corridas de séries nossas | closed para prêmios próprios; observed para o resto |
| **Fase 0.3 — temporada própria** | 9–13/11 | uma cup nossa que se joga como as vanilla, pools de IA de um tema só e uma segunda cup feita sobre os desafios ativos do jogo (abaixo) | em andamento |
| **Fase 0.4 — formato de corrida** | 14/11 | a velocidade com que os pneus de uma série desgastam, a velocidade do relógio da corrida e quando a chuva começa e termina, cada um testado no jogo num oval curto (abaixo). Também o quinto e último teste de prêmio próprio pelos desafios: a tela mostra o carro que pusemos, e o servidor continua contando e pagando o dele | observado |
| **Fase 0.5 — o padrão da IA** | 15–16/11 | a IA de uma série deixa de sair da pista na mesma curva: uma edição global da faixa de velocidade da IA mais um campo nivelado no teto da classe, testados em Brands Hatch GP, Lime Rock, um oval e a classe A (abaixo) | verified |
| **Fase 0.6 — cobrindo os valores** | 16/11 | cada campo que uma série, um evento e o override dele podem definir foi testado no jogo ao longo da faixa, numa bancada de séries de um campo só: o que funciona, o que não tem efeito e o que não é seguro (abaixo) | verified |
| **Fase 0.7 — textos, travas e grupos** | 16–17/11 | a lista de carros cortada por ano, faixa de PI, lista de bloqueio e classe, o tamanho do treino por voltas ou treino livre com tempo, os pontos da série definidos por uma tabela por posição, o relógio do treino até o minuto, e o texto que uma série trancada mostra (abaixo). Também o que **não funciona**: descrições, o limite de treino de uma cup e o rótulo de uma ladder não mostram nada na tela | verified / observed |
| **Fase 0.8 — arte própria** | 18/11 | uma série pode mostrar **um pôster nosso**, com nome próprio, instalado pela ferramenta do mod só com Python; vários pôsteres entram de uma vez, e um pôster perdido (depois de um update do Steam) só deixa o cartão sem arte (abaixo) | observed |
| **Fase 0.9 — vídeo de introdução, seleção de carro e o índice de arquivos do install** | 19/11 | uma série pode tocar **um vídeo de introdução nosso, com nome próprio**: o jogo lê um arquivo novo do install quando o caminho dele está no índice de arquivos do install (`hash.manifest`), cujo hash agora calculamos; a seleção do primeiro carro não funciona nas nossas séries, então fica desligada (abaixo) | verified / observed |
| **Fase 0.10 — modificações visuais só no install** | 19–20/11 | o mapa da pasta `media` do install e a lista do que mudamos nela visualmente (configurações de render, nível de detalhe dos carros, aparência das pistas, chuva no vidro e na lente, câmera, inclusive a de primeira pessoa com a posição do olho do motorista por carro, a marca d'água do modo foto), com uma ferramenta publicada para as mudanças em XML solto ([INSTALL_VISUAL_MODS](../reference/INSTALL_VISUAL_MODS.md)); a regra descoberta do jeito difícil: um zip reescrito precisa manter cada entrada no seu offset, senão o menu perde o fundo animado (D120); e com o "FOV da câmera personalizado" ligado no jogo o FOV do ini é ignorado e vale o slider | observed (uma máquina) |
| **Fase 0.11 — perfil-base, Intro Series e mapeamento fechado** | 22/11 | o mapeamento da carreira está fechado. Toda série do Forza Career Overhaul (FCO) agora nasce do nosso **perfil-base** documentado, dentro de uma cup própria do FCO ao lado da Builders Cup vanilla (que continua intocada), começando pela **Intro Series** (lista aberta de carros, IA seguindo o seu carro, pôster próprio e vídeo de introdução em tela cheia, chuva cronometrada em Brands Hatch e ciclo dia-noite em Le Mans) | verified / observed |
| **Fase 0.12 — o banco de dados do jogo** | 22–23/11 | o banco de dados do install (gamedb) é lido pelo jogo: a câmera de capô de um carro, o limite de velocidade do pit e a velocidade da largada lançada de uma pista seguem uma linha editada, e os preços de peças em pontos de carro podem ir a 0 pelo cache. O que **não** funciona: as tabelas de IA do gamedb (ritmo, erros, temperamento, pilotos nomeados), o preço dos carros, o desconto de afinidade e o crédito de marco de nível do piloto, que o servidor confere (abaixo) | verified / closed |
| **Fase 0.13 — pistas próprias que pagam** | 24–25/11 | como uma pista nossa pode render créditos e XP: o servidor só paga os ids de pista das tabelas de crédito/XP do jogo, o campo de pista do evento escolhe a pista que carrega e o pagamento, e os dados atrás de um id pagante podem ser trocados. Próximo: uma pasta de pista clonada atrás de um id pagante, e o launcher do mod preenchendo vários desses "slots" por temporada (abaixo) | observed |

## Fase 0.3, descoberta por descoberta

| descoberta | o que habilita | estado | evidência |
|---|---|---|---|
| Uma série nossa com **vários eventos** roda em sequência, soma pontos por piloto e termina no último evento | temporadas feitas de séries com várias corridas | verified | D62 |
| **O jogo lê o roster da IA pelo cache**, não pelo install; a IA fica no teto da janela do roster | grids de IA refeitos com a ferramenta normal de aplicação, sem editar o install | verified | D60, D61 |
| **A escala de PI do jogo** (C 500, B 600, A 700, S 800, R 900) não é a coluna PI do catálogo | tetos e janelas corretos | verified | D63 |
| **Um roster de IA por classe** mantém o grid na classe do jogador (só alemães, de C a S) | séries por classe com grid honesto | verified | D64 |
| **Um pool fechado de modelos escolhidos** dá um grid só desses modelos | campeonatos de uma marca, de um modelo ou temáticos | verified | D65 |
| A lista de carros da própria série **não filtra** o documento do roster | o roster tem de ser escrito no próprio documento | closed | D66 |
| **Um documento de roster vanilla com cópia idêntica pode ser liberado** (aponta-se o evento para a cópia) e reaproveitado como pool nosso | pools próprios em escala: 313 documentos liberáveis | verified | D67 |
| **Pools próprios de IA funcionam em todos os tamanhos testados**: 4, 12 (só americanos), 21 (só italianos) e 37 modelos (só anos 2010) encheram o grid inteiro com o tema, depois de liberar mais 8 documentos vanilla de uma vez, com o hub e o online intactos | campeonatos temáticos por país, marca ou década | verified | D68 |
| **Nossas séries contam nos desafios do próprio jogo e o prêmio real chega**: voltas, pista e carro contam 1 para 1; dez corridas em um Mustang deram o Mustang; uma vitória em Suzuka com um Nissan liberou o Nissan; dez voltas em Daytona com uma Ferrari deram uma Ferrari 488 GTB. O progresso fica no servidor: ao reabrir o jogo a tela mostra 0% até a primeira corrida da sessão | uma série pode ser feita para servir um desafio ativo | verified | D69 |
| **Um desafio de pontuação de segmento conta só pela pista e paga um carro**: o desafio ativo "pontuação de segmento 8 ou mais em Daytona Sports Car" completou ao terminar uma série nossa nessa pista e entregou um Porsche 911 RSR; é o único desafio de segmento ainda ativo | uma série pode servir a mais de um desafio ativo | verified | D71 |
| Um documento de roster de 46 vagas ainda mostrou **24 pilotos** | grids acima de 24 seguem fechados por enquanto | observed | D70 |
| **Primeira temporada, "Ovais Alemães"** (6 séries em 3 grupos, numa cup própria): a cup aparece, o grupo 2 fica trancado até o 1 terminar, a IA só alemã fica na classe do jogador | a primeira temporada jogável | primeiro grupo jogado; grupos 2–3 ainda não | — |
| **Segunda temporada, "Turnê dos Desafios"** (uma cup de cinco grupos, um por desafio ativo, cada um com a sua lista de carros e IA de um tema só): aplicada no jogo, a cup aparece; os grupos de Suzuka e Daytona foram jogados de ponta a ponta (IA toda japonesa e toda Ferrari; a vitória e as voltas contaram; chegaram o Nissan, uma Ferrari 488 GTB e um Porsche 911 RSR) | uma temporada que segue os desafios mensais do jogo | dois grupos jogados; três a jogar (exigem carros que o jogador ainda não tem) | D69, D71 |

## Fase 0.4, descoberta por descoberta

| descoberta | o que habilita | estado | evidência |
|---|---|---|---|
| **A escala de desgaste de pneu da série funciona** (com o desgaste ligado na dificuldade do próprio jogador): 6 contra 1 em 10 voltas fez o carro perder aderência no fim; o % de dano quase não mexeu, então é uma medida ruim. O próprio jogo só usa 1, 3, 4 e 6 | uma série escolhe a rapidez com que o pneu cai; sprint 1, longa 3 ou 4, dura 6 | observado (uma corrida de cada, por sensação) | D72 |
| **O relógio da corrida corre a partir do override do evento, não do padrão da série**: o par de chaves `TimeOfDayTimeScale` e `TimeOfDayTimeScaleOverride` no override do evento levou uma corrida de 10 voltas num oval da tarde à noite (144 mais rápido que 60); o padrão da série sozinho (24, 60, 144) não moveu nada. Largar às 22h também funciona | uma corrida do dia à noite em poucos minutos; pôr do sol em hora marcada | observado (a olho) | D73 |
| **O clima tem bloco próprio para o treino e para a corrida**: chuva só no treino e chuva só na corrida funcionaram na mesma série | treino seco e corrida molhada, ou o contrário | observado | D74 |
| **O corpo de uma previsão de clima pode ser editado, e os tempos das fases são em segundos reais**: fases reajustadas para 100 s e 50 s seguiram a edição numa corrida de 300 s, e uma fase trocada por céu limpo apareceu. Uma transição de 20 s para céu limpo secou a pista de uma vez, brusco demais | chuva que começa, chega ao máximo e termina em hora marcada; use transição longa ou uma fase intermediária ao limpar | observado (a olho) | D74 |
| **Nossas séries de teste diferem das vanilla** nos interruptores de comportamento da IA (o elástico está desligado, a largada de autorama está ligada) e em alguns padrões da série, porque são cópias de uma série de bancada | resultados da bancada descrevem uma IA de bancada; o bloco vanilla é o que se usa numa temporada | auditoria | [SERIES_FIELD_VALUES](../reference/SERIES_FIELD_VALUES.md) |

Todos os valores que as séries vanilla usam, campo por campo, estão em [SERIES_FIELD_VALUES](../reference/SERIES_FIELD_VALUES.md).

## Fase 0.5, descoberta por descoberta

| descoberta | o que habilita | estado | evidência |
|---|---|---|---|
| **Estreitar a faixa de velocidade por piloto da IA** (duas chaves do arquivo de estatísticas da IA) reduziu muito as saídas de pista; nenhuma pista as sobrescreve, então vale em todo lugar | uma edição corrige a IA saindo da pista em todas as séries | verified | D76 |
| **Um limite de velocidade fora da pista mais alto** faz a IA se recuperar mais rápido depois de sair; com mais três chaves de recuperação juntas, ela também perde menos o controle | uma recuperação mais suave | observed | D77, D86 |
| **Um campo nivelado no teto da classe** põe os 23 carros da IA no mesmo PI, em modelos escolhidos, na classe S e na classe A; o modelo ainda define o ritmo (quatro modelos lentos ficam 4–7 s atrás) | séries de classe com um campo honesto e parelho; modelos lentos podem ser trocados | verified | D78 |
| O **rótulo de dificuldade da IA e o número de vagas da série não agem**; os valores de dano e desgaste foram mascarados pelo preset do jogador | não usar como alavancas da IA | verified (grid, ritmo); observed (dano, desgaste) | D79 |
| **Um arquivo novo por pista no zip de estatísticas da IA** é lido pelo jogo | ajustar uma pista só | verified | D80 |

## Fase 0.6, descoberta por descoberta

| descoberta | o que habilita | estado | evidência |
|---|---|---|---|
| **Voltas, hora e minuto de início, o par de velocidade do relógio e o tipo de largada** valem ao longo da faixa no override do evento; um **teto de desempenho de 300** no override barra o carro acima dele | voltas, horário e largada por evento; um portão de verdade para o carro | verified | D81 |
| **O documento de elenco da IA decide o grid**: classe aberta, teto 0 e as vagas da própria série não mudam nada; um gerador muda só o tipo de largada | para mudar o grid, escreva o documento de elenco | verified | D82 |
| **Clima por id de previsão** vale na corrida e no treino (nublado, limpo, tempestade, parcialmente nublado); uma previsão de uma fase com cinco céus começou limpa em quatro corridas de quatro | o céu por evento; a ordem dos céus pode ser a alavanca | verified (ids); observed (primeiro céu) | D83 |
| **A fase de construção, um portão de evento e um de série** funcionam; uma série do tipo vitrine de recompensa concluiu e não pagou nada | uma temporada que pula a tela de montagem e destrava em ordem | verified | D84 |
| Um treino de 30 minutos e a flag de pular volta **não fazem nada** aqui; a carreira **não tem qualificação**; dois geradores derrubaram a conexão, um travou o jogo e um documento de elenco vazio derruba a corrida | uma lista do que não usar | verified (sem efeito); observed (geradores) | D85 |

## Fase 0.7, descoberta por descoberta

| descoberta | o que habilita | estado | evidência |
|---|---|---|---|
| A **hora de início do treino** é um campo à parte da hora da corrida; o **minuto de início** também funciona (30 e 15) | treino e corrida em horas diferentes, até o minuto | verified | D87, D90 |
| **0 voltas de treino** dão uma volta e depois um treino livre de 10 minutos; 5 voltas dão 5; o limite de tempo do treino só aparece no treino livre; duas paradas obrigatórias exigem duas | o tamanho do treino por evento | observed | D95 |
| Uma **lista de bloqueio** ofereceu 635 carros sem o carro nomeado; só o filtro de **classe** ofereceu só aquela classe; classe e lista de aceitos se cruzam; a severidade estrita não mostrou nada | excluir carros pelo nome ou restringir por classe, sem lista de aceitos | observed | D96 |
| Os quatro **switches de comportamento da IA** na corrida de uma série agem um a um: catch-up desligado solta o fundo do grid, slow-down desligado dá menos separação com os carros lentos, proximity desligado deixa a IA menos atrás de contato; position spread desligado não muda nada | um grid de IA mais solto ou mais apertado por série | observed | D97 |
| **Faixas de ano, preço e PI da lista de carros** cortam o que a carreira oferece, com lista de bloqueio vazia e classe Any (a faixa de PI é a da escala do jogo; o campo de preço não está na unidade do catálogo) | uma série de carros antigos ou recentes, ou de uma faixa de PI, sem citar carros | observed | D88 |
| A **tabela de pontos** do evento define os pontos da série pela posição de chegada; o campo da volta-alvo não mostra efeito | uma série que paga pontos próprios por posição | observed | D89 |
| Uma parada obrigatória no override faz a corrida exigir uma parada; os cinco switches de IA do bloco de treino não mudaram a corrida; a largada com carro-guia da NASCAR Moderna parecia igual às outras | uma parada por evento; os switches do treino ficam como no vanilla | verified (parada); observed (resto) | D90 |
| O limite de treino de uma cup, o rótulo de uma ladder e a lista de conclusão de uma ladder **não mostram nada** na tela | nada a entregar com eles | observed | D91 |
| A **descrição** de série, ladder e cup não é desenhada por nenhuma tela da carreira, nem nas vanilla | o nome é o único texto visível | observed | D92 |
| O **texto do bloqueio** de uma série trancada por outra série, por uma ladder ou por um evento é o nosso texto no cartão, até 249 caracteres (quebra em linhas; o cartão cresce); valor vazio mostra um marcador de texto ausente; um bloqueio por **nível de piloto** mostra sempre a mensagem do jogo | motivos de bloqueio claros, no nosso idioma | observed | D93, D94 |

## Fase 0.8, descoberta por descoberta

| descoberta | o que habilita | estado | evidência |
|---|---|---|---|
| O **pôster** de uma série (`ImagePath`) e a imagem de uma ladder trocam a arte dos cartões; o banner e o botão da série não mudaram nada visível | apontar cada série e ladder para uma arte adequada | observed | D98 |
| **Pôster com arte nossa** aparece no cartão da série: uma entrada nova, com nome próprio, nos arquivos de pôster do jogo, no formato das entradas vanilla (grade de 4096 bytes, campo com o offset dos dados); Deflate é aceito, então não precisa do runtime da Microsoft | cada série do mod com o próprio pôster | observed | D99–D102 |
| Vários pôsteres gravados de uma vez, e um removido, funcionam; uma série cujo pôster falta mostra o cartão sem imagem e nada quebra | instalar todos os pôsteres num passo só; perder a arte (update do Steam) não quebra a carreira | observed | D103, D104 |

## Fase 0.9, descoberta por descoberta

| descoberta | o que habilita | estado | evidência |
|---|---|---|---|
| O **`IntroVideoPath`** da própria série toca o vídeo na entrada, sem nenhum outro campo; a lista de cores (`IntroCarColors`) sozinha não muda nada; o campo de vídeo da **ladder** não mostrou nada | uma série própria com vídeo de introdução, escolhido entre os vídeos do jogo pelo nome | observed | D105 |
| A **seleção do primeiro carro** (`FirstCarSelectEnabled` true) lista `FirstCarSelectCars`, mas confirmar um carro deu erro e voltou ao menu nas nossas séries, mesmo para um carro que o jogador tem e a série aceita; com **false** a tela some, o vídeo continua e a corrida roda normal | manter o vídeo e tirar a tela que quebra; oferecer escolha de carros é a seleção normal da lista de carros da série (três carros aceitos aparecem todos) | observed | D105, D106 |
| A introdução é uma **cena 3D escolhida pelo nome do vídeo**, com música e narração próprias; um nome desconhecido cai numa cena padrão. Com `PlayIntroVideoFullScreen` **true** a série toca o próprio `.bk2`, em tela cheia, sem cena e sem narração | um vídeo de introdução simples, sob nosso controle | observed | D107, D108 |
| Um `.bk2` com **nome novo** deu tela preta; sobrescrever um vídeo que nenhum dado do jogo cita tocou o conteúdo novo | conteúdo próprio sem mexer no vídeo de nenhuma série vanilla | observed | D109, D111 |
| **O índice de arquivos do install**: `media\base\hash.manifest` lista cada arquivo e pasta que o jogo pode ler, com um hash do caminho que reconstruímos para os 5.188 registros dos dois índices; acrescentar um registro fez o vídeo de nome novo tocar | **arquivos novos no install** (hoje vídeos; qualquer arquivo solto que o jogo procura pelo caminho) | verified | D110, D112, D113 |

## Fase 0.11, descoberta por descoberta

| descoberta | o que habilita | estado | evidência |
|---|---|---|---|
| **Perfil-base próprio**: toda série da FCO passa a partir dos nossos padrões documentados (lista aberta por blocklist, padrão de IA, padrões de sessão) em vez de herdar valores ocultos de uma série doadora vanilla | séries previsíveis, sem tetos escondidos nem grids quebrados; pronto para um instalador voltado ao jogador no futuro | verified | — |
| **Intro Series**: primeira série da FCO no perfil-base, dentro de uma cup da FCO ao lado da Builders Cup vanilla — lista aberta de carros (excluindo classe X), IA seguindo o seu PI no padrão de IA, pôster próprio e vídeo de introdução em tela cheia, Brands Hatch com ciclo de chuva cronometrado de 3 minutos (segundos reais), Le Mans com ciclo dia-noite (relógio x144) e treino seco pela manhã separado da corrida | uma abertura jogável completa mostrando o que o mod entrega | verified / observed | D73, D74, D76, D96, D101, D119 |
| **Um documento de IA por grade**: séries vanilla com vários eventos repetem o mesmo elenco de IA entre eventos e só sobem o piso de PI evento a evento | um documento de IA por grade (reaproveitando cópias vanilla livres ou reapontadas, ou um arquivo novo com o `Id` calculado a partir do nome, lido pelo jogo no servidor FCO local em 24/12/2026) | verified (dados) | D67, D150, D151 |
| **Aplicar com o jogo aberto refutado**: gravar no cache com o jogo rodando falha imediatamente no primeiro arquivo (`WinError 5`, acesso negado) porque o jogo trava os blobs do cache | feche sempre o jogo antes de aplicar mudanças; variedade em jogo vem de pools grandes de IA, previsões com vários céus e travas de progressão | verified | — |

## Fase 0.12, descoberta por descoberta

Edições no gamedb também chegam ao jogo online: restaure o arquivo vanilla antes de entrar online.

| descoberta | o que permite | estado | evidência |
|---|---|---|---|
| **Uma linha editada do gamedb instalado vale no jogo**: a câmera de capô de um carro mudou; a pasta `patch` do install não aplica gamedb na versão Steam | ajustes por carro e por pista pelo banco de dados do jogo | verified | D132, D135 |
| O **limite de velocidade do pit** (metros por segundo) e a **velocidade da largada lançada** de uma pista vêm do gamedb | pit e largada por pista para corridas longas | observed | D133, D140 |
| Os **preços de peças em pontos de carro** vêm de um arquivo do cache; com todo preço em 0 as peças saem de graça | uma economia de upgrades própria | observed | D128 |
| O cliente converte o XP total em nível com uma tabela do cache; o nível mostrado segue o arquivo | — (só tela) | observed | D131 |
| O preço dos carros não está no gamedb; o desconto de afinidade e o crédito de marco de nível são conferidos ou pagos pelo servidor | não usar | closed | D129, D130, D142 |
| As **tabelas de IA** do gamedb (ritmo, limite do aprendizado, médias de erro, temperamentos, pilotos nomeados, escala de erro por classe) não deram efeito claro na IA da carreira | o padrão de IA continua no arquivo de estáticos de IA | closed | D134, D136–D139, D143–D145 |
| `SeriesSpecDivisionId` é ignorado pelo seletor de carros | filtrar carros por lista, classe, ano ou PI | closed | D141 |

## Fase 0.13, descoberta por descoberta

| descoberta | o que permite | estado | evidência |
|---|---|---|---|
| Um **id de pista novo** é aceito pelo jogo mas rende 0 CR e 0 XP, mesmo com linhas copiadas nas tabelas por pista | ids novos não são caminho para pagar | closed | D146 |
| O campo de pista do evento (`override.Track`) escolhe **a pista que carrega e o pagamento**; o GUID da pista não escolhe nada; os dados atrás de um id pagante podem apontar para outra pasta de pista e ele continua pagando | uma pista nossa rende atrás de um id pagante | observed | D147, D148 |
| O servidor paga **os ids das tabelas de crédito/XP do jogo**, mesmo ids sem evento na carreira (o layout 3 de Yas Marina pagou); layouts reais fora das tabelas não pagam, ativos ou não | o pool de "slots" são os ids da tabela; os menos usados são os candidatos | observed | D149 |

## O que vem

Rótulos: **viable** (o mecanismo é conhecido), **to test** (plausível, pede uma corrida controlada no jogo), **not possible**
(decidido pelo jogo ou pelo servidor, não pelos dados de conteúdo). Esses resultados foram medidos com o serviço online oficial;
um servidor local do FCO para a carreira single-player offline está **em desenvolvimento e não foi lançado**
([MOD_TOOLKIT](MOD_TOOLKIT.md)).

| item | por quê | estado |
|---|---|---|
| **Pools de IA próprios em escala** | um roster por série sobre os documentos liberáveis (marca, década, país) | viable |
| **Trilha de entrada em E e D** | 209 de 711 carros não estão em nenhum evento; E (31 de 50 usados) e D (50 de 106) são as classes pior servidas; séries curtas para eles, com uma faixa de IA que mantém o grid na classe | viable |
| **Matriz carro × evento** | uma lista que põe todo carro em ao menos um evento transforma o catálogo em carreira; limites numéricos (ano, potência) não foram testados | viable, em parte to test |
| **Lista permanente de eventos** | o conteúdo com prazo (Featured) não tem casa permanente; reaparentar uma série com ids novos está provado, sintetizar as listas é a parte aberta | viable |
| **Formato de corrida** | escala de desgaste, velocidade do relógio e tempo do clima estão provados (Fase 0.4); combustível, classificação, as flags de comportamento da IA contra as da série e uma transição suave para céu limpo seguem para testar | em parte feito, o resto a testar |
| **Composto de pneu da carreira** | listas por modo nas flags do cliente definem o pneu padrão dos modos online, não o da carreira; acrescentar um item de carreira é uma entrada | to test |
| **Grids acima de 24 carros** | sem precedente: todo documento vanilla pede 23 IA + o jogador ([OPEN_QUESTIONS](../project/OPEN_QUESTIONS.md) 8) | to test |
| **Vídeo de introdução próprio** | provado de ponta a ponta com um vídeo copiado (D113): instalar o `.bk2`, acrescentar o registro no índice, apontar a série em tela cheia ([INTRO_VIDEO](../reference/INTRO_VIDEO.md)); um clipe nosso, codificado em Bink 2 revisão `KB2j`, toca no jogo com o som (D114, D118); um comando codifica, instala e indexa; o som sai de um lado só | observed |
| **Arquivos novos no install** | o índice de arquivos está resolvido ([INSTALL_INDEX](../reference/INSTALL_INDEX.md)): outros arquivos soltos que o jogo lê pelo caminho (texturas, sons, cenas) podem agora ser acrescentados em vez de sobrescritos; cada tipo pede o próprio teste | to test |
| **Arte própria por série** | provada no jogo (D99–D104): um pôster nosso por série, gravado pela ferramenta do mod só com Python; falta o passo de instalação para o jogador e a arte em si | viable |
| **Pistas próprias que pagam** | uma pista clonada ou editada atrás de um id pagante (D146–D149); um id carrega uma pista por vez, então o launcher preenche vários slots por temporada (vários layouts podem dividir uma pasta) e restaura os arquivos vanilla antes do online | to test |
| **Outros idiomas** | textos novos são escritos em pt-BR e en-US primeiro; os outros 19 idiomas são sincronizados antes do lançamento (nomes traduzidos como rascunho, inglês como texto de reserva) | na release |

**Not possible, não repetir:** aplicar edições com o jogo aberto ("carreira ao vivo", falha com trava de arquivo), Qualifying real (D33), prêmios próprios e edição de pagamento no cache ou nos arquivos do install (o servidor concede), afinidade com fabricante (valor do servidor; o substituto é a série de uma só marca), física, economia da conta e chaves globais de IA que também atingem o multiplayer, a IA da carreira pelo gamedb e pagamento em ids de pista fora das tabelas de crédito/XP.

## Como ajudar

- **Rode o pipeline numa cópia** e relate o que quebra: [GETTING_STARTED](GETTING_STARTED.md) leva cerca de 15 minutos e nunca toca o jogo.
- **Construa uma série** a partir de um spec e abra uma issue com o spec: uma década, um país, um grid de uma só marca, uma trilha de entrada.
- **Resolva uma pergunta em aberto**: cada item de [OPEN_QUESTIONS](../project/OPEN_QUESTIONS.md) nomeia o experimento que decide.
- **Melhore um guia** com um sintoma que você viu e a causa: [TROUBLESHOOTING](../guides/TROUBLESHOOTING.md).

## Lendo a evidência

Achados marcados *observed* dependem de uma ou duas corridas. Se o seu resultado
diferir, abra uma issue com os números (veja o README, seção "Contributing").
Histórico de versões: [CHANGELOG](../../CHANGELOG.md).
