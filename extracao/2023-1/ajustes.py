# Correções manuais de 1º sem 2023 (conferidas contra os recortes do PDF).
# Sem respostas: a alternativa correta vem só do gabarito oficial.

TOPICOS = {
    1: "Charge e linguagem não verbal", 2: "Pré-história (técnicas)", 3: "Globalização", 4: "Conjuntos e lógica (diagramas)",
    5: "Microbiologia e história da ciência", 6: "Fermentação", 7: "Renascimento Comercial e Urbano", 8: "Porcentagem",
    9: "Matrizes", 10: "Porcentagem e notação científica", 11: "Fontes de energia (hidrogênio)", 12: "Paráfrase",
    13: "Meio técnico-científico-informacional", 14: "Biotecnologia (DNA recombinante)", 15: "Interpretação de texto",
    16: "Viroses (poliomielite)", 17: "Equilíbrio químico (constante)", 18: "Microscopia e citologia",
    19: "Imprensa e Renascimento", 20: "Geometria molecular e poliedros", 21: "Geometria molecular",
    22: "Eletrodinâmica (diferença de potencial)", 23: "Tecnologia no campo", 24: "Interpretação de texto",
    25: "Vocabulário (antônimos)", 26: "Razão e proporção", 27: "Sistema binário e leitura de gráficos",
    28: "Orações reduzidas (relação de sentido)", 29: "Ciberespaço e Geografia", 30: "Cartum e interpretação",
    31: "Cultura de massa no Brasil", 32: "Cinemática (velocidade média)", 33: "Ondulatória (v = λ·f)",
    34: "Função afim", 35: "Raciocínio lógico (palavras)", 36: "Astronomia e telescópios", 37: "Cartografia (GPS)",
    38: "Geometria (circunferência e retas)", 39: "Interpretação de texto", 40: "Figuras de linguagem (metáfora)",
    41: "Relevo brasileiro", 42: "Estatística (dispersão)", 43: "Escala e perímetro", 44: "Interpretação de texto",
    45: "Vocabulário", 46: "Geografia e Matemática (conceitos)", 47: "Tabela periódica", 48: "Eletromagnetismo",
    49: "Raciocínio lógico (visual)", 50: "Sequências cíclicas", 51: "Revolução Neolítica", 52: "Lei de Hess",
    53: "Contribuição africana na tecnologia", 54: "Gêneros textuais e oralidade",
}

FIGURAS = {
    "fig-q04": (3, 40, 500, 430, 716),           # diagramas de Euler-Venn (alternativas)
    "fig-q43": (18, 380, 555, 565, 716),         # planta baixa
    "fig-redacao": (23, 271, 246, 537, 437),     # charge do Texto III
    "fig-q19": None,                             # era só a caixa do texto
    "fig-apoio-53-54": None,                     # idem
}
OK_FIGURAS = ["fig-q01", "fig-q07", "fig-q11", "fig-q22", "fig-q27", "fig-q30", "fig-q35", "fig-q40", "fig-q49",
              "fig-apoio-20-21"]
OK = [7, 11, 40]
OK_APOIOS = ["12-13", "15-16", "24-25", "28-29", "53-54"]

