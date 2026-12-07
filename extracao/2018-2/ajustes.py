# Correções manuais de 2º sem 2018 (conferidas contra os recortes do PDF).
# Sem respostas: a alternativa correta vem só do gabarito oficial (Q32 e Q34 anuladas).

TOPICOS = {
    1: "Resiliência (conceito físico)", 2: "Gráficos estatísticos", 3: "Porcentagem", 4: "Primeira Revolução Industrial",
    5: "Reforma Trabalhista (2017)", 6: "Funções orgânicas", 7: "Conceito de saúde (OMS)", 8: "Charge e interpretação",
    9: "Leitura de gráficos (emprego)", 10: "Lógica proposicional (condicional)", 11: "Isometrias (reflexão)",
    12: "Sequências periódicas", 13: "MMC (escalas de trabalho)", 14: "Permutações (desarranjos)", 15: "Revolução Neolítica",
    16: "Presença árabe na Península Ibérica", 17: "Colonização espanhola", 18: "Revolução Francesa",
    19: "Governo JK (Plano de Metas)", 20: "Mudanças de estado físico", 21: "Combustão e estequiometria",
    22: "Tabela periódica (famílias)", 23: "Estrutura atômica (íons)", 24: "Concentração e notação científica",
    25: "Tempos verbais (present perfect)", 26: "Interpretação de texto", 27: "Interpretação de texto",
    28: "Interpretação de texto", 29: "Interpretação de texto", 30: "Trigonometria no plano cartesiano",
    31: "Volume de prisma", 32: "Leitura de gráficos e porcentagem", 33: "Função afim (projeção)", 34: "Probabilidade",
    35: "Gravitação universal", 36: "Velocidade média e proporção", 37: "Ventos solares", 38: "Potência e energia",
    39: "Ondas eletromagnéticas", 40: "Febre amarela e biomas", 41: "Setor terciário em São Paulo",
    42: "Mineração e meio ambiente", 43: "Bacias hidrográficas brasileiras", 44: "Guerra Fria (ordem bipolar)",
    45: "Sustentabilidade", 46: "Ecologia (agroflorestas)", 47: "Nomenclatura binomial", 48: "Membrana plasmática",
    49: "Classificação dos seres vivos", 50: "Variação linguística", 51: "Figuras de linguagem (metáfora)",
    52: "Charge e intertextualidade", 53: "Reescrita e norma culta", 54: "Modernismo (Drummond)",
}

FIGURAS = {
    "fig-q02": None, "fig-q06": None, "fig-q10": None, "fig-q20": None, "fig-q34": None, "fig-q35": None,
    "fig-q38": None,                                   # caixas/partes de figura: usa-se o recorte original
    "fig-apoio-30-31": (13, 30, 270, 570, 472),        # figuras 1 e 2 + coordenadas
    "fig-apoio-32-33": (14, 30, 40, 570, 445),         # gráficos
}
OK_FIGURAS = ["fig-q08", "fig-q09", "fig-q43", "fig-q49", "fig-q52"]
OK = [8, 9, 43, 49, 52]
OK_APOIOS = []

