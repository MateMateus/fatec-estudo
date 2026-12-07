# Correções manuais de 1º sem 2018 (conferidas contra os recortes do PDF).
# Sem respostas: a alternativa correta vem só do gabarito oficial.

TOPICOS = {
    1: "Interpretação de texto", 2: "Tirinha e ironia", 3: "Média e porcentagem", 4: "Média e porcentagem",
    5: "Leitura de gráficos (juventude e trabalho)", 6: "Funções orgânicas", 7: "Sociedade de massas",
    8: "Relações ecológicas", 9: "Conversão de unidades de energia", 10: "Raciocínio lógico (balança)",
    11: "Áreas de quadrados", 12: "Raciocínio lógico (tabela de produtos)", 13: "Análise combinatória",
    14: "Princípio da casa dos pombos", 15: "Era Napoleônica", 16: "Grécia Antiga (religião e arte)",
    17: "Reforma Protestante", 18: "Nazismo e crise de 1929", 19: "Inconfidência Mineira",
    20: "Separação de misturas", 21: "Funções inorgânicas (sais)", 22: "Número de oxidação",
    23: "Propriedades dos compostos orgânicos", 24: "Entalpia de formação", 25: "Interpretação de texto",
    26: "Interpretação de texto", 27: "Interpretação de texto", 28: "Interpretação de texto",
    29: "Formação de palavras (prefixos)", 30: "Probabilidade e gráficos", 31: "Porcentagem (sistemas)",
    32: "Semelhança e volume de pirâmides", 33: "Área lateral de pirâmide", 34: "Área total de pirâmide",
    35: "Cinemática (velocidade média)", 36: "Óptica (lentes e vergência)", 37: "Indução eletromagnética",
    38: "Termodinâmica (transformações gasosas)", 39: "Análise dimensional (eletromagnetismo)",
    40: "Biomas brasileiros (Cerrado)", 41: "Expansão agrícola", 42: "Projeções cartográficas",
    43: "Acordo de Paris e geopolítica", 44: "Povo curdo", 45: "Paleontologia e petróleo",
    46: "Ciclos de vida (meiose)", 47: "Transcrição (DNA e RNA)", 48: "Grupos sanguíneos (sistema ABO)",
    49: "Botânica (anéis de crescimento)", 50: "Interpretação de texto", 51: "Machado de Assis",
    52: "Figuras de linguagem (sinestesia)", 53: "Machado de Assis", 54: "Correlação de tempos verbais",
}

FIGURAS = {
    "fig-q05": None, "fig-q10": None, "fig-q11": None, "fig-q24": None,   # usa-se o recorte original
}
OK_FIGURAS = ["fig-q02", "fig-q06", "fig-q30", "fig-q38", "fig-q42", "fig-q49",
              "fig-apoio-32-34", "fig-apoio-35-37", "fig-apoio-40-41"]
OK = [5, 10, 11, 42, 49]
OK_APOIOS = ["32-34", "40-41"]