APOIOS = {
    "20-21": dict(texto=r"""
Platão (428 a.C. – 347 a.C.), filósofo e matemático grego, defendia uma teoria segundo a qual a natureza era composta por sólidos minúsculos, conhecidos hoje pelo nome sólidos platônicos.

Um sólido platônico, na matemática, é descrito como um poliedro convexo no qual

- todas as faces são formadas por polígonos regulares e congruentes entre si;
- o mesmo número de arestas encontra-se em todos os vértices; e
- os ângulos poliédricos são congruentes entre si.

Muitos séculos depois, os químicos estabeleceram teorias que lhes permitiram a criação de modelos de geometrias moleculares, algumas das quais estão mostradas na imagem: Linear (180°), Trigonal plana (120°), Tetraédrica (109,5°), Bipiramidal trigonal (90° e 120°) e Octaédrica (90°) — ver figura.
"""),
    "32-33": dict(texto=r"""
Uma tecnologia cada vez mais utilizada é a chamada NFC (*Near Field Communication* ou “Comunicação por Campo Próximo” em português). Entre as principais aplicações, está o uso de dispositivos móveis para pagamentos a distância e também o de cartões, equipados com chips, para pagamentos, acesso a transportes públicos, apresentação de cartões de visitas eletrônicos, entre outros. Essa tecnologia funciona por ondas de rádio que se propagam no ar com velocidade aproximada de $3{,}0 \times 10^{8}$ m/s, em uma operação que leva um intervalo de tempo de aproximadamente 0,1 ns.

Considere as seguintes informações:

- M (mega) $= 10^{6}$; c (centi) $= 10^{-2}$; n (nano) $= 10^{-9}$
- $v = \lambda \cdot f$
- $v = \dfrac{\Delta S}{\Delta t}$
"""),
    "44-45": dict(texto=r"""
**Cherry picking in the media**

Cherry picking is often used by the media, particularly in the case of less reputable media bodies, when they present only one side of a story, or give it disproportional coverage while ignoring facts that could support alternative viewpoints.

For example, consider a situation where a new study, which is based on the input of thousands of scientists in a certain field, finds that 99 % of them agree with the consensus position on a certain phenomenon, and only 1 % of them disagree with it. When reporting on this study, a reporter who engages in cherry picking might say the following:

“A recent study found that there are plenty of scientists who disagree with the consensus position on this phenomenon.”

This statement represents an example of cherry picking, because it only mentions the fact that the study found that some scientists disagree with the consensus position on the phenomenon in question, while ignoring the fact that the study in question also found that the vast majority of scientists support this position.

<small>&lt;https://tinyurl.com/yjem2sm2&gt; Acesso em: 28.10.2022. Adaptado.</small>
"""),
}