APOIOS = {
    "22-24": dict(texto=r"""
Barcarena, no nordeste do Pará, é uma cidade da Amazônia marcada por desastres ambientais. Há semanas, depois de fortes chuvas, houve um vazamento de rejeitos em uma das empresas do polo industrial, o que contaminou rios da região. No município de Barcarena já houve outros registros de crimes ambientais de contaminação. Em 2004, a Universidade Federal do Pará (UFPA) realizou uma pesquisa que concluiu que a água consumida pela população, em 26 localidades, estava contaminada por íons de metais pesados tais como $\mathrm{Pb^{2+}}$, $\mathrm{Cd^{2+}}$ e $\mathrm{Hg^{2+}}$, descartados pelas indústrias. Amostras de água de Vila Nova, Burajuba e do Distrito Industrial apresentaram concentração de chumbo 12 vezes maior que o máximo permitido por uma resolução de 2011 do Ministério da Saúde.

<small>&lt;https://tinyurl.com/ydhahee2&gt; Acesso em: 06.03.2018. Adaptado.</small>

**Tabela de padrão de potabilidade para algumas substâncias químicas que representam risco à saúde**

| Parâmetro | Número Atômico (Z) | Valor máximo permitido (mg/L) |
|---|---|---|
| Arsênio | 33 | 0,010 |
| Bário | 56 | 0,7 |
| Cádmio | 48 | 0,005 |
| Chumbo | 82 | 0,01 |
| Mercúrio | 80 | 0,001 |

<small>&lt;https://tinyurl.com/zmxg7b9&gt; Acesso em: 06.03.2018. Adaptado.</small>
"""),
    "30-31": dict(figura="fig-apoio-30-31", texto=r"""
Utilizando um software de desenho 3D, um tecnólogo em Mecânica elaborou o projeto de uma peça de acordo com os seguintes procedimentos:

**(1º)** no plano cartesiano, desenhou o polígono CDEFGHIJKLMN, conforme figura 1, adotando como unidade de cada eixo coordenado 1 cm.

**(2º)** tendo esse polígono como base, construiu um prisma reto conforme a figura 2.

**Coordenadas dos pontos:** C (0, 0); D (0, 12); E (6, 12); F (6, 16); G (14, 16); H (14, 12); I (20, 12); J (20, 0); K (15, 0); L (15, 5); M (5, 5); N (5, 0)
"""),
    "32-33": dict(figura="fig-apoio-32-33", texto=r"""
(Três gráficos — ver figura.)

**Participação por tipo de produto farmacêutico nas exportações brasileiras (em porcentagem)**

| Ano | Medicamento de referência | Genérico | Similar |
|---|---|---|---|
| 2010 | 46 | 12 | 42 |
| 2011 | 43 | 14 | 43 |
| 2012 | 42 | 12 | 45 |
| 2013 | 41 | 12 | 47 |
| 2014 | 40 | 13 | 48 |

**Faturamento nas exportações brasileiras de produtos farmacêuticos (em bilhões de reais)**: 2010: 27,71; 2011: 30,16; 2012: 32,73; 2013: 36,42; 2014: 40,35.

**Doses comercializadas nas exportações brasileiras de produtos farmacêuticos (em bilhões de unidades)**: 2010: 76,30; 2011: 88,04; 2012: 98,50; 2013: 111,11; 2014: 121,83.

<small>&lt;https://tinyurl.com/yaevl4u9&gt; Acesso em: 25.02.2018. Adaptado.</small>
"""),
    "35-39": dict(texto=r"""
“**O espaço, a fronteira final...**”

<small>(Cap. James T. Kirk - USS Enterprise, 1966)</small>

Em 2017, a missão Voyager sagrou-se como a mais longeva missão ainda em operação. Quando foram lançadas as espaçonaves Voyager 1 e Voyager 2, respectivamente em 5 de setembro e 20 de agosto de 1977, tinham o objetivo de explorar os limites do sistema solar.

A Voyager 1, uma espaçonave relativamente leve, com massa aproximada de 700 kg, foi lançada no momento em que os quatro planetas gasosos do sistema Solar estavam alinhados, fato que ocorre a cada 175 anos. Esse fato foi importante para que a missão fosse bem-sucedida, uma vez que a intenção era utilizar o campo gravitacional desses planetas para “estilingar” (impulsionar) a trajetória da viagem.

Cada nave continha em seu interior um disco de 12 polegadas feito de cobre e revestido de ouro. Os discos contêm dados selecionados com o intuito de mostrar a diversidade da vida no planeta Terra. Um grupo de pesquisadores liderados pelo astrônomo Carl Sagan (1934–1996) selecionou 117 imagens, variados sons da Natureza, músicas e saudações de diferentes culturas em 54 idiomas.

Em 2017, a Voyager 1 encontrava-se a aproximadamente 21 bilhões de quilômetros de distância da Terra, cerca de 140 UA (unidades astronômicas), ou seja, 140 vezes a distância média da Terra ao Sol. Em sua trajetória, contribuiu com muitas descobertas e diversos estudos, desde vulcões ativos fora da Terra até o estudo dos raios cósmicos e dos ventos solares (partículas carregadas emitidas ao espaço oriundas de explosões solares). Junto com a Voyager 2, descobriu que o campo magnético interestelar provoca uma assimetria na bolha formada pelo vento solar (a heliosfera).

A NASA estima que as baterias de Plutônio, destinadas a manter um sistema de aproximadamente 300 watts em funcionamento, devam durar ainda mais 10 anos. Esse tempo será precioso para a coleta de mais dados transmitidos pelas espaçonaves, dados esses que são recebidos após 12 a 14 horas da emissão do sinal à recepção deste na Terra.

Em homenagem aos 40 anos da missão, a NASA divulgou diversas informações, imagens, dados e curiosidades em sua página na internet: http://voyager.jpl.nasa.gov.
"""),
}

