# Correções manuais de 1º sem 2020 (conferidas contra os recortes do PDF).
# Sem respostas: a alternativa correta vem só do gabarito oficial (Q51 e Q52 anuladas).

TOPICOS = {
    1: "Charge e ironia", 2: "Precarização do trabalho", 3: "Intertextualidade (poema e imagem)",
    4: "Energia e proporção", 5: "Escravidão no Brasil Colônia", 6: "Biotecnologia (DNA)", 7: "Entalpia de formação",
    8: "Leitura de gráficos e porcentagem", 9: "Média aritmética", 10: "Raciocínio lógico (contagem)",
    11: "Sequências lógicas (palavras)", 12: "Geometria (círculo)", 13: "Proporcionalidade (resistência elétrica)",
    14: "Análise combinatória", 15: "Peste Negra e Baixa Idade Média", 16: "Capitanias hereditárias",
    17: "Conferência de Berlim e imperialismo", 18: "Trabalho feminino e Era Vargas", 19: "Guerra Fria",
    20: "Mol e constante de Avogadro", 21: "Balanceamento de equações", 22: "Interações intermoleculares",
    23: "Reações orgânicas (hidrólise)", 24: "Ligações químicas", 25: "Interpretação de texto", 26: "Interpretação de texto",
    27: "Interpretação de texto", 28: "Interpretação de texto", 29: "Interpretação de texto",
    30: "Função afim e porcentagem", 31: "Função quadrática (máximo)", 32: "Razão e proporção", 33: "Probabilidade",
    34: "Área de triângulos e trigonometria", 35: "Cinemática (gráficos)", 36: "Movimento circular (força centrípeta)",
    37: "Eclipses", 38: "Relatividade restrita", 39: "Taxa de variação e temperatura", 40: "Vacinação e saúde pública",
    41: "Formação da América do Sul", 42: "Escala cartográfica", 43: "Revolução Iraniana", 44: "Capitalismo e livre mercado",
    45: "Botânica (anéis de crescimento)", 46: "Fungos (micorrizas)", 47: "Verminoses", 48: "Ciclo de vida das pteridófitas",
    49: "Grupos sanguíneos (sistema ABO)", 50: "Charge e mercado de trabalho", 51: "Interpretação de texto",
    52: "Reescrita e norma culta", 53: "Formação de palavras", 54: "Figuras de linguagem (paronomásia)",
}

FIGURAS = {
    "fig-q04": None, "fig-q06": None, "fig-q09": None, "fig-q20": None, "fig-q49": None,  # tabelas/caixas transcritas
    "fig-q34": (13, 40, 385, 412, 615),             # mapa da praça
    "fig-q08": (5, 41, 45, 293, 234),               # gráfico do trabalho informal
    "fig-apoio-20-24": None,
    "fig-slime-pvac": (9, 115, 228, 472, 360),
    "fig-slime-eq1": (9, 115, 398, 472, 515),
    "fig-slime-eq2": (9, 115, 550, 472, 690),
    "fig-slime-eq3": (10, 38, 52, 552, 182),
    "fig-q35": (14, 150, 76, 460, 205),
}  # Q48: o ciclo da samambaia é desenho vetorial; mostra-se o recorte original da questão
OK_FIGURAS = ["fig-q01", "fig-q12", "fig-q15", "fig-q36", "fig-q50", "fig-apoio-03-05"]
OK = [1, 8, 12, 15, 50]
OK_APOIOS = ["03-05", "25-29", "51-54"]