APOIOS = {
    "03-04": dict(texto=r"""
**A desigualdade no mundo**

Neste momento, o 1% mais rico da população mundial possui a mesma riqueza\* que os outros 99% possuem conjuntamente. As oito pessoas mais ricas do mundo possuem a mesma riqueza que a metade mais pobre da população do planeta.

Após décadas de trabalho – e de notáveis avanços – no combate à pobreza, tivemos um aprendizado valioso: não é possível erradicar a pobreza no mundo sem reduzir drasticamente os níveis de desigualdade.

<small>&lt;https://tinyurl.com/y8bbbchy&gt; Acesso em: 31.10.2017. Adaptado.</small>

\*Riqueza é a soma dos valores de bens materiais, como imóveis ou propriedades, e de bens financeiros, como aplicações ou ações.

**Adote:**

- Total da riqueza mundial: 250 trilhões de dólares;
- Total da riqueza concentrada pelas oito pessoas mais ricas do mundo: 428,4 bilhões de dólares;
- Total da população mundial: 7,2 bilhões de habitantes.
"""),
    "20-22": dict(texto=r"""
Estima-se que cerca de um bilhão de pessoas sofram com a falta de água potável no mundo. Para tentar combater esse tipo de problema, uma empresa desenvolveu um purificador de água distribuído na forma de um sachê que é capaz de transformar dez litros de água contaminada em dez litros de água potável. Os principais componentes do sachê são sulfato de ferro (III) e hipoclorito de cálcio.

Para purificar a água, o conteúdo do sachê deve ser despejado em um recipiente com dez litros de água não potável. Depois é preciso mexer a mistura por cinco minutos, para ocorrer a união dos íons cálcio ($\mathrm{Ca^{2+}}$) e dos íons sulfato ($\mathrm{SO_4^{2-}}$), produzindo sulfato de cálcio, que vai ao fundo do recipiente juntamente com a sujeira. Em seguida, a água deve ser passada por um filtro, que pode ser até mesmo uma camiseta de algodão limpa. Para finalizar, deve-se esperar por 20 minutos para que ocorra a ação bactericida dos íons hipoclorito, $\mathrm{C\ell O^{1-}}$.

Assim, em pouco tempo, uma água barrenta ou contaminada se transforma em água limpa para o consumo.

<small>&lt;http://tinyurl.com/y7gdw9qx&gt; Acesso em: 13.11.2017. Adaptado.</small>
"""),
    "23-24": dict(texto=r"""
**De onde vem o cheiro de carro novo?**

De acordo com o gerente de uma montadora de veículos, o cheiro é composto por uma combinação de vários tipos de substâncias químicas usadas na fabricação do veículo, incluindo solventes, plásticos, colas, tecidos e borracha. Porém, muitas delas são altamente tóxicas, porque contêm Compostos Orgânicos Voláteis (COVs) em sua composição, como benzeno, tolueno e formol, que podem ser letais dependendo da quantidade. Eles acabam escapando e impregnando o ar, porque não requerem altas temperaturas para evaporarem.

<small>&lt;http://tinyurl.com/y8ucob6c&gt; Acesso em: 13.11.2017. Adaptado.</small>
"""),
    "25-29": dict(texto=r"""
**Technology brought us fake news — and it will help us kill it**

“Fake news” - websites disseminating news stories that are false but are believed to be true – was a major feature of the U.S. election season. Some observers believe that it determined the outcome of the election, although there is no way to definitively ascertain its effect on voting.

Fake news is news that affects the digital universe profoundly. Fake news grew because of the ease of creating and disseminating websites and stories that look and read as credible as real news sites (at least to many people). It is disseminated on social media platforms just because dissemination of information without vetting has always been a feature of those platforms. This was designed to facilitate communication - no one removes a negative comment about a restaurant on Facebook.

On the positive side, this means that everyone’s opinion can be disseminated. The awareness of fake news, though, reveals a downside – or perhaps a loophole – of the freedom to post. And fake news may beget fake news. Facebook is not the only media company to be an inadvertent host for fake news, but it is by far the largest, with roughly 2 billion users each month.

Forbes indicates that the fallout from fake news during the election cycle may cause advertisers to pull back from Facebook, as it is less “brand safe” than formerly. If unchecked, fake news could impact the perceived credibility of online sites where fake news runs. Since the election, Facebook has announced plans to refine and increase automated detection of fake news and to make reporting of suspected stories easier for Facebook users. It has also indicated that the current ad system will be changed, to interfere with fake news sites receiving revenue from Facebook.

<small>&lt;https://tinyurl.com/y8jfq2t4&gt; Acesso em: 07.11.2017. Adaptado.</small>

**Glossário:** *beget*: gerar, criar, produzir; *fallout*: efeitos negativos.
"""),
    "35-37": dict(texto=r"""
Os dispositivos eletrônicos colocados em vias públicas, conhecidos como Radares Fixos (ou “pardais”), funcionam por meio de um conjunto de sensores dispostos no chão dessas vias. Os laços detectores (conjunto de dois sensores eletromagnéticos) são colocados em cada faixa de rolamento.

Uma vez que motocicletas e automóveis possuem materiais ferromagnéticos, ao passarem pelos sensores, os sinais afetados são processados e determinadas duas velocidades. Uma entre o primeiro e o segundo sensor (1º laço); e a outra entre o segundo e o terceiro sensor (2º laço), conforme a figura.

Essas duas velocidades medidas são validadas e correlacionadas com as velocidades a serem consideradas ($V_C$), conforme apresentado na tabela parcial de valores referenciais de velocidade para infrações (art. 218 do Código de Trânsito Brasileiro – CTB). Caso essas velocidades verificadas no 1º e no 2º laço sejam iguais, esse valor é denominado *velocidade medida* ($V_M$), e ele é relacionado à *velocidade considerada* ($V_C$).

A câmera fotográfica é acionada para registrar a imagem da placa do veículo a ser multado apenas nas situações em que esse esteja trafegando acima do limite máximo permitido para aquele local e faixa de rolamento, considerando os valores de $V_C$.

**Tabela Parcial de Velocidades Referenciais** (Art. 218 CTB)

| $V_M$ (km/h) | $V_C$ (km/h) |
|---|---|
| 90 | 83 |
| 81 | 74 |
| 72 | 65 |
| 63 | 56 |
| 54 | 47 |
| 45 | 38 |
"""),
}