SUBST = {
    1: dict(enunciado=r"""
Leia a charge. (Charge — ver figura: “The evolution of communication”.)

<small>&lt;https://tinyurl.com/ms4ycbkz&gt; Acesso em: 28.10.2022. Original colorido.</small>

Ao analisar a linguagem verbal e não verbal da charge apresentada, pode-se concluir corretamente que
"""),
    4: dict(enunciado=r"""
Peter Drucker, pai da Administração moderna, enunciou a proposição *“Todas as inovações eficazes são surpreendentemente simples”*.

Considere verdadeiras a proposição de Drucker e a proposição **p**: *“uma roda é uma inovação eficaz”*. Em cada alternativa são apresentados diagramas de Euler-Veen, nas quais **A** é o conjunto das inovações eficazes, **B** é o conjunto das inovações “supreendentemente simples”, e existe uma região tracejada que representa o conjunto ao qual uma roda pertence.

Assim sendo, assinale a alternativa cujo diagrama indica corretamente as relações descritas. (Os diagramas estão na figura.)
""", alternativas=dict(A="Diagrama (A) — ver figura.", B="Diagrama (B) — ver figura.", C="Diagrama (C) — ver figura.",
                       D="Diagrama (D) — ver figura.", E="Diagrama (E) — ver figura."),
        figura="fig-q04", dependeFigura=True, podeEmbaralhar=False,
        revisao=["Alternativas são diagramas: aparecem só na figura (por isso não se embaralham)."]),
    8: dict(enunciado=r"""
Em meio às cidades, tem germinado um modelo de negócio: as fazendas verticais.

Nelas os alimentos são cultivados em uma espécie de laboratório que pode ser montado em prédios ou contêineres. Nesse processo, utiliza-se um litro de água por pé de alface, produzindo hortaliça livre de agrotóxicos. Contudo, se fosse no campo, seguindo o modelo tradicional, estima-se que seriam necessários 40 litros de água por pé de alface. Além disso, se no campo a semente pode levar até 70 dias para virar a hortaliça, na fazenda vertical, a média é de 40 dias.

Assim, é correto afirmar que as fazendas verticais promovem uma redução de cerca de \_\_\_**I**\_\_\_ na quantidade de água utilizada na agricultura tradicional, e de aproximadamente \_\_\_**II**\_\_\_ na quantidade de dias para a semente virar hortaliça.

Assinale a alternativa que completa de forma correta as informações I e II do texto.
""", alternativas=dict(A="I: 25,0 % — II: 42,9 %", B="I: 25,0 % — II: 50,0 %", C="I: 25,0 % — II: 57,1 %",
                       D="I: 97,5 % — II: 42,9 %", E="I: 97,5 % — II: 57,1 %"), dependeFigura=False),
    9: dict(enunciado=r"""
Qualquer elemento de uma matriz **M** pode ser representado por $m_{ij}$, em que “i” representa a linha e “j”, a coluna em que esse elemento se localiza.

Dada a matriz **M**, considere que cada elemento $m_{ij}$ da matriz apresentada indica a quantidade, em quilogramas, da hortaliça $h_i$ ($h_1$ = agrião, $h_2$ = almeirão e $h_3$ = alface) produzida pela fazenda vertical $f_j$ ($f_1$, $f_2$ e $f_3$).

$$M = \begin{bmatrix} 250 & 580 & 640 \\ 160 & 110 & 80 \\ 900 & 620 & 590 \end{bmatrix}$$

Assim, cada elemento dessa matriz representa a quantidade de um tipo de hortaliça produzida em média, semanalmente, para cada fazenda.

A análise dos dados apresentados na matriz permite concluir corretamente que, em média, a produção semanal,
""", alternativas=dict(
        A=r"do total de hortaliças da fazenda $f_3$ foi maior do que a da fazenda $f_1$.",
        B=r"de alface da fazenda $f_2$ foi menor do que nas demais.",
        C=r"de almeirão da fazenda $f_1$ é o dobro da fazenda $f_3$.",
        D=r"de agrião da fazenda $f_2$ foi maior do que nas demais.",
        E=r"do total de hortaliças da fazenda $f_1$ foi maior do que a da fazenda $f_3$.",
    ), dependeFigura=False),
    10: dict(alternativas=dict(A=r"$1{,}0 \times 10^{3}$", B=r"$1{,}6 \times 10^{3}$", C=r"$1{,}9 \times 10^{4}$",
                               D=r"$2{,}1 \times 10^{4}$", E=r"$3{,}2 \times 10^{4}$")),
    11: dict(enunciado=r"""
A produção de hidrogênio requer grande quantidade de energia. Dependendo da fonte de energia utilizada no processo de produção dessa substância, o hidrogênio é classificado por cores:

| Cor | Descrição |
|---|---|
| **Verde** | é produzido pela eletrólise da água. Esse processo usa energia proveniente de fontes renováveis cuja emissão de gases estufa é baixa. |
| **Turquesa** | é produzido a partir da pirólise do principal componente do gás natural (gás metano), que produz gás hidrogênio e carbono sólido. |
| **Marrom** | é produto da gaseificação do carvão, ou seja, da reação do carvão com vapor d’água em altas temperaturas, processo que usa energia derivada de fontes de energia não renováveis. |
| **Cinza** | é obtido da reforma a vapor do gás natural, que consiste na reação do gás metano com vapor d’água. |

A figura mostra as fontes de energia e o modo como estão relacionadas à produção de hidrogênio (processos indicados por I, II, III e IV — ver figura).

Considerando o texto e a figura, o hidrogênio produzido em (I), (II), (III) e (IV) é classificado, respectivamente, pelas cores
"""),
    17: dict(enunciado=r"""
O hidrogênio é matéria-prima fundamental na produção de produtos químicos como amônia, indispensável na indústria de fertilizantes.

Na produção de amônia, temos o equilíbrio químico representado pela equação química:

$$\mathrm{N_2(g) + 3\,H_2(g) \rightleftharpoons 2\,NH_3(g)}$$

A expressão da constante de equilíbrio da produção de amônia é dada por:

$$K = \frac{[\text{PRODUTOS}]}{[\text{REAGENTES}]} = \frac{[\mathrm{NH_3}]^2}{[\mathrm{H_2}]^3 \cdot [\mathrm{N_2}]}$$

Agora, considere a equação química que representa o equilíbrio químico da reforma a vapor do gás natural:

$$\mathrm{CH_4(g) + H_2O(g) \rightleftharpoons 3\,H_2(g) + CO(g)}$$

Desse modo, assinale a alternativa que contém a expressão correta da constante de equilíbrio para a transformação que ocorre na reforma a vapor do gás natural.
""", alternativas=dict(
        A=r"$K = \dfrac{[\mathrm{CH_4}]}{[\mathrm{H_2}]}$",
        B=r"$K = \dfrac{[\mathrm{H_2O}] \cdot [\mathrm{CH_4}]}{[\mathrm{H_2}]^3}$",
        C=r"$K = \dfrac{[\mathrm{CH_4}] \cdot [\mathrm{H_2O}]}{[\mathrm{CO}] \cdot [\mathrm{H_2}]^3}$",
        D=r"$K = \dfrac{[\mathrm{CO}] \cdot [\mathrm{H_2}]^3}{[\mathrm{CH_4}] \cdot [\mathrm{H_2O}]}$",
        E=r"$K = \dfrac{[\mathrm{CO}] \cdot [\mathrm{H_2}]}{[\mathrm{CH_4}] \cdot [\mathrm{H_2O}]}$",
    ), dependeFigura=False),
    19: dict(figura=None, dependeFigura=False),
    21: dict(enunciado=r"""
Dadas as substâncias: amônia, $\mathrm{NH_3}$; trióxido de enxofre, $\mathrm{SO_3}$; água, $\mathrm{H_2O}$; metano, $\mathrm{CH_4}$ e dióxido de carbono, $\mathrm{CO_2}$.

Dados números atômicos: H = 1; C = 6; N = 7; O = 8; S = 16.

Assinale a alternativa que apresenta a molécula com geometria trigonal plana.
""", alternativas=dict(A=r"$\mathrm{SO_3}$", B=r"$\mathrm{NH_3}$", C=r"$\mathrm{H_2O}$", D=r"$\mathrm{CH_4}$", E=r"$\mathrm{CO_2}$")),
    22: dict(enunciado=r"""
Leia os quadrinhos. (Quadrinhos sem fala — ver figura: uma cobra e um passarinho sobre fios elétricos paralelos, em quatro cenas.)

<small>&lt;https://tinyurl.com/vzz73asp&gt; Acesso em: 24.11.2022. Original colorido.</small>

Podemos afirmar corretamente que,
"""),
    23: dict(enunciado=r"""
A partir da década de 1960, o uso de tecnologia revolucionou a agricultura, no Brasil e no mundo, por meio de inúmeras inovações, como:

- na mecanização, pois o uso de máquinas, desde a preparação do solo até à colheita, agiliza o trabalho;
- na utilização de diversos tipos de sensores, que fornecem detalhes da plantação, como temperatura, umidade, minerais do solo, entre outros;
- no uso de imagens aéreas, que servem para o mapeamento de campos e para o controle de maquinários;
- no uso de drones, que permite monitoramento aéreo, em tempo real, dos processos de colheita;
- nas pesquisas, que cada vez mais avançam no melhoramento genético de plantas;
- e na inovação de fertilizantes e defensivos agrícolas, que se tornam mais sustentáveis.

A partir da leitura e da análise do texto, assinale a alternativa correta.
"""),
    27: dict(enunciado=r"""
Em uma sociedade digital, dados são transmitidos em formas de dígitos binários, ou simplesmente bits (acrônimo de ***b**inary dig**its***). Cada bit é representado pelo algarismo 0 (zero) ou pelo algarismo 1 (um).

Nos circuitos eletrônicos, esses bits são transmitidos por pulsos de corrente elétrica (um) ou pela ausência dela (zero). Cada um dos caracteres é representado por uma sequência finita desses algarismos binários.

| CARACTERES | Conversão para binário |
|---|---|
| A | 01000001 |
| B | 01000010 |
| C | 01000011 |
| D | 01000100 |
| E | 01000101 |

Na tabela, estão representados alguns caracteres e sua equivalência binária. Por sua vez, o gráfico (corrente em µA × tempo em ns, com instantes $t_1$ a $t_8$ — ver figura) representa apenas um desses caracteres.

Relacionando o gráfico à tabela, podemos afirmar corretamente que o gráfico, o qual apresenta a intensidade de corrente elétrica de operação pelo tempo de transmissão do pulso, traz a informação do caráter
"""),
    30: dict(enunciado=r"""
Leia o cartum. (Cartum — ver figura. Legenda: “We rarely back up our data. We prefer not to keep a permanent record of everything that goes wrong around here.”)

<small>&lt;https://tinyurl.com/5ce57zs7&gt; Acesso em: 25.10.2022. Original colorido.</small>

Com a avalanche de dados diários, os especialistas em cibersegurança orientam que as empresas mantenham uma forte política de backup nos seus sistemas. Entretanto, a personagem do cartum diz que não o faz, pois
""", alternativas=dict(E="confia que seus dados não serão perdidos.")),
    35: dict(enunciado=r"""
No dicionário, um verbete é um texto organizado assim: primeiro vem a palavra (chamada de entrada), depois sua classe morfológica e gênero e, por fim, os diferentes sentidos da palavra.

A figura apresenta um verbete de dicionário, cuja entrada foi omitida devido a um erro de impressão:

> \_\_\_\_\_\_\_\_ *s.m.* **1** atividade profissional regular remunerada ou assalariada.

Se a entrada que corresponde a essa definição é de um substantivo masculino formado por 8 letras, então é correto afirmar que sua primeira letra é
"""),
    38: dict(enunciado=r"""
Ao trabalhar com o serviço de entregas (delivery), um aspecto avaliado é o “raio de entrega” dos pedidos, pois ele influencia a cobrança de taxas.

Suponha que uma empresa estabeleça em 5 km o seu raio máximo de atuação. Um cliente, que mora exatamente no limite dessa região, realiza seu pedido via aplicativo (app).

Ao realizar o pedido, o app pede que o cliente informe um ponto de referência para auxiliar o entregador. Esse cliente em questão, para fornecer o ponto de referência, escreveu: “Moro a exatamente 1 km da Avenida Bom Sucesso, em uma rua paralela a ela”.

Devido a um problema no app, o entregador não consegue visualizar o endereço do cliente, tendo acesso apenas ao esquema da figura (circunferência de raio 5 km centrada na Empresa e a Avenida Bom Sucesso, uma reta).

Se a distância, em linha reta, da Empresa até a Avenida Bom Sucesso é de 4 km, a quantidade de pontos em que o endereço do cliente pode estar é
""", alternativas=dict(A="1.", B="2.", C="3.", D="4.", E="5."), dependeFigura=True),
    42: dict(enunciado=r"""
A Orientação Profissional (OP) tem, dentre seus objetivos, promover a reflexão sobre possíveis carreiras para um indivíduo.

Entre os instrumentos utilizados pela OP, está a Escala de Aconselhamento Profissional (EAP) que parte do pressuposto de que as profissões são escolhidas em função das preferências das pessoas em relação a diferentes situações.

Essa escala está organizada em sete dimensões, como mostrado na tabela.

**Tabela – Estatística Descritiva das Dimensões do EAP**

| Dimensões do EAP | Mínimo | Máximo | Média | Desvio Padrão |
|---|---|---|---|---|
| Ciências Exatas | 1,00 | 5,00 | 2,58 | 1,05 |
| Artes e Comunicação | 1,00 | 4,71 | 2,64 | 0,88 |
| Ciências Biológicas e da Saúde | 1,00 | 5,00 | 2,91 | 1,13 |
| Ciências Agrárias e Ambientais | 1,00 | 5,00 | 2,91 | 1,13 |
| Atividades Burocráticas | 1,15 | 5,00 | 2,87 | 0,81 |
| Ciências Humanas e Sociais Aplicadas | 1,00 | 4,90 | 2,93 | 0,85 |
| Entretenimento | 1,00 | 4,83 | 2,42 | 0,95 |

<small>&lt;https://tinyurl.com/3t8fm473&gt; Acesso em: 05.11.2022. Adaptado.</small>

Com base nesses dados, assinale a afirmativa correta.
""", alternativas=dict(
        A="As preferências dos entrevistados, em relação à dimensão *Atividades Burocráticas*, são as mais dispersas em torno da média.",
        B="Apesar de as médias serem diferentes, as preferências dos entrevistados são mais homogêneas em relação à dimensão *Atividades Burocráticas* do que à dimensão *Artes e Comunicação*.",
        C="As preferências dos entrevistados, em relação às dimensões *Ciências Exatas* e *Ciências Biológicas e da Saúde*, têm o mesmo nível de heterogeneidade, visto que possuem a mesma amplitude.",
        D="Apesar de as médias serem diferentes, as preferências dos entrevistados são mais homogêneas em relação à dimensão *Ciências Exatas* do que à dimensão *Artes e Comunicação*.",
        E="As preferências dos entrevistados, em relação à dimensão *Ciências Biológicas e da Saúde*, são as menos dispersas em torno da média.",
    ), dependeFigura=False),
    43: dict(enunciado=r"""
Um estudante de Construção Civil da Fatec está executando um desenho técnico, para um projeto de uma fazenda vertical. Na planta baixa, apresentada na imagem, estão especificadas algumas medidas na escala 1:500 – em que 1 m na medida real corresponde a 0,2 cm na planta baixa. (Planta com ângulos retos e medidas indicadas de 10,5 cm, 24,4 cm e 11,9 cm — ver figura.)

Logo, o perímetro da construção será, em metros, igual a
""", figura="fig-q43", dependeFigura=True),
    47: dict(enunciado=r"""
Um professor criou um jogo de estratégia em que um grupo de cinco integrantes entram em uma sala temática, na qual eles devem resolver desafios para escapar do local no menor tempo possível.

Durante o jogo, na procura por pistas, o grupo formado por Amanda, Beatriz, Carol, Daniela e Eduarda encontra um teclado com o formato de uma tabela periódica simplificada (conforme figura) e, ao lado, a mensagem: “Descubra os quatro elementos químicos descritos nas pistas. A seguir, pressione as teclas correspondentes aos elementos químicos na ordem em que foram descritos. Se acertar, da sala você irá escapar”.

| Pista | |
|---|---|
| Pista 1 | Sou o elemento químico de número 1. |
| Pista 2 | Na forma de cátion bivalente, estou presente no leite, ossos e dentes. |
| Pista 3 | Sou o halogênio do segundo período. |
| Pista 4 | Sou o metal alcalino de menor raio atômico. |

Após ler atentamente as pistas, cada integrante do grupo selecionou alguns elementos para serem digitados no teclado e a ordem que foram digitados:

- Amanda: H, Ca, Cℓ, He
- Beatriz: He, Ca, Cℓ, Li
- Carol: H, Ca, F, Li
- Daniela: H, K, F, Li
- Eduarda: He, Ca, F, H

A integrante do grupo que pressionou as teclas correspondentes aos elementos das pistas, na ordem em que foram descritos, foi
""", dependeFigura=True),
    49: dict(enunciado=r"""
Mágicos podem utilizar técnicas que mexem com o imaginário e o senso lógico das pessoas.

Um exemplo disso é o truque “Dado Dinamite”. (Figura: o cartão mostrado em sequência — frente, verso, frente, verso.)

Nele, o mágico apresenta um cartão no qual o público vê um ponto no centro; ao virar o cartão e mostrar o verso, o público vê dois pontos no cartão.

Quando o mágico vira novamente esse cartão, onde o público enxergava um ponto, agora vê dois pontos e, virando novamente, o público vê, então, três pontos.

Considerando que foram usados apenas a frente e o verso de um único cartão, sem que exista nenhum outro artifício, o número mínimo de pontos que o mágico deve desenhar no cartão (frente e verso) utilizado é igual a
"""),
    50: dict(enunciado=r"""
As profissões de mágico e de matemático podem dialogar entre si. Um exemplo disso são as ordens cíclicas – sequências que se repetem – utilizadas em truques com baralhos.

Suponha que, antes de realizar um truque de adivinhação, um mágico disponha as cartas de um baralho na ordem cíclica representada na figura:

A♣ 4♥ 7♠ 10♦ K♣ 3♥ 6♠ 9♦ Q♣ 2♥ 5♠ 8♦ J♣ A♥ 4♠ 7♦ 10♣ K♥ 3♠ 6♦ 9♣ Q♥ 2♠ 5♦ ...

*Cada carta possui um símbolo (número ou letra); e um naipe (♣; ♥; ♠; ♦).*

Durante a apresentação, são convidados ao palco três espectadores. O mágico pede a um dos espectadores que separe o baralho de cartas em duas partes (corte), colocando a parte de baixo em cima da outra.

O mágico então irá distribuir 3 cartas em sequência aos espectadores convidados. Assim, ele pega a primeira carta do topo do baralho e entrega ao primeiro espectador. Em seguida, pega a próxima carta e entrega ao segundo espectador e, por fim, retira a carta seguinte e entrega ao terceiro espectador.

Ele pergunta ao primeiro espectador somente o símbolo que identifica a carta que está com ele, o qual responde que tem um **K**.

Para o segundo espectador, o mágico pergunta apenas o naipe, obtendo a informação que é ♦.

Logo, o mágico pode deduzir que o terceiro espectador está segurando a carta
""", alternativas=dict(A="3♣.", B="6♥.", C="6♣.", D="10♥.", E="10♠."), dependeFigura=False),
    52: dict(enunciado=r"""
A variação de entalpia de uma reação química pode ser calculada pela Lei de Hess. Nessa lei a variação de entalpia da reação global corresponde à soma das variações de entalpia das reações sucessivas do processo.

A pirólise do metano é dada pela equação

$$\mathrm{CH_4(g) \rightarrow C(s) + 2\,H_2(g)} \quad \Delta H = \,?$$

Para calcular a variação de entalpia da pirólise do metano, considere as reações sucessivas (I), (II) e (III) e seus respectivos valores de entalpia.

(I) $\mathrm{CH_4(g) + 2\,O_2(g) \rightarrow CO_2(g) + 2\,H_2O(\ell)}$ $\quad \Delta H = -890$ kJ/mol

(II) $\mathrm{C(s) + O_2(g) \rightarrow CO_2(g)}$ $\quad \Delta H = -393$ kJ/mol

(III) $\mathrm{H_2(g) + \tfrac{1}{2}\,O_2(g) \rightarrow H_2O(\ell)}$ $\quad \Delta H = -286$ kJ/mol

Assinale a alternativa que corresponde ao valor correto da entalpia da reação de pirólise do metano, em kJ/mol.
""", alternativas=dict(A="−75", B="+75", C="−180", D="+180", E="+215")),
}