APOIOS = {
    "20-24": dict(texto=r"""
**A Química do *Slime***

A jornada histórica do *slime* tem início nas primeiras décadas do século XX, quando James Wright criou um material com características muito parecidas com a borracha. Atualmente, devido às mais variadas formulações disponibilizadas em plataformas e mídias digitais, pode-se produzir o próprio *slime* em casa.

O *slime* caseiro pode ser produzido pela mistura de duas colheres de chá de bicarbonato de sódio ($\mathrm{NaHCO_3}$), 100 mL de água boricada (solução de ácido bórico, $\mathrm{H_3BO_3}$) e 60 g de cola de isopor (constituída de poliacetato de vinila, PVAc). Quando misturamos o bicarbonato de sódio com o ácido bórico, ocorre uma reação química que produz gás carbônico, água e borato de sódio ($\mathrm{Na_3BO_3}$).

A dissociação, em solução aquosa, do borato e do bicarbonato de sódio libera íons sódio ($\mathrm{Na^+}$), que vão interagir com as moléculas do PVAc, formando um composto de elevada viscosidade e elasticidade.

Os íons sódio interagem com a estrutura do PVAc conforme representado.

![Interação entre o íon sódio e o PVAc](fig:fig-slime-pvac)

A reação entre o ácido bórico e o bicarbonato de sódio também origina o tetraborato de sódio, conhecido como “Bórax” ($\mathrm{Na_2B_4O_7}$). Este, em meio básico, transforma-se em tetrahidroxiborato, conforme representado na equação 1.

![Equação 1](fig:fig-slime-eq1)

O PVAc reage com moléculas de água produzindo álcool polivinílico (PVA), conforme representado na equação 2.

![Equação 2](fig:fig-slime-eq2)

O tetrahidroxiborato reage com o PVA (equação 3), formando novas ligações que interligam as cadeias do polímero que constitui o *slime*.

![Equação 3 — ligações I, II, III e IV no trecho da cadeia do slime](fig:fig-slime-eq3)

<small>&lt;https://tinyurl.com/y4vmmd9w&gt; Acesso em: 01.10.2019. Adaptado.</small>
"""),
}