SUBST = {
    2: dict(enunciado=r"""
Leia a tirinha que mostra o diálogo do personagem Dilbert (de óculos, sentado ao computador) com o seu chefe.

(Tirinha em inglês — ver figura. Chefe: “I signed you up for a class to try and get rid of that thing you have.” Dilbert: “What thing?” Chefe: “The thing, you know. The thing that makes you the way you are.” Dilbert: “My personality?” Chefe: “Exactly. But we call it communication skills because it sounds less rude.”)

<small>&lt;https://tinyurl.com/y95p2e6a&gt; Acesso em: 07.11.2017. Adaptado.</small>

Na última quadrícula, o chefe menciona “habilidades de comunicação” (*communication skills*) com a intenção de
"""),
    5: dict(enunciado=r"""
Recentemente têm sido observadas grandes transformações no panorama da educação e do mercado de trabalho, afetando principalmente os jovens. Considere os gráficos (ver imagem original):

- **Gráfico 1** – Renda média dos adultos e taxa de atividade dos jovens – Brasil (1992–2012)
- **Gráfico 2** – Distribuição de jovens (15 a 24 anos) por situações de atividade e estudo – Brasil (1992–2012)

<small>&lt;https://tinyurl.com/y9pl9z2j&gt; Acesso em 06.11.2017. Adaptado.</small>

<small>PEA: População Economicamente Ativa; Estuda e PEA: jovens que estudam e trabalham; Só PEA: jovens que só trabalham; Nem-nem: jovens que não estudam nem trabalham. \* não foi realizada a PNAD; os números foram obtidos a partir de média simples dos valores entre os anos anterior e posterior.</small>

A partir da leitura dos gráficos, é possível concluir que
""", figura=None, dependeFigura=True),
    6: dict(enunciado=r"""
Nos últimos anos, a leitura biométrica – criação e identificação de códigos com base em padrões individuais como, por exemplo, as impressões digitais – tem atraído o interesse de empresas que buscam, por meio dessa tecnologia, realizar o controle de entrada e saída de funcionários.

As impressões digitais são desenhos que se formam quando as papilas, presentes nas pontas dos dedos, tocam uma superfície lisa. Nesse contato, ocorre depósito de vestígios papilares visíveis ou ocultos. Os vestígios visíveis podem ser observados se a mão que os contém estiver suja de tinta ou de sangue. Já os ocultos resultam dos vestígios de suor que os dedos deixam em um determinado local.

Há vários reagentes que podem ser usados para tornar visíveis vestígios papilares ocultos. Uma substância bastante utilizada nesse caso é a ninidrina, que reage com um dos componentes do suor formando um produto colorido.

<small>&lt;http://tinyurl.com/y99dvkto&gt; Acesso em: 13.11.2017. Adaptado.</small>

A equação química simplificada que representa a reação que ocorre entre a ninidrina e uma das moléculas presentes no suor (apresentada na equação como composto X) é (ver figura: 2 ninidrina + composto X, de fórmula $\mathrm{R{-}CH(NH_2){-}COOH}$ → produto cor púrpura)

O composto X que reage com a ninidrina apresenta as funções orgânicas
""", revisao=["Fórmula do composto X lida da figura (R–CH(NH₂)–COOH); conferir com “ver original”."]),
    9: dict(enunciado=r"""
No relatório comparativo 2003–2014 do Sistema de Informações da Mobilidade Urbana, da ANTP (Associação Nacional de Transportes Públicos), foi levantado que milhões de pessoas utilizam o transporte coletivo (ônibus municipal, metrô e trem) para deslocamento ao trabalho. No ano de 2014, esse tipo de transporte foi responsável pelo consumo de aproximadamente 3,3 Gtep contra 10,3 Gtep do transporte individual (automóveis e motos).

<small>Fonte dos dados: http://files.antp.org.br/2016/9/3/sistemasinformacao-mobilidade--comparativo-2003_2014.pdf. Acesso em: 10.11.2017.</small>

É correto afirmar que a diferença entre a energia consumida pelo transporte coletivo e o transporte individual, em 2014, em GWh, foi, aproximadamente, de

Considere: **tep** = **t**onelada **e**quivalente de **p**etróleo; 1 tep = $1{,}2 \times 10^{7}$ Wh
""", alternativas=dict(A=r"$8{,}4 \times 10^{3}$", B=r"$8{,}4 \times 10^{5}$", C=r"$8{,}4 \times 10^{7}$",
                       D=r"$8{,}4 \times 10^{9}$", E=r"$8{,}4 \times 10^{11}$")),
    10: dict(enunciado=r"""
A **Figura 1** representa uma balança cujos pratos estão nivelados. Nos pratos dessa balança estão cubos congruentes entre si, representados por quadrados, e esferas congruentes entre si, representadas por círculos.

A **Figura 2** apresenta a mesma balança, porém há desnível entre os pratos. Nos pratos estão cubos e esferas idênticos aos da **Figura 1**. (Ver imagem original.)

Para que os pratos da balança da **Figura 2** fiquem no mesmo nível, basta
""", figura=None, dependeFigura=True),
    11: dict(enunciado=r"""
O retângulo ABCD da figura foi decomposto em seis quadrados (ver imagem original).

Sabendo que o quadrado EFGH tem área igual a 1 cm², então a área do retângulo ABCD é, em centímetros quadrados,
""", figura=None, dependeFigura=True),
    12: dict(enunciado=r"""
Cada número inteiro de 2 a 9 foi representado por uma letra de A a H, não necessariamente nessa ordem e sem repetição, e essas letras foram dispostas em uma tabela da seguinte forma:

| | E | F | G | H |
|---|---|---|---|---|
| **A** | | | | 18 |
| **B** | | 20 | | |
| **C** | | | 42 | |
| **D** | | | | |

Na tabela, cada número escrito é o produto do valor da letra de sua linha pelo valor da letra de sua coluna. Por exemplo, o produto de A por H é igual a 18.

Nessas condições, o produto de D por E é igual a
""", dependeFigura=False),
    13: dict(enunciado=r"""
João vai criar uma senha para o seu roteador. Para ter mais segurança,

- a senha terá nove caracteres que não se repetem, sendo 4 algarismos, 3 letras e 2 caracteres não alfanuméricos;
- a senha ou começará ou terminará por um caractere não alfanumérico;
- as três letras serão seguidas por um único caractere não alfanumérico seguido por quatro algarismos;
- há distinção entre letra maiúscula e letra minúscula;
- as letras serão escolhidas entre **a**, **i**, **p**, **g**, **k** e **v**, apenas;
- os caracteres não alfanuméricos serão escolhidos entre **!**, **%**, **&** e **>**, apenas.

Observe dois exemplos de senhas nas condições dadas: **!pGk&8460** ou **AiV%3841>**

Assim sendo, a quantidade de senhas distintas que João pode formar é
""", alternativas=dict(
        A=r"$12^3 \cdot 10^4 \cdot 4^2$", B=r"$12^2 \cdot 11 \cdot 10^2 \cdot 9 \cdot 8 \cdot 7 \cdot 2$",
        C=r"$12^2 \cdot 11 \cdot 10^2 \cdot 9 \cdot 8 \cdot 7 \cdot 3$", D=r"$12^2 \cdot 11 \cdot 10 \cdot 9 \cdot 8 \cdot 7 \cdot 4$",
        E=r"$12^2 \cdot 11 \cdot 10 \cdot 9 \cdot 8 \cdot 7 \cdot 2$")),
    18: dict(enunciado=r"""
Observe a tabela.

**Crescimento do Partido Nazista – Alemanha 1925-1932**

| Ano | Nº de filiados |
|---|---|
| 1925 | 27 717 |
| 1926 | 49 523 |
| 1927 | 72 590 |
| 1928 | 108 717 |
| 1929 | 176 426 |
| 1930 | 389 000 |
| 1931 | 806 294 |
| 1932 | 1 414 975 |

<small>Fonte dos dados: MARTIN, P.M. et alii. *Geografia y Historia*. Zaragoza: Edelvives, 1995. V.4, p.82.</small>

A tabela mostra o crescimento do número de filiados ao Partido Nazista Alemão entre as décadas de 1920 e 1930.

Assinale a alternativa que associa, corretamente, o crescimento do número de filiados e o contexto internacional.
""", dependeFigura=False),
    21: dict(alternativas=dict(A=r"$\mathrm{Ca(SO_4)_2}$", B=r"$\mathrm{Ca_3(SO_4)_2}$", C=r"$\mathrm{CaSO_4}$",
                               D=r"$\mathrm{Ca_2SO_4}$", E=r"$\mathrm{Ca_4SO}$")),
    22: dict(enunciado=r"""
Os números de oxidação do enxofre e do cloro nos íons $\mathrm{SO_4^{2-}}$ e $\mathrm{C\ell O^{1-}}$ são, respectivamente,
"""),
    24: dict(enunciado=r"""
O benzeno sofre reação de combustão segundo a equação balanceada

$$\mathrm{C_6H_6(\ell) + \tfrac{15}{2}\,O_2(g) \rightarrow 6\,CO_2(g) + 3\,H_2O(\ell)}$$

A entalpia de combustão do benzeno pode ser determinada conhecendo-se os valores das entalpias de formação do gás carbônico, assim como da água e do benzeno líquidos.

A tabela apresenta os valores de entalpia de formação de algumas substâncias nas condições padrão.

| Substância | Entalpia de formação (kJ/mol) |
|---|---|
| $\mathrm{C_6H_6(\ell)}$ | + 50 |
| $\mathrm{CO_2(g)}$ | – 394 |
| $\mathrm{H_2O(\ell)}$ | – 286 |

A entalpia de combustão completa do benzeno, em kJ/mol, é
""", figura=None, dependeFigura=False),
    30: dict(enunciado=r"""
Leia o gráfico.

**Distribuição de negros e brancos por faixa salarial (em salários mínimos) - Brasil (2016)** (ver figura)

| Faixa salarial | Brancos | Negros |
|---|---|---|
| 0 a 0,5 | 6% | 15% |
| 0,5 a 1 | 8% | 12% |
| 1 a 1,5 | 31% | 40% |
| 1,5 a 2 | 14% | 11% |
| 2 a 5 | 29% | 18% |
| 5 a 10 | 8% | 3% |
| mais que 10 | 4% | 1% |

Adote: população negra no Brasil em 2016: 54%; população branca no Brasil em 2016: 46%.

<small>Fonte dos dados: &lt;https://tinyurl.com/y8bbbchy&gt; Acesso em: 31.10.2017.</small>

Com base no gráfico e nos dados apresentados, escolhido um brasileiro assalariado ao acaso, a probabilidade de ele ser negro e estar nas faixas salariais 0 a 0,5 salário mínimo ou 0,5 a 1 salário mínimo é igual a
"""),
    33: dict(enunciado=r"""
Para destacar a diferença entre os mais ricos e os mais pobres, o artista pintará toda a área lateral da obra com tons diferentes de tinta, um mais escuro (para os 10% mais ricos) e outro mais claro (para os 90% mais pobres), como no gráfico. O custo da tinta mais escura é de R\$ 20,00 por metro quadrado, e o custo da tinta mais clara é de R\$ 10,00 por metro quadrado.

*A base da pirâmide e as linhas divisórias **não** serão pintadas.*

O custo total para pintar essa obra será, em reais, igual a
""", alternativas=dict(A="895,00", B="914,00", C="1.086,00")),
    34: dict(enunciado=r"""
O total de metal necessário para construir essa obra será, em metros quadrados, igual a

*Despreze a espessura das placas de metal.*
""", alternativas=dict(A="58", B="60")),
    35: dict(alternativas=dict(
        A=r"não será multado, pois $V_M$ é menor do que a velocidade mínima permitida.",
        B=r"não será multado, pois $V_C$ é menor do que a velocidade máxima permitida.",
        C=r"não será multado, pois $V_C$ é menor do que a velocidade mínima permitida.",
        D=r"será multado, pois $V_M$ é maior do que a velocidade máxima permitida.",
        E=r"será multado, pois $V_C$ é maior do que a velocidade máxima permitida.")),
    36: dict(enunciado=r"""
Podemos aproximar o conjunto de lentes da câmera fotográfica representada na figura a uma única lente convergente. Considere que a distância entre essa lente e o veículo a ser fotografado seja de 25 cm, e que a distância entre essa lente e o sensor fotossensível (anteparo) na câmera seja de 5 cm.

Considere $\dfrac{1}{f} = \dfrac{1}{p} = \dfrac{1}{p'}$, em que $f$ é a distância focal, $p$ é a distância objeto–lente e $p'$ é a distância imagem–lente.

Assinale a alternativa que apresenta o valor aproximado da vergência, em dioptrias, dessa lente.
""", dependeFigura=False, revisao=["A fórmula no original aparece como “1/f = 1/p = 1/p′” (seria 1/f = 1/p + 1/p′); transcrita como está."]),
    38: dict(enunciado=r"""
O gráfico apresenta o comportamento de um gás ideal em um processo cíclico que se inicia no ponto A (ver figura: P em atm × V em ℓ; A = (2; 3), B = (6; 3), C = (6; 1), D = (2; 1), percorrido A → B → C → D → A).

Com base no gráfico apresentado, podemos afirmar corretamente que
"""),
    39: dict(enunciado=r"""
Os experimentos realizados pelos físicos franceses Jean-Baptiste Biot e Felix Savart, por volta de 1820, estabeleceram que a intensidade do vetor indução magnética, originado pela passagem de uma corrente elétrica por um fio condutor, pode ser dada pela equação

$$\Delta|\vec{B}| = \frac{\mu_0}{4\pi} \cdot \frac{i \cdot \Delta L \cdot \operatorname{sen}\theta}{r^2}$$

Se considerarmos que $\Delta|\vec{B}|$ está em tesla, $i$ está em ampère, $\Delta L$ e $r$ estão em metros, e $\theta$ em radianos, podemos dizer que a unidade de medida da constante de permeabilidade magnética do vácuo ($\mu_0$) é dada em
""", alternativas=dict(
        A=r"$\mathrm{T \cdot A \cdot m^2 \cdot rad / m}$", B=r"$\mathrm{T \cdot m^2 / A \cdot rad \cdot m}$",
        C=r"$\mathrm{T \cdot m / A \cdot rad}$", D=r"$\mathrm{T \cdot m / A}$", E=r"$\mathrm{T \cdot m \cdot A}$"),
        dependeFigura=False),
    40: dict(enunciado=r"""
Assinale a alternativa que contenha o bioma ao qual o texto faz referência.
"""),
    46: dict(enunciado=r"""
As estratégias de reprodução sexuada são adaptações dos organismos aos ambientes. Elas determinam os ciclos de vida dos milhões de espécies de eucariontes. Esses ciclos são classificados em:

- Haplobionte haplonte (como o dos **fungos** saprófitos *Rhizopus*);
- Haplobionte diplonte (como o dos *Animalia*);
- Diplobionte (como o das **plantas** *Embryophyta*).

A principal diferença entre esses ciclos consiste no momento em que ocorre
"""),
    48: dict(enunciado=r"""
Em um caso hipotético, apenas dois homens, um do grupo sanguíneo **B** (genótipo $\mathbf{I^B\_}$) e outro do grupo sanguíneo **A** (genótipo $\mathbf{I^A\_}$), podem ser o pai biológico de uma menina do grupo **O** (genótipo **ii**).

Nesse cenário, seria possível determinar com segurança a paternidade se um dos homens
"""),
}

