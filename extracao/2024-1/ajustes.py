# Correções manuais de 1º sem 2024 (conferidas contra os recortes do PDF).
# Sem respostas: a alternativa correta vem só do gabarito oficial.

TOPICOS = {
    1: "Lógica proposicional (condicional)", 2: "Pré-história e arte rupestre", 3: "Pré-história e arte rupestre",
    4: "Povos pré-colombianos e razão/porcentagem", 5: "Cartografia", 6: "Estatística (moda e mediana)",
    7: "Leitura de gráficos e atualidades", 8: "Interpretação de texto", 9: "Conectivos e coesão",
    10: "Oxidação e interpretação em inglês", 11: "Calendário e sequências", 12: "Botânica e história da ciência",
    13: "Geometria espacial (área do cilindro) e proporção", 14: "Geometria espacial (semelhança e volume)",
    15: "Modelos atômicos", 16: "Funções inorgânicas (óxidos)", 17: "Artrópodes",
    18: "Unidades de medida (ano-luz) e linguagem", 19: "Notação científica e cinemática",
    20: "Interpretação de texto", 21: "Linguagem verbal e não verbal", 22: "Interpretação de texto",
    23: "Interpretação de texto", 24: "Preposições (sentido)", 25: "Islã medieval e história da medicina",
    26: "Análise combinatória", 27: "Barroco mineiro", 28: "Raciocínio quantitativo (tabelas)",
    29: "Renascimento", 30: "Categorias da Geografia (lugar)", 31: "Migrações internas",
    32: "Ondulatória (frequência e período)", 33: "Doenças humanas", 34: "Raciocínio lógico (posições)",
    35: "Regiões do Brasil", 36: "Cinema Novo e cultura no Brasil", 37: "Genética (DNA)",
    38: "Egito Antigo", 39: "Razão e concentração", 40: "Separação de misturas",
    41: "Energia e potência", 42: "Solubilidade de gases", 43: "Digestão (enzimas)",
    44: "Raciocínio lógico (dedução)", 45: "Energia mecânica", 46: "Movimento circular (rotação)",
    47: "Função quadrática", 48: "Brasil República (Canudos)", 49: "Lançamento oblíquo e proporção",
    50: "Domínios morfoclimáticos (Sertão)", 51: "Coesão referencial (pronomes)", 52: "Sintaxe do período",
    53: "Interpretação de texto", 54: "Figuras de linguagem (hipérbole)",
}

OK = [29]  # Q29: figura (Homem Vitruviano) detectada corretamente

FIGURAS = {
    "fig-q22": None,          # era só o fundo da caixa da citação
    "fig-q50": None,          # idem
    "fig-q44": (18, 30, 368, 205, 505),
    "fig-apoio-18-19": (8, 37, 317, 304, 694),  # tirinha (a detecção automática não a pegou)
}
OK_FIGURAS = ["fig-q21", "fig-q29", "fig-q54", "fig-apoio-06-07", "fig-apoio-18-19"]