SUBST = {
    4: dict(enunciado=r"""
Atualmente, o cultivo da cana-de-açúcar está mais mecanizado. Porém, até 2005, o Instituto de Economia Agrícola (IEA) informava que um único boia-fria cortava cerca de 9 toneladas de cana em uma jornada aproximada de 12 horas de trabalho por dia. Além disso, o *International Sugar Journal* mensura que 1 tonelada de cana de açúcar gera aproximadamente 1,7 Gcal de energia e rende, em média, 150 kg de açúcar.

Com as informações fornecidas, podemos concluir, corretamente que, na jornada de um dia de trabalho, um boia-fria contribuía até 2005 com uma produção de energia e uma massa de açúcar, aproximada e respectivamente, de
""", alternativas=dict(A="1,3 Gcal/h — 1 350 kg", B="1,3 Gcal/h — 150 kg", C="1,7 Gcal/h — 135 kg",
                       D="1,7 Gcal/h — 150 kg", E="1,7 Gcal/h — 1 350 kg"), figura=None, dependeFigura=False),
    5: dict(enunciado=r"""
O texto II remete a um período de produção do açúcar em que se estabeleceu um tipo característico de relação social e de trabalho.

Assinale a alternativa que apresenta, corretamente, algumas das características dessas relações sociais e de trabalho nos engenhos de açúcar da América portuguesa, no século XVI.
""", alternativas=dict(
        A="O modelo de produção de açúcar na América portuguesa beneficiou-se da prática corrente entre os povos africanos, que se ofereciam voluntariamente à escravidão, como forma de fugir das más condições econômicas e climáticas características do subdesenvolvimento do seu continente.",
        B="A escravidão africana foi justificada por diferentes narrativas que utilizavam passagens bíblicas para defender o trabalho forçado como castigo divino ou como forma de expiação dos supostos pecados dos africanos, que, muitas vezes, na América portuguesa, foram separados de membros de suas famílias e comunidades.",
        C="Embora no sudeste prevalecesse a escravidão africana, nos engenhos de açúcar do Nordeste, a mão de obra escravizada era predominantemente de origem indígena andina, fornecida por traficantes de escravos especializados em atravessar clandestinamente a linha de fronteira demarcada pelo Tratado de Tordesilhas.",
        D="Ao contrário das capitanias do Nordeste, que utilizavam mão de obra escravizada, a capitania de São Vicente se caracterizou pelo açúcar de alta qualidade, produzido a partir da mão de obra livre de imigrantes italianos e alemães, que vinham para a América fugindo das guerras de unificação de seus respectivos países.",
        E="A escravidão de africanos e afrodescendentes nos engenhos de açúcar coloniais seguia a lógica interna das sociedades africanas, cujo sistema de produção de *commodities* em larga escala foi tomado como modelo para o desenvolvimento das colônias europeias em todo o continente americano.",
    )),
    6: dict(enunciado=r"""
Embora há milhares de ano o ser humano utilize a Biotecnologia tradicional na produção de vinhos, vinagres, queijos e iogurtes, a partir de organismos vivos como são encontrados na natureza, foram os conhecimentos em diversas áreas científicas, como a Química, a Biologia, a Física, a Informática e, em especial, as áreas relacionadas à molécula de DNA, que revolucionaram o modo de manipular os organismos por meio da Engenharia Genética ou da tecnologia do DNA recombinante.

Assim, a Biotecnologia moderna tem uma formação multidisciplinar com conhecimentos em várias áreas, podendo atuar em vários setores, como na saúde, na microbiologia, no meio ambiente, na indústria, na agricultura, etc.

Atualmente, sabe-se que certas enzimas bacterianas podem cortar moléculas de DNA em pontos específicos, gerando fragmentos de DNA com tamanhos definidos. Esses fragmentos podem ser separados por meio de um processo específico realizado em uma placa de gelatina especial (gel). Esse processo permite identificar pessoas.

Assinale a alternativa que associa correta e respectivamente os nomes das enzimas bacterianas e do processo específico referidos no texto.
""", alternativas=dict(
        A="enzimas: endonucleases de restrição — processo: centrifugação",
        B="enzimas: DNA polimerase — processo: eletroforese",
        C="enzimas: transcriptase reversa — processo: centrifugação",
        D="enzimas: endonucleases de restrição — processo: eletroforese",
        E="enzimas: DNA polimerase — processo: centrifugação",
    ), figura=None, dependeFigura=False),
    7: dict(enunciado=r"""
Uma das áreas de aplicação dos conhecimentos de biotecnologia no mercado de trabalho é a produção de alimentos, bebidas e biocombustíveis que utilizam microorganismos em sua fabricação. Nesse contexto, um dos processos utilizados é a fermentação de carboidratos.

A equação química que representa a reação que ocorre na fermentação alcoólica da glicose é

$$\mathrm{C_6H_{12}O_6(aq) \rightarrow 2\,C_2H_6O(aq) + 2\,CO_2(g)} \qquad \Delta_r H = \,?$$

| Substância | $\Delta_f H$ (kJ/mol) |
|---|---|
| $\mathrm{C_6H_{12}O_6(aq)}$ | −1 277 |
| $\mathrm{C_2H_6O(aq)}$ | −278 |
| $\mathrm{CO_2(g)}$ | −394 |

Assinale a alternativa que apresenta o valor correto da entalpia padrão da reação ($\Delta_r H$) de fermentação da glicose, em kJ/mol.
""", alternativas=dict(A="−67", B="−32", C="+16", D="+32", E="+67"), dependeFigura=False),
    9: dict(enunciado=r"""
Carlos está desempregado já há algum tempo e resolveu estudar a possibilidade de se tornar motorista de aplicativos. Pesquisando as possibilidades, encontrou uma simulação de quanto recebem os motoristas de aplicativos em viagens curtas de 5 quilômetros.

| Plataforma | Valor da viagem para o passageiro (R\$) | Taxa do valor da viagem que vai para o motorista | Valor que o motorista recebe (R\$) |
|---|---|---|---|
| I | 12,88 | 75% | 9,66 |
| II | 13,50 | 75% | 10,12 |
| III | 11,64 | 100% | 11,64 |
| IV | 14,05 | 80% | 11,24 |
| V | 19,54 | 80% | 15,63 |
| VI | 18,10 | 100% | 18,10 |

Carlos trabalhará apenas com plataformas nas quais o valor recebido pelo motorista para esse tipo de viagem esteja acima da média aritmética dos valores encontrados na tabela.

Assim, a quantidade de aplicativos que atende às exigências de Carlos é
""", figura=None, dependeFigura=False),
    11: dict(enunciado=r"""
Observe os grupos de palavras que seguem uma determinada lógica:

| | | | |
|---|---|---|---|
| **I.** | Corte | Afiador | Bestialidade |
| **II.** | Forte | Educador | Multiplicidade |
| **III.** | Norte | \_\_\_\_\_\_ | Relatividade |
| **IV.** | Sorte | Observador | Trivialidade |

Seguindo a mesma lógica, assinale a palavra que completa, de maneira coerente, o espaço vazio na **linha III** da tabela.
""", dependeFigura=False),
    12: dict(enunciado=r"""
A utilização de cadeira de rodas impõe limites à execução de tarefas por dificultar a aproximação aos objetos e o alcance a elementos acima e abaixo do raio de ação de uma pessoa sentada. A dificuldade nas manobras com a cadeira de rodas pressupõe o estabelecimento de um raio mínimo para a execução de atividades. As figuras se baseiam nas recomendações da Associação Brasileira de Normas Técnicas (ABNT) para manobras de rotação (Figura 1 – Rotação de 90°: 1,20 m × 1,20 m; Figura 2 – Rotação de 180°: 1,50 m × 1,20 m).

De acordo com as dimensões apresentadas nas figuras, para que uma pessoa em cadeira de rodas possa efetuar uma manobra de 360°, ela precisa de um espaço mínimo equivalente a um círculo, centrado no eixo de rotação da cadeira, de raio igual a
""", alternativas=dict(D="1,20.")),
    13: dict(enunciado=r"""
Douglas, aluno do curso de Instalações Elétricas, sabe que a resistência elétrica de um fio é diretamente proporcional ao seu comprimento e inversamente proporcional ao quadrado do diâmetro de sua secção transversal.

Durante uma atividade prática do curso, Douglas precisou realizar uma melhoria em uma máquina. Para isso um fio deveria ser trocado por outro do mesmo material, mas cujo

- comprimento seria 60% maior; e
- diâmetro seria 20% menor.

Assinale a alternativa que apresenta corretamente a relação entre a resistência do fio retirado ($R_1$) e a resistência do novo fio ($R_2$).
""", alternativas=dict(A=r"$R_2 = 0{,}20 \cdot R_1$", B=r"$R_2 = 0{,}30 \cdot R_1$", C=r"$R_2 = 0{,}75 \cdot R_1$",
                       D=r"$R_2 = 1{,}50 \cdot R_1$", E=r"$R_2 = 2{,}50 \cdot R_1$")),
    14: dict(enunciado=r"""
No mundo digital, podem-se definir as cores com o auxílio de um sistema de códigos que é composto pelo sinal de sustenido (#) seguido por seis caracteres que podem ser algarismos (que vão de 0 até 9) ou letras (de A até F).

Deste modo, são exemplos de códigos que representam cores:

| Código | Cor |
|---|---|
| #084D6E | Azul Petróleo |
| #DA70D6 | Orquídea |
| #FF00FF | Fúcsia |

<small>&lt;https://tinyurl.com/y4qkz9j5&gt; Acesso em: 19.10.2019. Adaptado.</small>

Logo, utilizando esse código, a quantidade de cores que é possível representar é igual a
""", alternativas=dict(A=r"$2^{6}$", B=r"$2^{10}$", C=r"$2^{12}$", D=r"$2^{18}$", E=r"$2^{24}$"), dependeFigura=False),
    15: dict(enunciado=r"""
Observe o gráfico (população da Europa ao longo dos séculos — ver figura).

<small>Fonte dos dados &lt;https://tinyurl.com/yyu562xp&gt; Acesso em: 05.10.2019.</small>

A leitura do gráfico permite concluir, corretamente, que o período de queda demográfica mais acentuada na Europa ocorreu
""", alternativas=dict(D="na primeira metade do século XIV, quando o número de infectados pela peste negra atingiu seu ápice, provocando a morte de pouco menos de um terço da população europeia."),
        revisao=["Alternativa D: o PDF repete o trecho “de infectados pela peste negra atingiu seu ápice”; transcrito sem a repetição."]),
    20: dict(enunciado=r"""
Considerando que uma colher de chá de bicarbonato de sódio contém 5 g desse composto, é correto afirmar que o número de moléculas de bicarbonato de sódio utilizadas na fabricação do *slime* caseiro, conforme descrito no texto, corresponde a aproximadamente

Massa molar do $\mathrm{NaHCO_3}$ = 84 g/mol; Constante de Avogadro: $6 \times 10^{23}\ \mathrm{mol^{-1}}$
""", alternativas=dict(A=r"$6{,}2 \times 10^{22}$", B=r"$7{,}1 \times 10^{22}$", C=r"$9{,}1 \times 10^{22}$",
                       D=r"$2{,}0 \times 10^{23}$", E=r"$3{,}0 \times 10^{23}$"), figura=None, dependeFigura=False),
    21: dict(alternativas=dict(
        A=r"$\mathrm{H_3BO_3 + Na_3HCO_3 \rightarrow Na_3BO_3 + H_2O + CO_2}$",
        B=r"$\mathrm{H_3BO_3 + 3\,NaHCO_3 \rightarrow Na_3BO_3 + H_2O + CO_2}$",
        C=r"$\mathrm{H_3BO_3 + 3\,NaHCO_3 \rightarrow Na_3BO_3 + 3\,H_2O + 3\,CO_2}$",
        D=r"$\mathrm{H_3BO_2 + 3\,NaHCO_3 \rightarrow Na_3BO_2 + 3\,H_2O + 3\,CO_2}$",
        E=r"$\mathrm{H_2BO_2 + 2\,NaHCO_3 \rightarrow Na_2BO_2 + 2\,H_2O + 2\,CO_2}$",
    )),
    30: dict(enunciado=r"""
Amanda resolveu complementar seu orçamento doméstico como motorista por aplicativo. Como já possui um automóvel inscreveu-se numa plataforma em que o valor cobrado do passageiro por viagem depende basicamente de três fatores:

- o valor fixo de R\$ 2,00 cobrado no início de qualquer viagem;
- o valor de R\$ 0,26 por minuto de viagem;
- o valor de R\$ 1,40 por quilômetro rodado.

Além disso, Amanda sabe que

- a plataforma do aplicativo retém um quarto do valor pago pelo passageiro;
- terá um custo de combustível no valor de R\$ 0,28 por quilômetro rodado.

Suponha que ela realizará apenas viagens de 5 km, com duração de 10 minutos cada.

Considerando que Amanda deseja receber mensalmente o valor líquido mínimo de R\$ 2.190,00, o menor número de viagens mensais, como motorista de aplicativo, que Amanda precisa fazer é
"""),
    34: dict(enunciado=r"""
Na figura temos um mapa onde se localiza a Praça Tales de Mileto. A prefeitura pretende cobri-la completamente com grama.

(Mapa — ver figura: a praça é um triângulo entre a Rua Pitágoras, a Avenida Bhaskara e a Rua Fibonacci, com medidas 240 m e 300 m indicadas; também aparecem a Avenida Descartes e a Rua Arquimedes. *Considere retilíneos esses trechos de ruas e avenidas.*)

Admita que a medida do ângulo agudo formado entre a Rua Fibonacci e a Avenida Descartes é igual a 60°, e que a Avenida Bhaskara é paralela à Avenida Descartes.

Nessas condições, o total da área a ser gramada é, em metros quadrados, igual a
""", alternativas=dict(A=r"$20\,400 \cdot \sqrt{3}$", B=r"$20\,400 \cdot \sqrt{2}$", C="27 000", D=r"$18\,000 \cdot \sqrt{3}$", E="12 000"),
        figura="fig-q34", dependeFigura=True),
    35: dict(enunciado=r"""
Considere o gráfico de velocidade vertical por tempo (ver figura: a velocidade cresce linearmente de 0 até $V_1$ em $t_1$, fica constante até $t_2$, diminui até $V_2$ em $t_3$, fica constante até $t_4$ e cai a zero em $t_5$).

Considerando-se um sistema de referência ideal orientado de cima para baixo, podemos associar o gráfico ao movimento aproximado de
""", figura="fig-q35", dependeFigura=True, revisao=["Descrição do gráfico feita a partir da imagem; conferir com “ver original”."]),
    36: dict(enunciado=r"""
O *tether* consiste em dois objetos fixos nas duas extremidades de um cabo. A pesquisadora brasileira Alessandra F. S. Ferreira, da Unesp de Guaratinguetá (SP), foi agraciada com o prêmio Mario Grossi no evento internacional *Tether in Space 2019* (em Madrid). Em seu estudo, ela propôs a aplicação de um cabo fino e rígido de 100 km de comprimento com uma ponta ancorada na superfície de um corpo celeste, como um asteroide por exemplo. A outra ponta estará ancorada em um veículo espacial, conforme apresentado na figura ($|\vec{V}_t|$ = 28 800 km/h; imagem fora de escala). Assim, a técnica poderá ser utilizada para economizar energia e aumentar o impulso em viagens espaciais mais longas.

Uma espaçonave de 100 toneladas, navegando a uma velocidade tangencial aproximada de 28,8 mil km/h, acopla-se ao cabo citado de 100 km de extensão ancorado em um asteroide (considerado aqui como um ponto material em repouso). Assumindo que a massa do cabo seja desprezível em relação ao sistema, podemos afirmar, corretamente, que a força centrípeta aplicada na extremidade do cabo ligada ao veículo espacial, em newtons, é

Lembre-se de que $a_c = \dfrac{V^2}{R}$
""", alternativas=dict(A=r"$6{,}4 \times 10^{7}$", B=r"$6{,}4 \times 10^{5}$", C=r"$6{,}4 \times 10^{3}$",
                       D=r"$8{,}3 \times 10^{4}$", E=r"$8{,}3 \times 10^{6}$")),
    45: dict(enunciado=r"""
Os cientistas que realizam pesquisas históricas com base nos anéis de crescimento das árvores organizam amostras de madeiras de plantas vivas e mortas para determinar as condições climáticas do passado em regiões específicas. Isso é possível porque, em certas espécies, principalmente em regiões de clima temperado, o número de anéis de crescimento corresponde exatamente ao número de anos de existência da árvore, sendo que, durante cada inverno, a atividade do câmbio é interrompida e, posteriormente, retomada na primavera. Além disso, a espessura do caule varia de acordo com diversos fatores ambientais, tais como luminosidade, temperatura, regime de chuvas, água disponível no solo e duração do período de crescimento. Quando as condições são favoráveis, os anéis são largos; em condições desfavoráveis, eles são mais estreitos.

<small>(Amabis, José Mariano; Martho, Gilberto Rodrigues. *Biologia dos Organismos*. – 3ª ed. – São Paulo: Moderna, 2009. Adaptado.)</small>

Sobre os anéis de crescimento de certas espécies de árvores, é correto afirmar que são formados
"""),
    47: dict(enunciado=r"""
Os nematelmintos são vermes que causam diversas doenças, mas geralmente não provocam a morte do hospedeiro, o que pode ser interpretado como uma grande adaptação à vida parasitária. É vantajoso ao parasita que o hospedeiro resista à parasitose, pois, se este morrer, o parasita perderá a moradia e a fonte de alimentação.

Os textos se referem a dois tipos diferentes de doenças comuns no Brasil, causadas por nematelmintos nos seres humanos.

**I.** Verminose, habitualmente sem sintomatologia, mas que pode se manifestar por dor abdominal, diarreia, náuseas e anorexia. Quando há grande número de vermes, pode ocorrer quadro de obstrução intestinal. A contaminação ocorre por meio da ingestão dos ovos infectantes do parasita, procedentes do solo, água ou alimentos contaminados com fezes humanas.

**II.** Verminose que pode ser assintomática em caso de infecções leves. Em crianças com parasitismo intenso, pode ocorrer queda na quantidade de proteína sanguínea e atraso no desenvolvimento físico e mental. Com frequência, dependendo da intensidade da infecção, acarreta anemia por redução de ferro. A transmissão acontece por meio de contato, geralmente dos pés, com as larvas desse parasita, que vive no solo. Não se transmite de pessoa a pessoa. Os indivíduos infectados, quando não são adequadamente tratados, podem contaminar o solo. No Brasil, predomina nas áreas rurais, principalmente sem saneamento, cujas populações têm como hábito andar descalças.

Assinale a alternativa que indica, correta e respectivamente, as verminoses descritas nos textos I e II.
""", alternativas=dict(A="I: Filariose — II: Ascaridíase", B="I: Ancilostomose — II: Filariose", C="I: Ascaridíase — II: Ancilostomose",
                       D="I: Ancilostomose — II: Ascaridíase", E="I: Ascaridíase — II: Filariose"), dependeFigura=False),
    48: dict(enunciado=r"""
O esquema representa o ciclo reprodutivo de uma pteridófita (samambaia): Esporo → Gametófito → (Anterozoide e Oosfera) → Zigoto → Esporófito → Esporo (ver imagem original).

Sobre esse ciclo, é correto afirmar que
""", dependeFigura=True),
    49: dict(enunciado=r"""
Os tipos sanguíneos do sistema ABO são caracterizados pela presença ou ausência de aglutinogênios e aglutininas. O sangue tipo B, por exemplo, possui como principal característica a presença do aglutinogênio B nas hemácias e da aglutinina anti-A no plasma.

Esses tipos sanguíneos são codificados pela presença de três alelos múltiplos: $\mathbf{I^A}$, $\mathbf{I^B}$ e **i**.

Entre os **alelos** $\mathbf{I^A}$ e $\mathbf{I^B}$, ocorre codominância, ou seja, ambos os alelos se expressam. Entretanto, esses alelos são dominantes sobre o **alelo i**.

Considere a seguinte situação: uma mulher, que possui aglutinina anti-A no seu sangue, teve um filho do grupo O.

Sabendo-se que o marido tem o aglutinogênio A, podemos afirmar que os genótipos da mulher e do seu marido são, respectivamente,
""", alternativas=dict(
        A=r"mulher: $I^B i$ — marido: $I^B i$", B=r"mulher: $I^B I^B$ — marido: $I^A i$", C=r"mulher: $I^B i$ — marido: $I^A i$",
        D=r"mulher: $I^A I^B$ — marido: $I^B I^B$", E=r"mulher: $I^B i$ — marido: $I^A I^A$"), figura=None, dependeFigura=False),
    52: dict(enunciado=r"""
Dentre as propostas de reescrita dos diferentes trechos retirados do texto, assinale a única que mantém o sentido original e que respeita as normas da variedade culta da língua portuguesa.
""", alternativas=dict(
        A="Original: “É por isso que estamos presenciando uma desconstrução do trabalho sem precedentes...” — Reescrito: É por isso que uma desconstrução inédita do trabalho está sendo presenciada por nós...",
        B="Original: “A vida se consolida, cada vez mais, como sendo desprovida de sentido no trabalho...” — Reescrito: Consolidam a vida, ininterruptamente, tirando do trabalho o sentido...",
        C="Original: “...o capitalismo aprofundou ainda mais as penalizações que está impondo ao universo laborativo...” — Reescrito: As penalizações impostas ao universo laborativo aprofundaram ainda mais o capitalismo...",
        D="Original: “...as últimas décadas do século passado e os inícios do atual vêm presenciando a generalização de ‘outras formas e modalidades de precarização’ ...” — Reescrito: ... entre meados do século XIX e início do século XXI, a difusão de “outras formas e modalidades de precarização” foi presenciada...",
        E="Original: “Este número especial da Revista *Katálysis*... é uma contribuição efetiva para a linhagem crítica, atualizada e original, tanto pelos temas selecionados, quanto pela qualidade e competência dos colaboradores presentes...” — Reescrito: Uma contribuição efetiva pela linguagem crítica moderna e clássica foi feita pelo número especial da Revista *Katálysis*, devido aos temas abordados e à qualidade dos colaboradores...",
    ), dependeFigura=False),
    54: dict(alternativas=dict(
        A="Febre, hemoptise, dispneia e suores noturnos.  \nA vida inteira que podia ter sido e que não foi.  \nTosse, tosse, tosse  \n(Manuel Bandeira)",
        B="No azul do céu de metileno  \nA lua irônica  \nDiurética  \nÉ uma gravura de sala de jantar.  \n(Carlos Drummond de Andrade)",
        C="Não amei bastante meu semelhante,  \nNão catei o verme nem curei a sarna.  \nSó proferi algumas palavras,  \nMelodiosas, tarde, ao voltar da festa.  \n(Carlos Drummond de Andrade)",
        D="Antes de tudo, a música preza  \nPortanto, o ímpar. Só cabe usar  \nO que é mais vago e solúvel no ar  \nSem nada em si que pousa ou pesa.  \n(Paul Verlaine)",
        E="E o amor sempre nessa toada:  \nBriga perdoa perdoa briga.  \nNão se deve xingar a vida,  \nA gente vive, depois esquece.  \nSó o amor volta para brigar,  \nPara perdoar,  \nAmor cachorro bandido trem.  \n(Carlos Drummond de Andrade)",
    )),
}