SUBST = {
    2: dict(enunciado=r"""
Assinale a alternativa que apresenta o gráfico que melhor pode representar os dados obtidos pelo questionário aplicado no estudo da FGV. (Os cinco gráficos “Grau de Resiliência”, com as categorias Baixo, Moderado e Elevado, estão na imagem original.)
""", alternativas=dict(A="Gráfico (A) — ver imagem.", B="Gráfico (B) — ver imagem.", C="Gráfico (C) — ver imagem.",
                       D="Gráfico (D) — ver imagem.", E="Gráfico (E) — ver imagem."),
        figura=None, dependeFigura=True, podeEmbaralhar=False,
        revisao=["Alternativas são gráficos (diagramas na imagem original), por isso não se embaralham."]),
    6: dict(enunciado=r"""
A capacidade de resiliência dos indivíduos está diretamente ligada ao controle e à administração das emoções. Em diversas situações cotidianas, o organismo produz moléculas capazes de influenciar as emoções e o comportamento humano.

Observe as fórmulas estruturais de algumas dessas moléculas (ver imagem original):

- **Dopamina:** produz sensação de satisfação e prazer.
- **Adrenalina:** liberada na reação de luta e fuga.
- **Serotonina:** regula o humor, o sono e a atividade sexual.
- **Noradrenalina:** responsável pelo comportamento diante de situação de risco.

As funções orgânicas comuns às moléculas ilustradas são
""", figura=None, dependeFigura=True),
    10: dict(enunciado=r"""
Um grupo de quatro amigos — Ana, Beto, Caio e Denise — deseja participar do vestibular da FATEC optando por cursos distintos. Considere verdadeiras as proposições:

I. Caso Ana se inscreva em Soldagem, então Beto se inscreverá para Eventos.

II. Se Denise fizer a inscrição para Polímeros, então Caio se inscreverá em Cosméticos.

III. Ana fará sua inscrição em Soldagem ou Denise em Polímeros.

Segue-se, necessariamente, que
""", figura=None, dependeFigura=False),
    11: dict(enunciado=r"""
Isometrias são transformações de uma figura em outra nas quais a forma, as medidas lineares e os ângulos são preservados. A reflexão em relação a um ponto é uma isometria.

A figura apresenta a letra **P** e o centro de reflexão, representado pelo ponto **C**.

Observando a letra apresentada e o centro de reflexão, a imagem obtida, após a reflexão, é
""", alternativas=dict(A="Imagem (A) — ver figura.", B="Imagem (B) — ver figura.", C="Imagem (C) — ver figura.",
                       D="Imagem (D) — ver figura.", E="Imagem (E) — ver figura."),
        dependeFigura=True, podeEmbaralhar=False,
        revisao=["Alternativas são desenhos de letras (tamanho/forma importam): aparecem só na imagem original."]),
    12: dict(enunciado=r"""
Ansioso para o início da prova do vestibular, um candidato, tentando se acalmar, escreveu a palavra **FATEC** 10 000 vezes. Colocou as letras da palavra FATEC em linha reta e enumerou a posição delas, conforme a tabela:

| F | A | T | E | C | F | A | T | E | C | F | A | T | E | C | ... |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | ... |

Assim sendo, a letra que ocupa a posição de número 2 018 é
""", alternativas=dict(A="F.", B="A.", C="T.", D="E.", E="C."), dependeFigura=False),
    13: dict(enunciado=r"""
Uma empresa decide contratar três funcionários, cada qual com uma jornada de trabalho distinta.

I. O primeiro deles deve seguir uma escala de trabalho **12 × 36** — a cada **12 horas** consecutivas de trabalho, o funcionário tem direito a **36 horas** consecutivas de descanso.

II. O segundo, por sua vez, se enquadrará em uma escala de trabalho **18 × 36** — a cada **18 horas** consecutivas de trabalho, o funcionário tem direito a **36 horas** consecutivas de descanso.

III. O terceiro, e último, estará subordinado a uma escala de trabalho **24 × 48** — a cada **24 horas** consecutivas de trabalho, o funcionário tem direito a **48 horas** consecutivas de descanso.

Supondo que os três comecem a trabalhar ao mesmo tempo e no mesmo dia, bem como cumpram a jornada estabelecida, respeitando inclusive as horas de descanso, eles irão iniciar o trabalho juntos novamente depois de
""", dependeFigura=False),
    14: dict(enunciado=r"""
Ao ser contratado para trabalhar em uma empresa, o Sr. Cavalcante precisa criar uma senha de acesso. Contudo, devido a normas de segurança implementadas, a senha deve conter pelo menos quatro caracteres distintos: uma letra maiúscula, uma letra minúscula, um caractere não alfanumérico e um algarismo.

Para os seus primeiros dias de trabalho, o sistema gerou, aleatoriamente, a senha **# F a 1**

Sem tempo de repensar uma senha, o Sr. Cavalcante decidiu que obrigatoriamente

- utilizaria apenas os caracteres: #, F, a, 1; e
- que nenhum desses caracteres, em sua nova senha, deveria ocupar a mesma posição da senha gerada pelo sistema.

Nessas condições, o número total de senhas distintas que o Sr. Cavalcante poderá criar é
"""),
    20: dict(enunciado=r"""
Leia o trecho do soneto “Como eu te amo”, de Gonçalves Dias, para responder a questão.

> Como se ama o silêncio, a luz, o aroma, **(1)**
> O orvalho numa flor, nos céus a estrela, **(2)**
> No largo mar a sombra de uma vela, **(3)**
> Que lá na extrema do horizonte assoma; **(4)**
>
> Como se ama o clarão da branca lua, **(5)**
> Da noite na mudez os sons da flauta, **(6)**
> As canções saudosíssimas do nauta, **(7)**
> Quando em mole vaivém a nau flutua. **(8)**

<small>&lt;https://tinyurl.com/y6uoquu5&gt; Acesso em: 17.03.2018. Adaptado.</small>

A condensação, passagem de uma substância do estado gasoso para o estado líquido, pode ocorrer quando vapores de um material entram em contato com uma superfície fria.

O verso que cita um fenômeno resultante da condensação do vapor de água é o
""", figura=None, dependeFigura=False),
    21: dict(enunciado=r"""
Considere uma vela composta de um hidrocarboneto (fórmula molecular $\mathrm{C_{22}H_{46}}$) cuja combustão completa libera apenas gás carbônico e água.

Pode-se concluir corretamente que, na combustão completa de 1 mol desse hidrocarboneto, as quantidades de matéria, de $\mathrm{CO_2}$ e de $\mathrm{H_2O}$ produzidas são, em mol, respectivamente, iguais a
"""),
    23: dict(enunciado=r"""
Os íons cádmio, ${}^{112}_{\;48}\mathrm{Cd}^{2+}$, presentes na água contaminada apresentam
"""),
    24: dict(enunciado=r"""
No atendimento a um morador de Vila Nova, o médico calculou a quantidade de chumbo ingerida pelo paciente que havia bebido 500 mL da água contaminada na cidade.

Assinale a alternativa que apresenta a massa total de chumbo ingerida pelo paciente, em miligramas.
""", alternativas=dict(A=r"$1 \times 10^{-3}$", B=r"$5 \times 10^{-3}$", C=r"$3 \times 10^{-2}$", D=r"$6 \times 10^{-2}$", E=r"$9 \times 10^{-2}$")),
    30: dict(enunciado=r"""
Nessas condições, o cosseno do ângulo $C\hat{D}N$ é, aproximadamente, igual a
"""),
    34: dict(enunciado=r"""
Considere os dados divulgados pelo Ministério do Turismo do Brasil em relação à demanda turística internacional em 2016.

| Motivo da viagem | Frequência relativa |
|---|---|
| Lazer | 57% |
| Visita a amigos e parentes | 21% |
| Negócios, eventos e convenções | 19% |
| Outros motivos | 3% |

| Nível de satisfação com a viagem | Frequência relativa |
|---|---|
| Superou as expectativas | 46% |
| Atendeu plenamente as expectativas | 45% |
| Atendeu em parte as expectativas | 8% |
| Não atendeu as expectativas | 1% |

<small>Fonte dos dados: &lt;https://tinyurl.com/ycsskm72&gt; Acesso em: 17.02.2018. Adaptado.</small>

A probabilidade de que um turista estrangeiro de 2016, escolhido ao acaso, tenha viajado ao Brasil por “outros motivos” ou que tenha avaliado o seu nível de satisfação com a viagem na categoria “não atendeu as expectativas”, admitindo que esses eventos sejam independentes, é

Lembre-se de que:

- sendo A e B eventos de um espaço amostral, então $p(A \cup B) = p(A) + p(B) - p(A \cap B)$.
- se os eventos A e B são independentes, então $p(A \cup B) = p(A) \cdot p(B)$.
""", alternativas=dict(A="1,00%.", B="2,56%.", C="3,45%", D="3,97%.", E="4,00%."), figura=None, dependeFigura=False,
        revisao=["O 2º lembrete do original traz “p(A ∪ B) = p(A)·p(B)” (deveria ser ∩); transcrito como está. Questão anulada."]),
    35: dict(enunciado=r"""
Em março de 1979, a Voyager 1 finalmente chegou ao primeiro planeta a ser estudado: Júpiter.

É correto afirmar que a força gravitacional sofrida pela Voyager 1 no instante em que a espaçonave passava a uma distânica de $3{,}5 \times 10^{5}$ km do centro de Júpiter é, em newtons, igual a

Adote: $G \simeq 7 \times 10^{-11}\ \mathrm{N \cdot m^2/kg^2}$; $M_{\text{Júpiter}} = 2{,}0 \times 10^{27}$ kg (Massa de Júpiter). Considere: $F = G\,\dfrac{m \cdot M}{d^2}$
""", alternativas=dict(A="800 000.", B="80 000.", C="800.", D="80.", E="8."), figura=None, dependeFigura=False),
    38: dict(enunciado=r"""
Considerando um fornecimento constante de energia até o seu total esgotamento, podemos estimar, de acordo com o texto, que a energia dissipada pela bateria da Voyager 1 nos próximos 10 anos será de, em joules, aproximadamente:

Considere: 1 ano = 365 dias; $P = \dfrac{\Delta E}{\Delta t}$
""", alternativas=dict(A=r"$9{,}5 \times 10^{10}$", B=r"$4{,}0 \times 10^{9}$", C=r"$9{,}5 \times 10^{8}$",
                       D=r"$4{,}0 \times 10^{7}$", E=r"$9{,}5 \times 10^{6}$"), figura=None, dependeFigura=False),
    41: dict(enunciado=r"""
O estado de São Paulo contribui com aproximadamente 30% para o Produto Interno Bruto (PIB) do Brasil. O setor terciário da economia é responsável por cerca de 70% do PIB paulista.

No estado de São Paulo, esse setor se caracteriza por
"""),
    43: dict(enunciado=r"""
Leia o texto e considere a figura (mapa das bacias hidrográficas brasileiras).

Um tecnólogo em Meio Ambiente e Recursos Hídricos precisa fazer um relatório sobre o estado de preservação das nascentes dos rios São Francisco, Tocantins e Paraguai, devendo, para tanto, vistoriá-las nessa ordem.

É correto afirmar que, para vistoriar essas nascentes, o tecnólogo em questão visitará, na ordem estabelecida, os estados de
""", alternativas=dict(
        A="Rio São Francisco: Minas Gerais — Rio Tocantins: Goiás — Rio Paraguai: Mato Grosso",
        B="Rio São Francisco: Minas Gerais — Rio Tocantins: Mato Grosso — Rio Paraguai: Goiás",
        C="Rio São Francisco: Goiás — Rio Tocantins: Mato Grosso — Rio Paraguai: Minas Gerais",
        D="Rio São Francisco: Goiás — Rio Tocantins: Minas Gerais — Rio Paraguai: Mato Grosso",
        E="Rio São Francisco: Mato Grosso — Rio Tocantins: Goiás — Rio Paraguai: Minas Gerais")),
    48: dict(enunciado=r"""
As membranas celulares são estruturas lipoproteicas cujos lipídios possuem duas extremidades. Esses lipídios das membranas possuem apenas uma extremidade com afinidade química com a água.

Sabendo disso, em 1925, os cientistas Evert Gorter e François Grendel extraíram hemácias de vários mamíferos, seguindo um procedimento similar ao da tabela.

| Etapa | Controle | Experimental |
|---|---|---|
| Coletas de material | Hemácias extraídas (volume: ***V***) | Hemácias extraídas (volume: ***V***) |
| Tratamentos | Nada realizado | Lipídios extraídos das hemácias |
| Testes | Deposição das hemácias na superfície da água | Deposição dos lipídios extraídos na superfície da água |
| Resultados | Área ocupada pelas hemácias na superfície da água (área: ***A***) | Área ocupada pelos lipídios na superfície da água (área: ***2A***) |

Assinale a alternativa cuja conclusão seja válida para os resultados apresentados e para a teoria referente a eles.
""", dependeFigura=False),
    49: dict(enunciado=r"""
Os numerosos sistemas de classificação dos seres vivos estruturam o pensamento biológico de cada época. O sistema de cinco reinos, por exemplo, foi proposto por Robert Whittaker em 1969. No entanto, esse sistema tem se mostrado incoerente, especialmente nas últimas décadas, cedendo cada vez mais espaço às propostas derivadas dos trabalhos de Carl Woese, feitas a partir da década de 1990.

Ambos os sistemas se encontram representados simplificadamente nas figuras (**Representação do sistema de Whittaker** e **Representação do sistema de Woese** — ver imagem original).

Comparando as figuras apresentadas, pode-se afirmar corretamente que o sistema de cinco reinos é artificial, dado que
"""),
    54: dict(enunciado=r"""
Leia um trecho do poema *A Flor e a Náusea*.

(Trecho do poema — ver imagem original da questão.)

<small>ANDRADE, C. D. *Antologia Poética*. Rio de Janeiro. José Olympio, 1978.</small>

A partir da leitura do trecho de *A Flor e a Náusea*, poema do modernista Carlos Drummond de Andrade, assinale a alternativa em que o conceito é adequado à temática apresentada nos versos.
""", dependeFigura=True, revisao=["Poema longo não transcrito: aparece na imagem original."]),
}

