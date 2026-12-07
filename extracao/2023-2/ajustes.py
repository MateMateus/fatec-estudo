# Correções manuais de 2º sem 2023 (conferidas contra os recortes do PDF).
# Sem respostas: a alternativa correta vem só do gabarito oficial (Q39 anulada no gabarito retificado).

TOPICOS = {
    1: "Pré-história e evolução humana", 2: "Alimentação e saúde", 3: "Nutrição e interpretação de texto",
    4: "Sais minerais", 5: "Pressão e conversão de unidades", 6: "Interpretação de texto", 7: "Microbiologia (fermentação)",
    8: "Agropecuária no Brasil", 9: "Interpretação de texto", 10: "Conectivos e coesão", 11: "Brasil Colônia (açúcar)",
    12: "Geometria espacial (área de superfície)", 13: "Ondas eletromagnéticas (espectro visível)", 14: "Grandes Navegações e trocas",
    15: "Porcentagem", 16: "Estatística (média, moda e mediana)", 17: "Área do círculo", 18: "Sequências lógicas",
    19: "Escravidão e cultura afro-brasileira", 20: "Calendário e proporção", 21: "Conectivos e coesão", 22: "Interpretação de texto",
    23: "Botânica (adaptações)", 24: "Charge e linguagem não verbal", 25: "Crise do século XIV", 26: "Interpretação de texto",
    27: "Interpretação de infográfico", 28: "Vocabulário", 29: "Provérbios e semântica", 30: "Sistemas lineares (oferta e demanda)",
    31: "Fórmula molecular e proporção", 32: "Porcentagem em massa", 33: "pH e logaritmo", 34: "Algas e ecologia",
    35: "Princípio da casa dos pombos", 36: "Lipídios e porcentagem", 37: "Valor energético dos alimentos",
    38: "Lógica proposicional (negação)", 39: "Rótulo nutricional (inglês)", 40: "Calorimetria", 41: "Estrutura atômica (íons)",
    42: "Conservação de alimentos", 43: "Osmose", 44: "Enigma e vocabulário em inglês", 45: "Tecnologia no campo",
    46: "Solos (calagem)", 47: "Frequência (unidades)", 48: "Energia e unidades", 49: "Cinemática (velocidade média)",
    50: "Interpretação de texto", 51: "Ácidos graxos e Antiguidade", 52: "Clima e latitude no Brasil",
    53: "Lógica (quantificadores)", 54: "Quadrinhos e linguagem",
}

FIGURAS = {
    "fig-q05": None,   # era só a caixa "Considere"
    "fig-q32": None,   # caixa da tabela (transcrita)
    "fig-q36": None,   # caixa do texto com lacunas
    "fig-q41": None,   # caixa da tabela (transcrita)
}
OK_FIGURAS = ["fig-q12", "fig-q14", "fig-q24", "fig-q40", "fig-q44", "fig-q54", "fig-apoio-26-28", "fig-apoio-39-41"]
OK = [14, 24, 44]