APOIOS = {
    "06-07": dict(texto=r"""
O Museu do Louvre em Paris, na França, é atualmente o museu mais visitado do mundo.

**Número de visitantes ao Museu do Louvre de 2007 a 2022 (em milhões)** (gráfico de barras — ver figura)

| Ano | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Visitantes (milhões) | 8,3 | 8,5 | 8,5 | 8,5 | 8,9 | 9,7 | 9,3 | 9,3 | 8,6 | 7,3 | 8,1 | 10,2 | 9,6 | 2,7 | 2,8 | 7,7 |

<small>Fonte dos dados: &lt;https://tinyurl.com/8973c75k&gt; Acesso em: 19.10.2023.</small>
"""),
    "18-19": dict(figura="fig-apoio-18-19", texto=r"""
(Tirinha em inglês — ver figura. Título: “Cientirinhas #48 — Songs to listen to doing scientific facepalm”. Nos três quadrinhos seguintes, a personagem cobre o rosto com a mão ao ouvir trechos de canções: no segundo, a letra fala de uma época em que dinossauros andavam pela Terra enquanto homens vagavam por ela; no terceiro, a letra fala de ouvir uma voz conhecida “a couple of light-years ago”; no quarto, a letra fala de ouvir o trovão e se virar antes de o relâmpago cair.)

<small>&lt;https://tinyurl.com/3yp3w7df&gt; Acesso em: 25.08.2023. Original colorido.</small>
"""),
    "41-42": dict(texto=r"""
**NFT X Sustentabilidade**

Bens não fungíveis são aqueles cujo valor é variável e não é considerado fixo, como, por exemplo, obras de arte.

NFT (*Non-Fungible Token* ou Token Não Fungível) é uma espécie de “certificação digital” que usa a tecnologia de entrelaçamento pela criptografia *blockchain* como elemento validador para bens não fungíveis. Essa tecnologia visa definir a originalidade, a autenticidade e a exclusividade de um bem digital, tais como obras de arte e seus certificados, imagens, pinturas, músicas, vídeos, documentos em geral etc.

Apesar do avanço que essa tecnologia representa, em 2021, a Universidade de Cambridge (Inglaterra) publicou um artigo alertando que, em virtude da constante mineração de dados executada por vários computadores potentes conectados simultaneamente à internet, o consumo de energia provocado pelo *blockchain*, em 1 ano, pode ser até maior do que o consumo anual de um país como a Argentina (cerca de $120 \times 10^{9}$ kWh). Por exemplo, em apenas uma hora, a principal operadora de NFT/*blockchain* atualmente chega a consumir 50 kWh de energia por uma transação realizada. Além do mais, podem ocorrer milhares dessas transações por dia.

Para manter essas operações em funcionamento, geralmente os equipamentos são conectados em rede de energia que gera impacto ambiental. É o caso da produção de energia por hidrelétricas, cujo movimento das turbinas aquece a água, que é dissipada, parcialmente, por evaporação, mas também é devolvida para os rios. O ponto crucial é que a liberação dessas águas mais quentes pode acabar com a vida próxima, podendo provocar problemas na flora e na fauna ao redor desses rios.
"""),
    "51-53": dict(texto=r"""
**Se**<sup>I</sup> fosse possível abstrair o sentido e pensar nas palavras como tijolos de uma construção, eu diria que esses tijolos representam um modo de organizar a matéria, e **que**<sup>II</sup> enquanto organização eles exercem papel ordenador sobre a nossa mente. Quer percebamos claramente ou não, o caráter de coisa organizada da obra literária torna-se um fator **que**<sup>III</sup> nos deixa mais capazes de ordenar a nossa própria mente e sentimentos; e, em consequência, mais capazes de organizar a visão que temos do mundo.

**Por isso**<sup>IV</sup>, um poema hermético, de entendimento difícil, sem nenhuma alusão tangível à realidade do espírito ou do mundo, pode funcionar neste sentido, pelo fato de ser um tipo de ordem, sugerindo um modelo de superação do caos. A produção literária tira as palavras do nada e **as**<sup>V</sup> dispõe como todo articulado. Este é o primeiro nível humanizador, ao contrário do que geralmente **se**<sup>VI</sup> pensa. A organização da palavra comunica-se ao nosso espírito e **o**<sup>VII</sup> leva, primeiro, **a**<sup>VIII</sup> se organizar; em seguida, a organizar o mundo. Isto ocorre desde **as**<sup>IX</sup> formas mais simples, como a quadrinha, o provérbio, a história de bichos, que sintetizam a experiência e a reduzem a sugestão, norma, conselho ou simples espetáculo mental.

<small>Antonio Candido, Direito à Literatura. In: *Vários Escritos*. Rio de Janeiro: Ouro sobre Azul, 2011, 179 p.</small>
"""),
}