REDACAO = dict(
    tema="Empreendedorismo na Sociedade Brasileira do Século XXI",
    instrucao="A partir da coletânea apresentada e do seu conhecimento de mundo, elabore um texto narrativo ou um texto dissertativo-argumentativo explorando o seguinte tema:",
    figura=None,
    coletanea=r"""
**TEXTO I**

Predomina, na atualidade, a lógica da “engenharia da liofilização”, processualidade que se gestou a partir da reestruturação produtiva do capital, desencadeada nos países centrais desde meados dos anos 1970 e, no Brasil, a partir da segunda metade dos anos 1980, embora, de modo significativo, ao longo da década dos 1990. Esse movimento se caracterizou, no plano mais geral, por um lado, pela contração do trabalho estável e regulado, e, por outro, pela ampliação, em escala global, das formas desregulamentadas de trabalho precarizado, do “trabalho atípico”, de que é exemplo a infinitude de trabalhos terceirizados, *part time*\*, subcontratados, “quarteirizados” etc. Outras formas de trabalho que frequentemente mascaram a superexploração - e mesmo autoexploração - são “empreendedorismo”, as falsas “cooperativas” e os trabalhos “voluntários”, exigidos pelo mercado de trabalho de modo compulsório, visto que se trata de requisito “obrigatório” na difícil busca por novos empregos, o que faz com que ninguém mais consiga um emprego se seu curriculum não acusar a realização de “trabalho voluntário”. Sem falar nos estagiários, que agora parecem fazer um pouco de tudo, quase sempre sem relação com sua formação real.

<small>&lt;https://tinyurl.com/y6nchqmr&gt; Acesso em: 19.10.2019. Adaptado.</small>

<small>\*trabalho de meio período.</small>

**TEXTO II**

Muito se fala sobre o empreendedorismo no Brasil e sobre a importância dele – principalmente em períodos de recessão econômica. Dados divulgados pelo governo federal informam que, anualmente, algo como 600 mil empreendimentos são abertos em âmbito nacional. Além disso, em 2016, já são mais de 1,5 milhão de microempreendedores ao longo do mapa. O Brasil ocupa a primeira posição quando o assunto é abertura de novos empreendimentos. Uma pesquisa, realizada com base no índice da População Economicamente Ativa (PEA) e na taxa de desenvolvimento no Brasil, aponta que, nos últimos 10 anos, houve um aumento de 23% para 34,5%. Pois é: algo em torno de um terço da população economicamente ativa tem o negócio próprio. Essa pesquisa aponta, ainda, que, a cada 10 brasileiros com idade entre 18 e 64 anos, 3 têm um negócio ou estão trabalhando no desenvolvimento de empresas próprias.

O empreendedorismo no Brasil pode ser separado em: empreendedorismo de necessidade e empreendedorismo de oportunidade. Nos mais recentes dados divulgados, a taxa de empreendedorismo de necessidade voltou a crescer de modo expressivo (o que é um reflexo da crise econômica, fazendo com que muitos encontrem nessa condição uma forma de lucrar mesmo em períodos de recessão). Entre 2002 e 2006, o empreendedorismo de necessidade foi o líder no que se refere à abertura de novos negócios.

Já entre 2008 e 2014, quem se destacou foi o empreendedorismo de oportunidade (que leva em consideração características como inovação, planejamento estratégico e plano de divulgação). Em 2014, só para se ter uma ideia, 71% dos empreendimentos abertos eram de oportunidade. Porém, com a crise econômica voltando a “dar as caras” em todo o Brasil, o empreendedorismo de necessidade também ressurgiu, aparecendo em 44% dos negócios criados em 2015.

<small>&lt;https://tinyurl.com/yc6fdx76&gt; Acesso em: 19.10.2019. Adaptado.</small>
""",
    orientacoes=r"""
- **Narração** – explore adequadamente os elementos desse gênero: fato(s), personagem(ns), tempo e lugar.
- **Dissertação** – selecione, organize e relacione os argumentos, fatos e opiniões para sustentar suas ideias e pontos de vista.

Ao elaborar seu texto: atribua um título; não o redija em versos; organize-o em parágrafos; empregue apenas a norma-padrão; não copie os textos da coletânea e da prova; faça um rascunho antes.
""",
)