APOIOS = {
    "15-17": dict(texto=r"""
Segundo estudiosos, pode ter sido em São Paulo que a pizza assumiu a cara de um prato familiar que pode servir mais de uma pessoa, sendo caracterizado, normalmente, como um disco de 35 cm de diâmetro; ao contrário da pizza de Nápoles, sua ancestral, que é um prato individual feito com um diâmetro médio de 28,5 cm.

O gráfico mostra as preferências dos paulistanos em relação à pizza.

**Gráfico: Cobertura de pizza predileta dos paulistanos** (gráfico de barras horizontais)

| Cobertura | Preferência |
|---|---|
| Quatro queijos | 24,3 % |
| Portuguesa | 17,7 % |
| Mussarela | 14,7 % |
| Calabresa | 14,7 % |
| Outras | 28,6 % |

<small>Fonte dos dados do gráfico: &lt;https://tinyurl.com/ymw3m7p7&gt; Acesso em: 05.03.2023.</small>
"""),
    "21-23": dict(texto=r"""
Foi um tempo difícil. Meu pai se referia àquele período **como** (I) a pior seca desde 1932. Aquele também foi o último ano em que vi uma plantação extensa de arroz naquelas terras. O arroz, dependente de água, foi o primeiro a secar com a estiagem. Depois secaram a cana, as vagens de feijão, os umbuzeiros, os pés de tomates, de quiabo e de abóbora. Havia uma reserva de grãos guardada em casa e no galpão da fazenda. Com a seca, veio o medo de que nos mandassem embora **por** (II) falta de trabalho. Depois veio o medo mais imediato da fome. Os grãos passaram a rarear, o feijão acabou antes do arroz, e do arroz restava muito pouco. Havia um razoável suprimento de farinha de mandioca que algumas famílias fabricavam e trocavam por outros alimentos. Agora, mais que antes, seguíamos quase todos os dias **para** (III) os rios para pescar, e a cada pescaria só conseguíamos capturar peixes cada vez menores, que só serviam para dar um gosto ao angu de farinha. (...)

Disputamos a palma com o gado da fazenda. Havia uma parcela de terra destinada ao seu plantio. O cacto **que** (IV) se destinava à nossa alimentação estava em nossos quintais. Quem não foi previdente em ter sua própria plantação de palma, que acabaria com o passar dos meses, tinha que contar com a solidariedade de um vizinho **para** (V) garantir o cortado na mesa, guisado no azeite de dendê.

<small>Vieira Jr., Itamar. *Torto arado*. Todavia, pp. 67-68. [versão e-reader]. Adaptado.</small>
"""),
    "26-28": dict(texto=r"""
**What is hunger?**

Hunger is an uncomfortable or painful physical sensation caused by insufficient consumption of dietary energy. It becomes chronic when the person does not consume a sufficient amount of calories (dietary energy) on a regular basis to lead a normal, active and healthy life. For decades, Food and Agriculture Organization (FAO) has used the *Prevalence of Undernourishment* indicator to estimate the extent of hunger in the world, thus “hunger” may also be referred to as *undernourishment*.

**What is food insecurity?**

**A person is food insecure when they lack regular access to enough safe and nutritious food** for normal growth and development and an active and healthy life. This may be due to unavailability of food and/or lack of resources to obtain food. Food insecurity can be experienced at different levels of severity. FAO measures food insecurity using the Food Insecurity Experience Scale (FIES) shown below:

**FOOD INSECURITY BASED ON THE FIES: WHAT DOES IT MEAN?** (infográfico — ver figura)

- Escala, da esquerda para a direita: *Uncertainty regarding ability to obtain food.* → *Compromising on food quality and variety.* → *Reducing food quantity, skipping meals.* → *No food for a day or more.*
- **FOOD SECURITY TO MILD FOOD INSECURITY**
- **MODERATE FOOD INSECURITY** — This person has: insufficient money or resources for a healthy diet; uncertainty about the ability to obtain food; probably skipped meals or run out of food occasionally.
- **SEVERE FOOD INSECURITY** — This person has: run out of food; gone an entire day without eating at times during the year.

<small>Fonte de dados: &lt;https://tinyurl.com/4hbsa9yr&gt; Acesso em: 04.03.2023.</small>
"""),
    "36-37": dict(texto=r"""
No Brasil, a Instrução Normativa − IN Nº 95, de 8 de outubro de 2020, estabelece os requisitos técnicos para declaração da rotulagem nutricional nos alimentos embalados. Estão presentes, nos anexos desta resolução, os valores diários de referência de nutrientes de declaração obrigatória, apresentados parcialmente na tabela 1. Esses valores indicam a quantidade máxima recomendada de ingestão de um determinado nutriente em um dia.

A tabela 2 apresenta os valores nutricionais de uma porção do milho painço.

**Tabela 1**: Valores diários de referência de nutrientes – IN nº 75

| Nutriente | Valor diário |
|---|---|
| Carboidratos | 300 g |
| Proteínas | 50 g |
| Gorduras Totais | 65 g |

**Tabela 2**: Milho painço – porção de 45 g

| Nutriente | Quantidade |
|---|---|
| Carboidratos | 30 g |
| Proteínas | 5,4 g |
| Gorduras Totais | 1,8 g |
"""),
    "39-41": dict(texto=r"""
**Sample Label for Frozen Lasagna** (rótulo nutricional em inglês — ver figura)

<small>Fontes dos dados: &lt;https://tinyurl.com/bp7b85js&gt; Acesso em: 04.03.2023.</small>

Itens numerados no rótulo:

1. Serving Information
2. Calories
3. Quick Guide to percent Daily Value (% DV) — 5 % or less is **low**; 20 % or less is **high**
4. Nutrients
"""),
    "48-49": dict(texto=r"""
Para se aprofundar nos estudos, um estudante do curso de Análise e Desenvolvimento de Sistemas da FATEC resolve testar uma ferramenta de Inteligência Artificial (IA) interativa, pré-treinada e geradora de respostas. Ele pede à IA que elabore um exercício de Física que envolve sustentabilidade e entrega de comida.

A IA, então, retorna para o estudante um determinado enunciado cujas informações são apresentadas no quadro.

- Tempo médio percorrido para a entrega: t = 15 minutos = 900 segundos
- Velocidade escalar média da moto elétrica do entregador: v = 10 m/s
- Carga elétrica da bateria da moto: Q = 20 kWh
"""),
}