REDACAO = dict(
    tema="O emprego perfeito: realidade ou ficção?",
    instrucao="A partir dessa coletânea, elabore um texto narrativo ou um texto dissertativo-argumentativo explorando o seguinte tema:",
    figura=None,
    coletanea=r"""
**Texto 1**

Hoje, 39% dos jovens de 19 a 35 anos querem trocar de emprego em até dois anos, de acordo com um estudo da consultoria Deloitte com 8.000 jovens de 30 países.

No ano passado, o índice era maior: 44%. A redução, para Luís Fernando Martins, diretor de uma recrutadora, tem a ver com a crise econômica. “Há muitas vagas sendo preenchidas por seniores. Os jovens tiveram que ajustar as expectativas.”

<small>(Anna Rangel. Folha de S.Paulo, 02.04.2017. Adaptado.)</small>

**Texto 2**

Gostar do trabalho e encontrar um equilíbrio entre vida profissional e pessoal é muito importante, se não fundamental, para qualquer pessoa. Não se trata de transformar o emprego em hobby, mas de achar um cargo que, além do salário no fim do mês, lhe traga algum significado à vida e seja desafiador.

<small>(Beatriz Braga. Folha de S.Paulo, 02.04.2017. Adaptado.)</small>

**Texto 3**

Com a morte de Steve Jobs, seu discurso aos formandos da Universidade de Stanford em 2005 virou febre na TV, nos jornais, na internet e emocionou até quem não era fã do criador da Apple. No texto, ele defende o famigerado “o segredo do sucesso é amar o que faz”. Mas com ainda mais ênfase: ninguém deveria se contentar enquanto não achasse um trabalho que fosse sua paixão genuína. O público achou edificante, mas especialistas em carreira cobriram o discurso de críticas. A começar pela mais óbvia: se todo mundo seguir esse conselho, como a sociedade vai funcionar se há centenas de trabalhos que talvez ninguém ame?

<small>&lt;https://super.abril.com.br/comportamento/o-segredo-do-sucesso-e-amar-o-que-voce-faz&gt; Acesso em: 30.10.2017. Adaptado.</small>
""",
    orientacoes=r"""
- **Narração** – explore adequadamente os elementos desse gênero: fato(s), personagem(s), tempo e lugar.
- **Dissertação** – selecione, organize e relacione os argumentos, fatos e opiniões para sustentar suas ideias e pontos de vista.

Ao elaborar seu texto: atribua um título; não o redija em versos; organize-o em parágrafos; empregue apenas a norma-padrão; não copie os textos da coletânea; faça um rascunho antes.
""",
)