REDACAO = dict(
    tema="Como se preparar para o mercado de trabalho diante dos avanços tecnológicos da 4ª Revolução Industrial?",
    instrucao="A partir da coletânea apresentada, elabore um texto narrativo ou um texto dissertativo-argumentativo explorando o seguinte tema:",
    figura="fig-redacao",
    coletanea=r"""
**Texto I**

A Quarta Revolução Industrial é a transição em direção a novos sistemas que foram construídos sobre a infraestrutura da revolução digital, segundo o diretor executivo do Fórum Econômico Mundial. Ele ainda afirma que “há três razões pelas quais as transformações atuais não representam uma extensão da Terceira Revolução Industrial, mas a chegada de uma diferente: a velocidade, o alcance e o impacto nos sistemas. A velocidade dos avanços atuais não tem precedentes na história e está interferindo em quase todas as indústrias de todos os países”.

Se por um lado, a Quarta Revolução Industrial pode acabar com cinco milhões de vagas de trabalho nos 15 países mais industrializados do mundo; por outro, ela tem o potencial de elevar os níveis globais de rendimento e melhorar a qualidade de vida de populações inteiras. São as mesmas populações que se beneficiaram com a chegada do mundo digital e a possibilidade de fazer transações comerciais a partir de um celular.

Obviamente, o processo de transformação só beneficiará quem for capaz de inovar e se adaptar.

<small>&lt;https://tinyurl.com/4yx24xkn&gt; Acesso em: 09.11.2022. Adaptado.</small>

**Texto II**

Cerca de 53 mil estudantes se formaram no Ensino Superior em cursos da área de Tecnologia da Informação em 2019, segundo os dados mais recentes do Inep (Instituto Nacional de Ensino Profissionalizante). Se o número se mantiver estável nos próximos anos, a Brasscom (Associação das Empresas de Tecnologia da Informação e Comunicação e de Tecnologias Digitais) estima que a oferta de profissionais deve continuar abaixo do necessário. Em 2025, por exemplo, os cerca de 50 mil formados na área ao ano no país serão menos de um quarto do necessário para ocupar pouco mais de 200 mil vagas projetadas para aquele ano.

<small>&lt;https://tinyurl.com/3vcn2pjr&gt; Acesso em: 09.11.2022. Adaptado.</small>

**Texto III** (charge — ver figura: um homem segura a placa “Perdi meu emprego para um robô”; ao lado, um robô segura a placa “Fui trocado por um modelo com alguns megabytes a mais”)

<small>&lt;https://tinyurl.com/yc45xmct&gt; Acesso em: 12.12.2022. Original colorido.</small>
""",
    orientacoes=r"""
- **Narração** – explore adequadamente os elementos desse gênero: fato(s), personagem(ns), tempo e lugar.
- **Dissertação** – selecione, organize e relacione os argumentos, fatos e opiniões para sustentar suas ideias e pontos de vista.

Ao elaborar seu texto: atribua um título; não o redija em versos; organize-o em parágrafos; empregue apenas a norma-padrão; não copie os textos da coletânea e da prova; faça um rascunho antes.
""",
)