SUBST = {
    5: dict(enunciado=r"""
Durante a mastigação de um alimento sólido, os dentes molares de uma pessoa adulta podem exercer uma pressão aproximada de 5 kgf/cm² sobre o alimento.

Sabendo que **kgf/cm²** equivale à unidade de medida **bar**, assinale a alternativa que apresenta corretamente a pressão exercida pelos molares de uma pessoa adulta em **N/m²** (ou **Pa**).

*Considere: 1 bar = 100 000 Pa*
""", alternativas=dict(A=r"$5{,}0 \times 10^{6}$", B=r"$5{,}0 \times 10^{5}$", C=r"$5{,}0 \times 10^{4}$",
                       D=r"$1{,}0 \times 10^{5}$", E=r"$1{,}0 \times 10^{6}$"), figura=None, dependeFigura=False),
    12: dict(enunciado=r"""
No comércio de alimentação, a embalagem compõe a identidade visual do produto. Um exemplo disso é a clássica caixinha de entrega de comida chinesa.

A figura apresenta a vista lateral, a vista da parte inferior e a vista da parte superior desse tipo de embalagem: vista lateral — trapézio isósceles (lado oblíquo de 13 cm); vista da parte inferior — quadrado de lado 10 cm; vista da parte superior — quadrado de lado 20 cm (ver figura).

Leia o texto e assinale a alternativa cujos termos completam, correta e respectivamente, as lacunas.

> Com base nas vistas fornecidas, é correto afirmar que a embalagem tem o formato de um \_\_\_**( I )**\_\_\_, e que a área total de material necessário para a confeccionar pode ser estimada em cerca de \_\_\_**( II )**\_\_\_ cm², sem levar em consideração as dobras de fechamento e de colagem.
""", alternativas=dict(A="I: prisma — II: 680", B="I: tronco de pirâmide — II: 680", C="I: prisma — II: 1220",
                       D="I: tronco de pirâmide — II: 1220", E="I: prisma — II: 1280")),
    13: dict(enunciado=r"""
Três ex-alunas de marketing da FATEC montam um ensaio fotográfico com algumas frutas. Para isso, utilizam uma lâmpada de LED como iluminação de apoio. Essa lâmpada de LED tem um dispositivo eletrônico que permite controlar a emissão de luz em diferentes comprimentos de onda, apresentados em angström (Å), e diferentes frequências, apresentadas em terahertz, conforme apresentado no quadro.

| Cor | Faixa de comprimento de onda “λ” (Å) | Faixa de frequência “f” (THz) |
|---|---|---|
| Violeta | $3\,900 \le \lambda < 4\,500$ | $769 \ge f > 665$ |
| Anil | $4\,500 \le \lambda < 4\,550$ | $665 \ge f > 659$ |
| Azul | $4\,550 \le \lambda < 4\,920$ | $659 \ge f > 610$ |
| Verde | $4\,920 \le \lambda < 5\,770$ | $610 \ge f > 520$ |
| Amarelo | $5\,770 \le \lambda < 5\,970$ | $520 \ge f > 503$ |
| Alaranjado | $5\,970 \le \lambda < 6\,220$ | $503 \ge f > 482$ |
| Vermelho | $6\,220 \le \lambda \le 7\,800$ | $482 \ge f \ge 384$ |

Para esse ensaio fotográfico, as alunas selecionaram separadamente morangos, bananas e limões maduros. Além disso, elas restringiram a variação de cores da luz da lâmpada de LED para realçar as cores apenas desses alimentos nas imagens produzidas.

Assim, podemos afirmar corretamente que, durante a produção das diferentes imagens, a lâmpada emitiu ondas eletromagnéticas que
""", alternativas=dict(C="oscilavam na faixa de 4 920 Å a 7 800 Å.", D="estavam na faixa de 3 900 Å a 5 970 Å.",
                       E="giravam na faixa de 384 THz a 3 900 Å."), dependeFigura=False),
    17: dict(enunciado=r"""
Ao se comparar a área de um disco de pizza de São Paulo à área de um disco de pizza de Nápoles, percebemos que o primeiro excede o segundo.

Adotando $\pi = 3$, é possível concluir corretamente que a diferença entre as áreas calculadas é, em cm², aproximadamente, de
"""),
    18: dict(enunciado=r"""
Em uma feira livre, um cliente percebeu que os feirantes organizaram suas barracas numerando-as.

Na primeira barraca, era comercializada banana; na segunda, vendia-se coco; a terceira ainda estava sendo montada; na quarta, negociavam-se especiarias; e, na quinta, revendiam-se flores.

Considere que as barracas, nessa feira, distribuíram os produtos comercializados seguindo uma sequência lógica e que nenhuma barraca vende o mesmo produto que a outra.

É correto afirmar que, dentre as opções relacionadas nas alternativas e obedecendo a sequência lógica mencionada, os produtos que poderiam ser comercializados pela terceira barraca são
"""),
    24: dict(enunciado=r"""
Analise a charge. (Charge — ver figura.)

<small>&lt;https://tinyurl.com/y2c99r6m&gt; Acesso em: 10.03.2023. Original colorido.</small>

A charge utiliza a linguagem verbal e não verbal na construção de uma
"""),
    29: dict(enunciado=r"""
Leia os provérbios.

I. Resto de uns, comida de outros.
II. Quando a comida tarda, a fome é boa mostarda.
III. O amor morre mais de indigestão do que de fome.
IV. A fome é o melhor tempero.
V. A fome faz sair o lobo do covil.

Analisando-os, pode concluir-se corretamente que
"""),
    30: dict(enunciado=r"""
Considere que:

- oferta é a quantidade de um produto que está disponível para compra, e
- demanda é a quantidade desse mesmo produto que os consumidores estão dispostos a comprar.

Uma pesquisa de mercado definiu duas equações que descrevem matematicamente a oferta e a demanda por um determinado produto:

- a equação de oferta determinada foi $q_o = 3p + 50$ e relaciona o número de unidades ($q_o$) que vendedores estão dispostos a comercializar em função do preço ($p$), em reais, desse produto; e
- a equação de demanda foi descrita pela expressão por $q_d = -2p + 500$ que relaciona o número de unidades ($q_d$) que consumidores estão propensos a adquirir em função do mesmo preço ($p$), em reais, desse produto.

O preço que iguala a quantidade ofertada e a quantidade demandada de um produto é denominado preço de equilíbrio de mercado, ou seja, quando $q_o$ e $q_d$ se igualam.

Assinale a alternativa que apresenta, correta e respectivamente, o preço de equilíbrio de mercado do produto e sua quantidade nessa situação.
"""),
    31: dict(enunciado=r"""
Um dos componentes do café é a cafeína (fórmula: $\mathrm{C_8H_{10}N_4O_2}$), cuja ingestão diária de 9,9 g é letal para adultos. Considere que um adulto ingere diariamente ***n*** xícaras de café e que cada xícara contém 180 mg de cafeína.

Com base no texto, é correto afirmar que o número de elementos químicos presentes na molécula de cafeína e o valor mínimo de ***n***, para que a dose letal seja atingida, são, respectivamente,
"""),
    32: dict(enunciado=r"""
O quadro relaciona algumas variedades de café à quantidade de cafeína contida em cada uma.

| Variedade de café | Quantidade média de cafeína no café em porcentagem em massa (%) |
|---|---|
| *Coffea arabica* | 1,1 |
| *Coffea excelsa* | 1,9 |
| *Coffea liberica* | 2,1 |
| *Coffea canephora* | 2,2 |
| *Coffea robusta* | 2,4 |

Considere que uma variedade de café de massa 500 g foi analisada e apresentou 11 g de cafeína.

Com base no quadro fornecido, é correto afirmar que a variedade de café analisada é
""", alternativas=dict(A="*Coffea arabica*.", B="*Coffea excelsa*.", C="*Coffea liberica*.", D="*Coffea canephora*.",
                       E="*Coffea robusta*."), figura=None, dependeFigura=False),
    33: dict(enunciado=r"""
A acidez é uma das características usadas para determinar a qualidade dos diferentes tipos de café. Para definir a acidez dessa bebida, pode-se usar o pH, denominado potencial hidrogeniônico.

A escala apresenta valores aproximados do pH de diversos materiais a 25 °C.

**Escala de pH** (ver figura)

| Material | Limão | Tomate | Abacaxi | Leite | Água pura | Ovo | Bicarbonato de Sódio | Antiácidos | Solução amoniacal | Sabão |
|---|---|---|---|---|---|---|---|---|---|---|
| pH | 3,0 | 4,0 | 5,0 | 6,0 | 7,0 | 8,0 | 9,0 | 10,0 | 11,0 | 12,0 |

Considere que:

- $\mathrm{pH} = -\log[\mathrm{H^+}]$, sendo $[\mathrm{H^+}]$ a concentração em mol/L dos íons $[\mathrm{H^+}]$ em solução aquosa
- $[\mathrm{H^+}] = 10^{-\mathrm{pH}}$

Por exemplo: o ovo tem caráter básico, pois apresenta pH = 8,0. Logo, a $[\mathrm{H^+}] = 10^{-8}$ mol/L.

Analisando duas amostras de café A e B, constatou-se que a amostra A apresenta $[\mathrm{H^+}] = 10^{-4{,}8}$ mol/L, enquanto a amostra B apresenta $[\mathrm{H^+}] = 10^{-4}$ mol/L.

Diante do exposto, pode-se concluir corretamente que a amostra
""", dependeFigura=True),
    34: dict(enunciado=r"""
As algas podem ser encontradas nos mais variados ambientes, como em oceanos, rios, lagos e até em troncos de árvores onde se associam com outros seres vivos para garantir a sua sobrevivência. Elas são utilizadas na fabricação de bebidas, tintas, fertilizantes, rações para animais, cosméticos e outros produtos. Na alimentação, as algas são consideradas alimentos funcionais, pois são fontes de minerais, de vitaminas, de ácidos graxos ômega-3 e de fibras alimentares solúveis, além de compostos bioativos com potencial efeito na saúde.

No setor agroalimentar, o cultivo das algas oceânicas oferece uma série de vantagens sobre plantas terrestres, pois

- as algas crescem e se multiplicam rapidamente;
- não precisam de fertilizantes artificiais, já que absorvem nutrientes resultantes da decomposição de matéria orgânica existente na água;
- absorvem, por meio da fotossíntese, o dióxido de carbono da água, sendo uma das principais fontes do gás oxigênio presente na atmosfera; e
- ajudam a combater a acidificação dos oceanos.

Umas das preocupações com o aumento do consumo das algas é a possibilidade de elas acumularem metais pesados, presentes no ambiente aquático contaminado, e que são altamente tóxicos para os organismos, como arsênio, chumbo, cádmio e mercúrio.

Baseado no texto, é correto afirmar que
"""),
    35: dict(enunciado=r"""
Em uma cesta básica, há 10 itens:

- 4 tipos de grãos (feijão, arroz, milho e lentilha);
- 3 tipos de farináceos (fubá, farinha de trigo e farinha de mandioca);
- 2 doces (gelatina e goiabada); e
- 1 sal.

É correto afirmar que, se uma pessoa retirar, ao acaso e sem olhar, apenas
"""),
    36: dict(enunciado=r"""
Leia o texto e assinale a alternativa cujos termos completam, correta e respectivamente, as lacunas.

> Ao consumir uma porção de milho painço, uma pessoa ingere substâncias relacionadas ao armazenamento de energia, \_\_\_**( I )**\_\_\_, que agem como um importante isolante térmico. Nessa porção, elas correspondem a, aproximadamente, \_\_\_**( II )**\_\_\_ % do total diário recomendado.
""", alternativas=dict(A="I: Proteínas — II: 10,8", B="I: Carboidratos — II: 10,0", C="I: Gorduras — II: 10,8",
                       D="I: Carboidratos — II: 2,8", E="I: Gorduras — II: 2,8"), figura=None, dependeFigura=False),
    40: dict(enunciado=r"""
Em uma tabela nutricional, como a apresentada, a quantidade de energia expressa em calorias é obtida, experimentalmente, utilizando-se um recipiente denominado “calorímetro de combustão” (figura).

<small>Fig. – Calorímetro de Combustão</small>

Para que isso ocorra, uma certa amostra do alimento (ou seja, uma massa) entra em combustão dentro de uma cápsula fechada, imersa em um recipiente termicamente isolado, o qual contém um termômetro e uma determinada massa de água pura. Durante a combustão há transferência de energia para a água (calor). Consequentemente, observa-se a variação de temperatura da água por meio dos dados do calor específico (c) da água, de sua massa (m), sendo possível prever a quantidade (Q) de energia trocada.

Suponha que, para a construção da tabela nutricional apresentada, o experimento foi montado utilizando uma massa de água pura que é igual à massa da porção do alimento da tabela.

Considerando as informações descritas e os dados contidos na tabela nutricional, assinale a alternativa que apresenta, correta e aproximadamente, a variação de temperatura ($\Delta\theta$), em °C, observada no termômetro.

Lembre-se de que: $Q = m \cdot c \cdot \Delta\theta$ e $c_{\mathrm{H_2O}} = 1$ cal/g·°C
""", alternativas=dict(A="1,50", B="1,23", C="1,00", D="0,81", E="0,60")),
    41: dict(enunciado=r"""
A lasanha apresenta, em sua composição, os cátions sódio ($\mathrm{Na^+}$), cálcio ($\mathrm{Ca^{2+}}$), ferro ($\mathrm{Fe^{3+}}$) e potássio ($\mathrm{K^+}$).

Considere que

| Elemento Químico | Número Atômico (Z) | Número de massa (A) |
|---|---|---|
| Na | 11 | 23 |
| Ca | 20 | 40 |
| Fe | 26 | 56 |
| K | 19 | 40 |

A respeito desses cátions, é correto afirmar que
""", alternativas=dict(
        A=r"o número de elétrons do $\mathrm{Ca^{2+}}$ é o mesmo do $\mathrm{K^+}$.",
        B=r"o número de nêutrons do $\mathrm{Fe^{3+}}$ é 29.",
        C=r"o número de elétrons do $\mathrm{Na^+}$ é 11.",
        D=r"o número de massa do $\mathrm{K^+}$ é 19.",
        E=r"o número atômico do $\mathrm{Ca^{2+}}$ é o mesmo do $\mathrm{K^+}$.",
    ), figura=None, dependeFigura=False),
    51: dict(enunciado=r"""
O azeite de oliva é um óleo extraído da polpa da azeitona, que é um fruto oriundo da oliveira. As oliveiras são árvores cultivadas desde aproximadamente 3 500 a.C.. Egípcios, gregos e romanos utilizaram o azeite não apenas como alimento, mas também como combustível em lamparinas e como oferendas em rituais.

No azeite de oliva, encontramos diversos tipos de ácidos graxos insaturados.

Ácidos graxos insaturados são ácidos carboxílicos de cadeia longa que apresentam ligação dupla (insaturação) entre átomos de carbono.

O principal ácido graxo insaturado encontrado no azeite é o ácido oleico, cuja fórmula estrutural apresenta:

- 18 átomos de carbono; e
- uma insaturação entre os carbonos 9 e 10, contados a partir do átomo de carbono que está localizado na ponta da cadeia e que está ligado aos átomos de oxigênio.

Com base no texto, assinale a alternativa que apresenta corretamente o período histórico mencionado no texto e a fórmula estrutural do ácido oleico.

(No original as cadeias aparecem escritas por extenso; aqui, em notação condensada — ver imagem original.)
""", alternativas=dict(
        A=r"Idade Antiga — $\mathrm{CH_3{-}(CH_2)_7{-}CH{=}CH{-}(CH_2)_7{-}COOH}$",
        B=r"Idade Antiga — $\mathrm{CH_3{-}CH{=}CH{-}(CH_2)_{14}{-}COOH}$",
        C=r"Idade Antiga — $\mathrm{CH_3{-}(CH_2)_5{-}CH{=}CH{-}(CH_2)_7{-}COOH}$",
        D=r"Idade Média — $\mathrm{CH_3{-}(CH_2)_6{-}CH{=}CH{-}(CH_2)_6{-}COOH}$",
        E=r"Idade Média — $\mathrm{CH_3{-}(CH_2)_7{-}CH{=}CH{-}(CH_2)_7{-}COOH}$",
    ), dependeFigura=True,
        revisao=["Cadeias carbônicas reescritas em notação condensada a partir da camada de texto do PDF; conferir com “ver original”."]),
    53: dict(enunciado=r"""
Em uma barraca de feira, há estas frutas: jaca, jabuticaba, morango e manga. Elas podem ser grandes ou pequenas, doces ou azedas. Sobre elas, pode constatar-se que:

- toda jaca é grande;
- algumas frutas pequenas são jabuticabas;
- alguns morangos são azedos;
- nenhuma fruta azeda é uma jabuticaba;
- toda manga é doce; e
- toda fruta grande é doce.

Com base nessas informações, assinale a alternativa correta.
"""),
    54: dict(enunciado=r"""
Leia os quadrinhos.

(Quadrinhos — ver figura. 1º: um homem, lendo jornal, diz à mulher que descasca um pêssego: “Num descasca não, criatura! A casca do pêssego é fonte de fibras.” 2º: ele aponta para a maçã que ela descasca: “Olhaí o desperdício! É na casca da maçã que fica a maior parte das vitaminas!” 3º: ele se aproxima enquanto ela descasca uma pera: “Psiu! Sabia que a casca da pera é cheinha de antioxidantes?” 4º: ela, descascando um abacaxi, responde irritada: “Se abrir a boca, te faço engolir essa casca.”)

<small>&lt;https://tinyurl.com/5ac5mb46&gt; Acesso em: 10.03.2023. Original colorido.</small>

Analisando os quadrinhos, pode concluir-se corretamente que
"""),
}