REDACAO = dict(
    tema="O jeitinho brasileiro é uma forma de resiliência ou falta de honestidade?",
    instrucao="A partir dessa coletânea, elabore um texto narrativo ou um texto dissertativo-argumentativo explorando o seguinte tema:",
    figura=None,
    coletanea=r"""
**Texto 1**

Inicialmente, nos anos 1960 e 1970, a resiliência esteve associada à definição dada pela Física. No final dos anos 1980, vemos que o termo já estava se ampliando [....] e passava a se apresentar como a capacidade de ser flexível diante da adversidade. Nas últimas décadas, resiliência vem sendo apresentada como uma capacidade de ser flexível ao atribuir novos significados aos fatos e que pode ser desenvolvida em todo ser humano.

<small>&lt;https://tinyurl.com/y8gkfxqe&gt; Acesso em: 09.03.2018. Adaptado.</small>

**Texto 2**

[...] o jeitinho (brasileiro) é sempre uma forma “especial” de se resolver algum problema ou situação difícil ou proibida; ou uma solução criativa para alguma emergência, seja sob a forma de conciliação, esperteza ou habilidade. Portanto, para que uma determinada situação seja considerada jeito, necessita-se de um acontecimento imprevisto e adverso aos objetivos do indivíduo. Para resolvê-la, é necessária uma maneira especial, isto é, eficiente e rápida, para tratar do “problema”.

<small>BARBOSA, L. *O jeitinho brasileiro: a arte de ser mais igual que os outros*. Rio de Janeiro. Editora Campus, 1992.</small>

**Texto 3**

Não declarar Imposto de Renda, falsificar carteirinha de estudante ou, simplesmente, furar uma fila. A maior parte da população não considera essas atitudes erradas e as encara como parte do cotidiano. [....] Mas esses atos, conhecidos como o famoso “jeitinho brasileiro”, podem ser mais graves do que parecem e configuram, até mesmo, ato de corrupção.

O coordenador em Goiás da campanha do Ministério Público “O que você tem a ver com a corrupção” observa que essas atitudes já foram banalizadas e enraizadas culturalmente. Por isso, a campanha visa mostrar à população que esses pequenos atos, tidos como normais, também são desvios de conduta e devem ser repensados. “O Brasil ainda não sedimentou os princípios básicos da honestidade e o conceito de ética varia. É preciso conscientizar as pessoas de que tudo começa com os pequenos atos e uma coisa leva a outra”, acredita.

<small>&lt;https://tinyurl.com/ycmrougx&gt; Acesso em: 10.04.2018. Adaptado.</small>
""",
    orientacoes=r"""
- **Narração** – explore adequadamente os elementos desse gênero: fato(s), personagem(ns), tempo e lugar.
- **Dissertação** – selecione, organize e relacione os argumentos, fatos e opiniões para sustentar suas ideias e pontos de vista.

Ao elaborar seu texto: atribua um título; não o redija em versos; organize-o em parágrafos; empregue apenas a norma-padrão; não copie os textos da coletânea e da prova; faça um rascunho antes.
""",
)