SUBST = {
    4: dict(enunciado=r"""
O *atlatl* é um artefato manual asteca que encaixa na parte traseira de uma lança e pode impulsioná-la a uma velocidade de 150 km/h, além de fazê-la gerar uma pressão que chega a 75 kgf/cm² em seu alvo. Trata-se de uma estrutura capaz de intensificar o arremesso da lança por seu usuário, tornando-a mais letal que um leão e mais veloz que um guepardo, uma vez que a pressão da mordida de um leão gera 50 kgf/cm² e que um guepardo, perseguindo uma presa, chega a 130 km/h.

<small>Fonte dos dados: *Revista Super Interessante*, edição 453, julho 2023, p.5.</small>

Ao ler o texto, é correto afirmar que o *atlatl* provavelmente poderia ser encontrado em sítios arqueológicos localizados na região do atual \_\_\_**I**\_\_\_, que se situa no hemisfério \_\_\_**II**\_\_\_, dado ser esta a região habitada pela civilização referida no texto, antes da chegada de Cristóvão Colombo ao continente americano em 1492. Além disso, esse artefato intensifica o arremesso da lança por seu usuário em cerca de \_\_\_**III**\_\_\_% no que se refere à \_\_\_**IV**\_\_\_ do felino.

Assinale a alternativa que completa corretamente os espaços numerados.
""", alternativas=dict(
        A="I: México — II: Norte — III: 15 — IV: velocidade",
        B="I: Peru — II: Norte — III: 15 — IV: velocidade",
        C="I: México — II: Sul — III: 25 — IV: velocidade",
        D="I: Peru — II: Sul — III: 25 — IV: pressão",
        E="I: México — II: Norte — III: 15 — IV: pressão",
    ), dependeFigura=False),
    6: dict(enunciado=r"""
Analisando os dados do número de visitantes ao Museu do Louvre, em milhões, assinale a alternativa que apresenta, correta e respectivamente, a moda e a mediana desse conjunto.
"""),
    13: dict(enunciado=r"""
Um artista cria uma cópia exata do vaso de cerâmica mencionado no texto. Para começar, ele decide pintar toda a área lateral externa desse vaso com tinta de urucum.

Para fazer essa tinta, ele usa uma receita própria que consiste em misturar, em um recipiente, 30 mL de azeite de oliva a 12 g de urucum em pó. A tintura obtida rende a pintura de uma área de 450 cm².

Considere que 1000 mL de azeite custe R\$ 60,00 e que 100 g de urucum em pó custe R\$ 2,00.

Assinale a alternativa que apresenta, corretamente, o custo com matéria-prima para a elaboração da receita de tinta de urucum na quantidade necessária para que o artista realize a pintura proposta. (Utilize $\pi = 3$)
"""),
    14: dict(enunciado=r"""
Um artesão quer criar miniaturas proporcionais ao vaso de cerâmica mencionado no texto para vender aos turistas.

Sabendo que o raio da base da miniatura é de 2 cm, o volume desta, em cm³, será de
""", alternativas=dict(A=r"$30\pi$.", B=r"$24\pi$.", C=r"$18\pi$.", D=r"$12\pi$.", E=r"$6\pi$.")),
    16: dict(alternativas=dict(A=r"$\mathrm{ZnO}$", B=r"$\mathrm{OZn}$", C=r"$\mathrm{MnO_2}$", D=r"$\mathrm{OFe}$", E=r"$\mathrm{ZrO}$")),
    19: dict(enunciado=r"""
A expressão “anos-luz” é utilizada em muitas representações artísticas, de tirinhas a quadros, de músicas a poemas entre outras. Entretanto, qual é, realmente, o valor <u>aproximado</u> de 1 ano-luz?

Adote: velocidade da luz **$c = 3{,}0 \times 10^{8}$ m/s** e **1 ano $= 3{,}2 \times 10^{7}$ s**.

Podemos afirmar que a resposta correta a essa pergunta é, aproximadamente,
""", alternativas=dict(
        A=r"$1{,}0 \times 10^{9}$ m/s.", B=r"$1{,}1 \times 10^{11}$ s.", C=r"$2{,}6 \times 10^{12}$ s.",
        D=r"$6{,}1 \times 10^{13}$ m.", E=r"$9{,}6 \times 10^{15}$ m.")),
    21: dict(enunciado=r"""
Analise a intervenção artística de Banksy.

(Figura: grafite em um muro com a frase “Follow your dreams”, sobre a qual aparece carimbada a palavra “Cancelled”; ao lado, um homem com balde e pincel.)

<small>&lt;https://tinyurl.com/4z2wpr4u&gt; Acesso em: 24.08.2023. Original colorido.</small>

A linguagem verbal e a não-verbal denotam que
"""),
    22: dict(figura=None, dependeFigura=False),
    26: dict(enunciado=r"""
A mandala é uma representação circular com diferentes padrões geométricos. Comum em diversas tradições espirituais e religiosas, a mandala expressa a conexão entre o homem e o universo. Entre outras formas de utilização, a pintura de mandalas é comumente usada como passatempo.

(Figura: mandala circular dividida em espaços delimitados por linhas — ver imagem original.)

Considere que, para pintar a mandala apresentada, uma pessoa tem, à sua disposição, somente as cores vermelho, azul, verde e amarelo. Cada espaço delimitado entre linhas, nessa mandala, será pintado com uma única cor, entre as disponíveis, e nenhum de seus espaços ficará sem ser colorido.

Ao fixar a mandala na posição indicada pela figura, assinale a alternativa que apresenta, corretamente, o número total de formas diferentes de pintá-la.
""", alternativas=dict(A=r"$4^{1}$", B=r"$4^{12}$", C=r"$4^{24}$", D=r"$4^{36}$", E=r"$4^{48}$"),
        dependeFigura=True, podeEmbaralhar=True,
        revisao=["A contagem de espaços depende da figura (ver original)."]),
    28: dict(enunciado=r"""
Não faltam opções de “rolês” na cidade de São Paulo, que está repleta de eventos culturais e artísticos durante o ano inteiro. São tantas opções que sites e jornais oferecem, semanalmente, dicas de passeios.

Suponha que um site tenha realizado uma pesquisa da qual foram compilados os quadros que mostram as classificações obtidas por 40 “rolês” paulistanos. Cada um desses “rolês” foi classificado apenas uma vez em cada quadro.

| Grau de Satisfação | N.º de “rolês” avaliados |
|---|---|
| ★★★★★ | 9 |
| ★★★★ | 14 |
| ★★★ | 10 |
| ★★ | 5 |
| ★ | 2 |

| Custo por pessoa | N.º de “rolês” avaliados |
|---|---|
| \$\$\$ (alto) | 3 |
| \$\$ (mediano) | 16 |
| \$ (baixo) | 9 |
| Gratuito | 12 |

Com base nessas informações, é correto afirmar que
""", dependeFigura=False),
    31: dict(enunciado=r"""
Leia o trecho da canção *Fotografia 3x4*, composta por Belchior.

(Trecho da letra — ver imagem original da questão.)

<small>&lt;https://tinyurl.com/54b3bvc8&gt; Acesso em: 13.08.2023. Adaptado.</small>

O trecho da canção retrata a
""", dependeFigura=True, revisao=["Letra de canção não transcrita: aparece na imagem original."]),
    32: dict(enunciado=r"""
As notas musicais são uma convenção, tal como as conhecemos, atribuídas ao monge italiano Guido D’Arezzo (992 – 1050).

Antes de iniciar uma apresentação, uma orquestra precisa ter todos os instrumentos afinados em uma mesma nota. Quem comanda essa afinação é o *spalla* (ajudante do Maestro), geralmente o 1º violinista. Para isso, ele toca o seu instrumento na nota musical que “guia” a peça a ser apresentada.

Em uma certa apresentação, o *spalla* tocou, como nota de referência de afinação, a mais aguda dentre as que estão representadas no gráfico.

**Gráfico de Frequência x Período** (ver figura: frequência em Hz no eixo vertical, de 200 a 500; período em ms no eixo horizontal; pontos rotulados Lá, Sol, Fá, Mi e Ré)

Assinale a alternativa que apresenta, corretamente, a nota tocada.
""", alternativas=dict(A="Ré", B="Mi", C="Fá", D="Sol", E="Lá"), dependeFigura=True),
    33: dict(enunciado=r"""
Leia o trecho da canção *O Pulso*, composta por Arnaldo Antunes, Marcelo Fromer e Tony Bellotto.

(Trecho da letra, com os versos numerados de 1 a 13 — ver imagem original da questão.)

<small>&lt;https://tinyurl.com/28dn845&gt; Acesso em: 21.08.2023. Adaptado.</small>

Sobre as doenças citadas no texto, é correto afirmar que
""", dependeFigura=True, revisao=["Letra de canção não transcrita: aparece na imagem original."]),
    42: dict(enunciado=r"""
O problema gerado pela liberação da água quente nos rios e nos oceanos é a alteração na quantidade de oxigênio dissolvido na água, uma vez que a solubilidade do oxigênio na água é inversamente proporcional à temperatura.

Diante disso, assinale a alternativa que apresenta corretamente o esboço do gráfico que mostra a solubilidade do oxigênio na água (mg/L) em função da temperatura (°C).

(As alternativas são gráficos com a solubilidade de O$_2$ (mg/L) no eixo vertical e T (°C) no eixo horizontal — ver imagem original.)
""", alternativas=dict(
        A="Gráfico de uma reta crescente.",
        B="Gráfico que cresce em linha reta e depois decresce em linha reta (forma de “Λ”).",
        C="Gráfico que decresce em linha reta e depois cresce em linha reta (forma de “V”).",
        D="Gráfico de uma curva decrescente, que diminui cada vez mais devagar.",
        E="Gráfico de uma reta horizontal (constante).",
    ), dependeFigura=True, revisao=["Alternativas são gráficos: descrição feita a partir da imagem."]),
    43: dict(enunciado=r"""
As Ciências e a Tecnologia têm um papel fundamental na evolução da sociedade. Elas estão presentes em todos os aspectos da vida, no compartilhamento de conhecimentos e na realização de experiências.

Com o objetivo de estudar a digestão de proteínas no corpo humano, foi realizado um experimento, utilizando quatro tubos de ensaio numerados, os quais continham soluções diferentes. Em cada um desses tubos, foi adicionado um pedaço de carne, que contém moléculas inteiras de proteínas.

Os tubos foram tampados e mantidos em banho-maria a 37 °C, em agitação constante.

Tubo 1: carne + solução aquosa de HCl 3,5 % + pepsina.
Tubo 2: carne + suco gástrico.
Tubo 3: carne + suco pancreático.
Tubo 4: carne + suco gástrico fervido.

Após o tempo necessário para a digestão enzimática da carne, fragmentos menores de proteínas dessa carne podem ser encontrados
"""),
    44: dict(enunciado=r"""
O futebol pode ser visto como uma arte que une a racionalidade com a emoção: um ponto de encontro para as multidões de praticantes e espectadores.

Suponha que um técnico de time de futebol tenha fixado em um quadro a escalação das jogadoras para três jogos amistosos programados. Desse quadro, reproduz-se um trecho, no qual é possível ver que, em cada um dos amistosos, 4 jogadoras são escaladas, sendo 2 delas zagueiras e 2 atacantes.

| 1º Amistoso | 2º Amistoso | 3º Amistoso |
|---|---|---|
| Lúcia | Sônia | Maria |
| Carol | Carol | Lúcia |
| Maria | Maria | Alice |
| Alice | Francisca | Sônia |

Sabendo que Francisca é atacante, é necessariamente correto afirmar que
""", alternativas=dict(B="Carol é zagueira."), figura="fig-q44", dependeFigura=False),
    45: dict(enunciado=r"""
Apesar de escasso, o circo com tenda, picadeiro, arquibancada e diversos artistas existe até hoje em várias partes do mundo, inclusive no Brasil.

Um de seus espetáculos mais famosos é realizado por um malabarista andando por uma “corda bamba” (elástica) esticada sobre o picadeiro. Com o intuito de provocar comoção na plateia, ao chegar próximo ao ponto central da corda, o artista finge uma queda e cai sentado na corda, fazendo-a sofrer uma deflexão máxima em relação ao ponto de equilíbrio

Na cena descrita, após o artista simular a queda, no instante em que a corda atinge a deflexão máxima, podemos afirmar corretamente que
"""),
    47: dict(enunciado=r"""
*Emojis* são elementos visuais que representam conceitos, emoções e objetos em forma de ícones e estão intrinsecamente ligados à cultura digital por facilitarem a comunicação on-line.

Equações matemáticas podem ser utilizadas para modelar fenômenos e situações.

Na imagem, o plano cartesiano ilustra o uso de 4 curvas para modelar um *emoji*. Por exemplo, a curva 2 (c2) é descrita pela função $y = x^2 - 8x + 18$, definida no intervalo real $[2\,;\,6]$.

(Figura: plano cartesiano com um círculo grande (c1), um círculo pequeno (c3) e duas parábolas (c2 e c4) formando um rosto — ver imagem original.)

Assinale a alternativa que apresenta, corretamente, a função correspondente à curva 4 (c4) e o intervalo real no qual ela deve ser definida.
""", alternativas=dict(
        A=r"$y = \dfrac{x^2}{4} - 8$, no intervalo $[-4\,;\,4]$",
        B=r"$y = \dfrac{x^2}{2} - 8$, no intervalo $[-4\,;\,4]$",
        C=r"$y = \dfrac{x^2}{4} - 8$, no intervalo $[-6\,;\,-4]$",
        D=r"$y = \dfrac{x^2}{2} - 8$, no intervalo $[-6\,;\,-4]$",
        E=r"$y = \dfrac{x^2}{4} - 8$, no intervalo $[-4\,;\,6]$",
    ), dependeFigura=True, revisao=["Funções e intervalos transcritos da tabela da imagem; conferir com “ver original”."]),
    50: dict(figura=None, dependeFigura=False, enunciado=r"""
“Sabe o senhor: sertão é onde o pensamento da gente se forma mais forte do que o poder do lugar”.

<small>ROSA, Guimarães. *Grande Sertão: veredas*. 12ª edição. São Paulo: Livraria J. Olímpio Editora, 1978. 22p.</small>

Para a Geografia, o Sertão também é o nome de uma sub-região do Nordeste brasileiro onde predomina o clima
"""),
    54: dict(enunciado=r"""
Analise a tirinha de *Calvin e Haroldo* (*Calvin and Hobbes*) do cartunista Bill Watterson.

(Tirinha — ver figura. 1º quadrinho: Calvin diz “What a day. I feel like I've been run over by a train.” 2º quadrinho: um trem passa por cima de Calvin (“KAPOW!”). 3º quadrinho: Calvin, caído, diz “I mean, now I feel like that.”, e o tigre Haroldo responde “See? You should always save hyperbole until you really need it.”)

<small>&lt;https://tinyurl.com/3zew9e7x&gt; Acesso em: 22.08.2023.</small>

O tigre aconselha o menino a
"""),
}