REDACAO = dict(
    tema="Como combater a insegurança alimentar no Brasil?",
    instrucao="A partir da coletânea apresentada, elabore um texto narrativo ou um texto dissertativo-argumentativo explorando o seguinte tema:",
    figura=None,
    coletanea=r"""
**TEXTO I**

Segundo dados do Instituto Brasileiro de Geografia e Estatística (IBGE), entre 2013 e 2018, a insegurança alimentar grave\* teve um crescimento anual de 8,0 %. Além disso, os resultados de uma pesquisa, realizada entre setembro e novembro de 2020, mostram que 116,8 milhões de brasileiros não tinham acesso pleno e permanente a alimentos e, desses, 19,1 milhões (9 % da população) estavam passando fome, número que aumentou em 2022 para 33,1 milhões.

<small>&lt;https://tinyurl.com/3c453yum&gt; Acesso em: 31.03.2023. Adaptado.</small>

\*Insegurança alimentar grave, segundo IBGE, é ruptura nos padrões de alimentação resultante da falta de alimentos entre todos os moradores de um domicílio, incluindo as crianças.

<small>&lt;https://tinyurl.com/2nx8rupv&gt; Acesso em: 31.03.2023. Adaptado.</small>

**TEXTO II**

Para o diretor executivo do Instituto Brasileiro de Análises Sociais (IBASE), o motivo de existir fome em um país que é um dos maiores produtores do mundo é a escolha política. O Brasil privilegia a produção de alimentos destinados à exportação por serem mais lucrativos e desconsidera a produção para consumo interno, que é menos rentável.

<small>&lt;https://tinyurl.com/yc3fh9yc&gt; Acesso em: 30.03.2023. Adaptado.</small>

**TEXTO III**

O Brasil é hoje o segundo maior exportador de alimentos, atrás apenas dos Estados Unidos. O Brasil ampliou sua produção de grãos em 500 %, nas últimas quatro décadas, com um aumento de apenas 70 % na área plantada.

<small>&lt;https://tinyurl.com/m4use7ue&gt; Acesso em: 10.03.2023. Adaptado.</small>

**TEXTO IV**

A Organização das Nações Unidas para a Alimentação e Agricultura (FAO) indica algumas medidas para combater a fome no mundo. Entre elas, estão a integração de políticas humanitárias em áreas de conflito; a ampliação da proteção dos sistemas alimentares, como a produção de pequenos agricultores; a prevenção às mudanças climáticas; e o fortalecimento de programas econômicos voltados a pessoas em situação de vulnerabilidade.

Além desses objetivos, evitar o desperdício de alimentos também é uma forma apontada para diminuir o problema. De acordo com a FAO, um terço dos alimentos produzidos são desperdiçados diariamente, reforçando os cenários de insegurança alimentar.

<small>&lt;https://tinyurl.com/7ven336t&gt; Acesso em: 10.03.2023.</small>
""",
    orientacoes=r"""
- **Narração** – explore adequadamente os elementos desse gênero: fato(s), personagem(ns), tempo e lugar.
- **Dissertação** – selecione, organize e relacione os argumentos, fatos e opiniões para sustentar suas ideias e pontos de vista.

Ao elaborar seu texto: atribua um título; não o redija em versos; organize-o em parágrafos; empregue apenas a norma culta; não copie os textos da coletânea e da prova; faça um rascunho antes.
""",
)