REDACAO = dict(
    tema="A importância da representatividade na Arte para a sociedade.",
    instrucao="A partir da coletânea apresentada, elabore um texto narrativo ou um texto dissertativo-argumentativo explorando o seguinte tema:",
    figura=None,
    coletanea=r"""
**Texto I**

A representatividade tem como fator a construção de subjetividade e identidade de grupos e indivíduos que integram a sociedade.

Isso significa que, por exemplo, quando uma mulher alcança o cargo mais alto do governo de um país, permite-se criar a subjetividade na identidade feminina de que outras mulheres também podem chegar lá. Da mesma forma, quando os programas televisivos alocam as atrizes negras como personagens com funções que servem às pessoas brancas, como trabalhadoras domésticas, também se cria – a partir de como são representadas – a subjetividade na população negra de que seu lugar é aquele.

<small>&lt;https://tinyurl.com/5xpn7psr&gt; Acesso em: 25.08.2023. Adaptado.</small>

**Texto II**

No Brasil, durante um longo tempo, manifestações da cultura afro-brasileira não faziam parte das imagens oficiais. Por isso, tenderam a permanecer invisíveis em suas histórias, tecnologias e personagens. A representação dominante foi sempre a de um país branco, em geral europeu, masculino e exoticamente negro ou mestiço.

<small>&lt;https://tinyurl.com/3e2v6m5e&gt; Acesso em: 25.08.2023. Adaptado.</small>

**Texto III**

“Desde 1500, com a chegada dos portugueses, há um preconceito enorme contra a gente, com os povos indígenas, falam que o indígena, quando usa o rap, ele perdeu a sua cultura. E, quando a gente mostra a nossa cultura, falam que o indígena é selvagem. Mas a gente vai continuar seguindo, mostrando nossa cultura, nossa arte e nossa tecnologia, que também é a nossa cultura!”, diz Owerá MC, rapper. São artistas como esse que lutam por representatividade no país e ainda encontram dificuldades ao adentrar na sociedade contemporânea. Mesmo com uma cultura rica em diversidades que compõem parte do Brasil, sua arte ainda é ignorada e, muitas vezes, silenciada.

<small>&lt;https://tinyurl.com/48dftnrc&gt; Acesso em: 12.09.2023. Adaptado.</small>

**Texto IV**

Em mais de 50 países ao redor do mundo, milhões de pessoas foram às salas de cinema para assistir à estreia de “A Pequena Sereia”. A produção do filme ganhou notoriedade quando foi anunciado que a atriz Halle Bailey viveria a protagonista Ariel: uma atriz negra emprestaria sua pele para viver uma princesa da Disney.

Além dos *haters*\* preocupados em ter suas memórias da infância prejudicadas pela cor de um ser que não existe, as reações que realmente importam também viralizaram: crianças negras se reconhecendo na tela. A constatação de que a beleza não mora apenas em corpos brancos – mesmo que sejam corpos de sereia. Os efeitos da falta de representatividade podem ser duradouros para crianças negras: baixa autoestima, limitação de aspirações, desconexão cultural. Essa ausência também traz efeitos negativos nas vidas de crianças brancas. Não serem expostas à diversidade contribui para a perpetuação de estereótipos e preconceitos, além de privar essas crianças de oportunidades de aprendizado sobre a história. Sem exposição à diversidade racial, fica mais difícil compreender estruturas de poder e privilégio.

<small>\*Hater(s): palavra inglesa usada para designar aqueles que odeiam; o(s) detrator(es).</small>

<small>&lt;https://tinyurl.com/3xvsbpd7&gt; Acesso em: 25.08.2023. Adaptado.</small>
""",
    orientacoes=r"""
- **Narração** – explore adequadamente os elementos desse gênero: fato(s), personagem(ns), tempo e lugar.
- **Dissertação** – selecione, organize e relacione os argumentos, fatos e opiniões para sustentar suas ideias e pontos de vista.

Ao elaborar seu texto: atribua um título; não o redija em versos; organize-o em parágrafos; empregue apenas a norma culta; não copie os textos da coletânea e da prova; faça um rascunho antes.
""",
)
