# Fonte revisada manualmente — Vestibular Fatec 2º sem/2024 (Exame 30/06/2024)
# Texto conferido contra o PDF (rascunho.json + recortes). Markdown + LaTeX ($...$).
# NÃO contém respostas: a alternativa correta e a disciplina vêm do gabarito oficial
# (provas/2024-2_gabarito.pdf) no momento da montagem (scripts/montar.py).

EDICAO = "2024-2"
ROTULO = "2º sem 2024"
EXAME = "2024-06-30"

# Recortes de figuras: (página 1-based, x0, y0, x1, y1) em pontos do PDF
FIGURAS = {
    "fig-q01": (2, 30, 58, 540, 364),
    "fig-apoio-15-18": (7, 180, 272, 420, 498),
    "fig-q23": (10, 30, 98, 545, 328),
    "fig-apoio-34-35": (14, 120, 75, 520, 335),
    "fig-q36": (15, 36, 216, 559, 471),
    "fig-q42": (17, 110, 412, 450, 596),
    "fig-q48": (20, 30, 58, 278, 372),
    "fig-redacao": (22, 195, 558, 377, 705),
}

APOIOS = {
    "02-03": dict(questoes=[2, 3], texto=r"""
A expressão América Latina está mais associada a questões econômicas e sociais dos países que a compõem do que a um aspecto meramente territorial. Não se trata de um continente, mas, sim, de uma alusão aos 20 países da América colonizados, principalmente, por Espanha e Portugal. Territorialmente, compreende quase toda a América do Sul e Central, mais especificamente: Argentina, Bolívia, Brasil, Chile, Colômbia, Costa Rica, Cuba, El Salvador, Equador, Guatemala, Haiti, Honduras, Nicarágua, Panamá, Paraguai, Peru, República Dominicana, Uruguai e Venezuela. O México, localizado na América do Norte, também a integra. Países como Guiana, Suriname, Jamaica e Belize não a integram.

<small>RODRIGUES, L. S. Topônimos latino-americanos: um estudo etimológico. In: *Revista de Estudos de Linguagem*. Vol. 26, n.º 3. Belo Horizonte: UFMG, pp.1031-1055. Adaptado.</small>
"""),
    "06-08": dict(questoes=[6, 7, 8], texto=r"""
O Canal do Panamá é uma construção de aproximadamente 82 km de comprimento, criado para facilitar o comércio marítimo mundial pela ligação dos oceanos Pacífico e Atlântico. O canal permite que os navios evitem a longa rota de, aproximadamente, 19 000 km, que passa pelo Cabo Horn. Essa trajetória ocorre em torno da ponta mais meridional do continente americano, onde ventos fortes, correntes marítimas frias e icebergs fazem dessas águas uma das mais difíceis do mundo para navegação. Durante a realização da obra do canal, devido a uma diferença de nível entre o continente e os oceanos mencionados, foi necessária a construção de diversas eclusas e comportas. Para atravessar esse canal, um navio pode levar entre 6 e 10 horas.

A França iniciou a construção do canal em 1881, e a abandonou em 1889. Entretanto, para alcançar seus interesses geopolíticos e econômicos, os Estados Unidos incentivaram a independência do Panamá em relação à Colômbia. Após esse evento, de 1903 a 1914, os Estados Unidos concluíram a obra e controlaram o canal até 1999, quando a administração foi transferida para o Panamá.

<small>&lt;http://tinyurl.com/ysw4r7b3&gt; Acesso em: 23.01.2024. Adaptado.</small>
"""),
    "09-11": dict(questoes=[9, 10, 11], texto=r"""
A Comissão Econômica para a América Latina e o Caribe (CEPAL) apresentou, em seu último relatório anual, as projeções atualizadas para o crescimento do PIB dos países da região da América Latina e do Caribe.

A tabela apresenta essas projeções para alguns dos países dessa região.

| País | Crescimento do PIB (%) — Ano de 2023 | Crescimento do PIB (%) — Ano de 2024 |
|---|---:|---:|
| Argentina | −2,5 | −1,0 |
| Brasil | 3,0 | 1,6 |
| Costa Rica | 4,9 | 3,8 |
| El Salvador | 2,3 | 2,0 |
| Haiti | −1,8 | 1,0 |
| Jamaica | 2,1 | 1,9 |
| México | 3,6 | 2,5 |
| Panamá | 6,1 | 4,2 |
| Peru | 0,3 | 2,4 |
| Suriname | 2,0 | 3,0 |
| Uruguai | 1,0 | 3,2 |
| Venezuela | 3,0 | 4,0 |

<small>Fonte dos dados: &lt;http://tinyurl.com/3nejy632&gt; Acesso em: 12.01.2024.</small>
"""),
    "13-14": dict(questoes=[13, 14], texto=r"""
**Latin America in 2024**

*Despite mediocre growth, political risk is declining and cautious optimism is increasingly warranted.*

SÃO PAULO – Despite a challenging macroeconomic and geopolitical scenario, 2023 was not a bad year for Latin America. Throughout the past twelve months, a cautiously optimistic outlook among analysts has become increasingly common. Economic growth in 2023 is expected to end up at 2.2 % – somewhat better than the 1.7 % initially projected, but still below the global average of 3.2 %. Most analysts expect growth to decline slightly to 1.9 % this year, too little to decisively overcome the deep-seated public discontent that has been so prevalent across Latin America in recent years.

<small>&lt;https://tinyurl.com/2zpnfdct&gt; Acesso em: 16.01.2024. Adaptado.</small>
"""),
    "15-18": dict(questoes=[15, 16, 17, 18], figura="fig-apoio-15-18", texto=r"""
No extremo sul do Chile, foi inaugurada, em 2022, a primeira planta industrial do mundo para produção de combustíveis ecológicos. O processo utiliza dois recursos: o vento e a água, que são abundantes na região.

O vento é responsável pela geração de energia elétrica limpa fornecida à usina. Essa energia é utilizada a fim de realizar a eletrólise da água para obtenção de hidrogênio, substância usada na produção do combustível sintético (denominado *e-fuel*).

Uma estação aspira o ar atmosférico e separa o dióxido de carbono dos demais componentes do ar. Por meio de pressurizadores, condensadores e filtros, o CO$_2$ é armazenado no estado líquido. Feito isso, o próximo passo é reagir o CO$_2$ com o hidrogênio, gerando o metanol sintético que, refinado, resulta na gasolina sintética, conforme o esquema.

**PRODUÇÃO DE GASOLINA SINTÉTICA** (ver figura)

- água → H$_2$; ar → (I) → CO$_2$ (líquido)
- (II) $x\,\mathrm{CO_2} + y\,\mathrm{H_2} \rightarrow 1\,\mathrm{CH_3OH} + 1\,\mathrm{H_2O}$
- Metanol Sintético (CH$_3$OH) → Gasolina Sintética → Combustão incompleta: CO / Combustão completa: CO$_2$ (reaproveitamento na produção de metanol)

<small>Fonte dos dados: &lt;http://tinyurl.com/2p853jje&gt; Acesso em: 23.01.2024.</small>
"""),
    "26-27": dict(questoes=[26, 27], texto=r"""
Leia uma passagem da obra *O Livro dos Abraços*, de Eduardo Galeano, escritor uruguaio que retratou a América Latina entre as décadas de 1970 e 1980.

> A tevê dispara imagens que reproduzem o sistema e as vozes que lhe fazem eco; e não há canto do mundo que ela não alcance. O planeta inteiro é um vasto subúrbio de Dallas. Nós comemos emoções importadas como se fossem salsichas em lata, enquanto os jovens filhos da televisão, treinados para contemplar a vida em vez de fazê-la, sacodem os ombros.
>
> Na América Latina, a liberdade de expressão consiste no direito ao resmungo em algum rádio ou em jornais de escassa circulação. Os livros não precisam ser proibidos pela polícia: os preços já os proíbem.
"""),
    "28-30": dict(questoes=[28, 29, 30], texto=r"""
Em 1977, o Centro Médico Especializado de Ciudad Juárez adquiriu um equipamento médico para diagnóstico que continha material radioativo. Após seis anos, um técnico de manutenção, inadvertidamente, desmontou parte desse equipamento e extraiu de lá uma peça em cujo interior havia 6 mil grânulos do radioisótopo cobalto-60.

Os grânulos desse radioisótopo são minúsculos e podem ser descritos como cilindros circulares retos que possuem diâmetro e altura com a mesma medida de 1,0 mm. Todavia, mesmo pequenos, esses grânulos representam uma fonte de radioatividade cuja meia vida é estimada em 5 anos.

Aparentemente, o objetivo do técnico era vender as peças da unidade de tratamento como sucata. No entanto, a maneira como o dispositivo foi perfurado e transportado fez com que uma quantidade indefinida de grânulos fosse espalhada na caminhonete usada, nos demais veículos comerciais e até em ruas de Ciudad Juárez.

Esse é um dos maiores incidentes nucleares registrado nas Américas.

<small>Fonte dos dados: &lt;http://tinyurl.com/ym4uh6su&gt; e &lt;http://tinyurl.com/bddbw4y6&gt; Acesso em: 10.01.2024. Adaptado.</small>
"""),
    "34-35": dict(questoes=[34, 35], figura="fig-apoio-34-35", texto=r"""
**Texto I** (figura: mapa desenhado à mão da América do Sul, invertido)

<small>&lt;http://tinyurl.com/uptfzk7z&gt; Acesso em: 16.02.2024.</small>

**Texto II**

Este não é um mapa como os convencionais, **que** costumam ser validados na ciência geográfica pelo emprego de escala, legenda, título ou dados georreferenciados. Também não é uma obra de arte usual, pois visualizamos claramente uma estética ou um contorno que reconhecemos como cartográfico. Por ser tanto um mapa, quanto uma obra de arte, enquadra-se no que é chamado de mapa artístico.

Seu autor, Joaquín Torres-García, publicou-**o** em 1943 para inaugurar um movimento artístico inovador e original, em Montevidéu, **o qual** objetivava ser capaz de igualar a arte aqui desenvolvida à arte de Paris. Entretanto, o artista encontrou dificuldades devido ao gosto predominante nas artes uruguaias de copiar cânones estéticos importados da Europa.

Em sua obra, esse autor exaltava a cultura e os motivos do Uruguai e da América do Sul, combatendo o comportamento que **ele** chamou de “exilados da Europa”. Uma consciência que não era só de Torres-García, como também de outros artistas modernistas da América Latina, incomodados com as principais capitais latinas **que** não se apresentavam como sedes de sua sociedade.

<small>SALES, C.M. “Cartografia, Arte e Visões de Mundo na Reprodução do ‘Mapa Invertido da América do Sul’”. In: Espaço e Cultura, UERJ, RJ, n.39, p. 158. Adaptado.</small>
"""),
    "46-47": dict(questoes=[46, 47], texto=r"""
**What´s the Difference Between the Metric and Imperial System?**

*Aug 11, 2021*

While most of the world uses the International System of Units, aka the Metric System, Liberia, Myanmar and the United States are the only countries that have not officially adopted the Metric System. The United States has its own system, based on the old British Imperial System of inches and pounds.

**What Is the Metric System?**

The Metric System, or SI (Système International), is based off this original meter and currently the official system of measurement for almost all countries in Latin America, Asia, Africa, Europe and Oceania. The SI units–fundamental units not based on any other units–are meter, kilogram, second, ampere (electricity), kelvin (although Celsius is a more practical measurement for nonscientific applications), mole (chemistry), and candela (luminous intensity).

**What Is the Imperial System?**

The British Imperial System was the official system of weights and measures in the United Kingdom from 1824 until they adopted the Metric System in 1965. The Imperial System standardized measurements for units like pound and foot that had different meanings in different places.

<small>&lt;https://tinyurl.com/yc5v9dh7&gt; Acesso em: 16.02.2024. Adaptado.</small>
"""),
    "49-51": dict(questoes=[49, 50, 51], texto=r"""
**Huge ancient lost city found in the Amazon**

The discovery changes what we know about the history of people living in the Amazon. The houses and plazas in the Upano area in eastern Ecuador were connected by an astounding network of roads and canals. The area lies in the shadow of a volcano that created rich local soils but also may have led to the destruction of the society.

While we knew about cities in the highlands of South America, like Machu Picchu in Peru, it was believed that people only lived nomadically or in tiny settlements in the Amazon. “This is older than any other site we know in the Amazon. We have a Eurocentric view of civilisation, but this shows we have to change our idea about what is culture and civilisation,” says Prof Stephen Rostain, director of investigation at the National Centre for Scientific Research in France, who led the research.

“It changes the way we see Amazonian cultures. Most people picture small groups, probably naked, living in huts and clearing land – this shows ancient people lived in complicated urban societies,” says co-author Antoine Dorison.

The city was built around 2,500 years ago, and people lived there for up to 1,000 years, according to archaeologists. A network of straight roads and paths connected many platforms, including one that extended 25 km (16 miles).

Dr Dorison said these roads were the most striking part of the research. “The road network is very sophisticated. It extends over a vast distance, everything is connected. And there are right angles, which is very impressive,” he says, explaining that it is much harder to build a straight road than one that fits in with the landscape.

The societies were clearly well-organised and interconnected and the Upano people living there probably mostly focussed on agriculture.

<small>&lt;https://tinyurl.com/37cbjmbk&gt; Acesso em: 20.01.2024. Adaptado.</small>
"""),
}


def Q(numero, topico, enunciado, alternativas, figura=None, dependeFigura=False,
      podeEmbaralhar=True, revisao=None):
    return dict(numero=numero, topico=topico, enunciado=enunciado.strip(),
                alternativas=alternativas, figura=figura, dependeFigura=dependeFigura,
                podeEmbaralhar=podeEmbaralhar, revisao=revisao or [])


QUESTOES = [
    Q(1, "Povoamento da América", r"""
**OS CAMINHOS DO SER HUMANO PARA A AMÉRICA** — mapa: *Prováveis rotas do ser humano para a América* (ver figura).

<small>Fonte dos dados: &lt;http://tinyurl.com/yc26bf4v&gt; Acesso em: 07.02.2024.</small>

A leitura do mapa permite concluir, corretamente, que
""", dict(
        A="os povoadores da América do Norte tiveram sua origem na Oceania, passaram pela Polinésia e seguiram viagem por mar, utilizando embarcações primitivas.",
        B="os primeiros povoadores da América partiram de um ponto de origem comum e realizaram diferentes rotas em direção aos territórios da atual América Latina.",
        C="a rota dos primeiros habitantes da América se originou na Europa e, desse continente, rumou para a Ásia, de onde foi possível finalizar a travessia por terra.",
        D="os territórios da atual América Latina foram tanto destino quanto origem de parte dos fluxos migratórios pré-históricos.",
        E="a impossibilidade de realizar os percursos por terra forçou o desenvolvimento de viagens marítimas como única forma de alcançar o Continente Americano.",
    ), figura="fig-q01", dependeFigura=True),

    Q(2, "Análise combinatória (anagramas)", r"""
Assinale a alternativa em que é apresentado um país da América Latina cujo nome tem o maior número de anagramas.
""", dict(A="Canadá", B="Guiana", C="Jamaica", D="México", E="Panamá")),

    Q(3, "Conjuntos (operações)", r"""
Considere os conjuntos:

- $X = \{x \mid x \text{ é um país da América Latina}\}$;
- $Y = \{y \mid y \text{ é um país cujo idioma oficial não é o espanhol}\}$.

Se um país pertence ao conjunto $C = Y - X$, então, geograficamente, esse país
""", dict(
        A="não existe, uma vez que o conjunto C é vazio.",
        B="está localizado na América Latina e o idioma oficial é o espanhol.",
        C="não está localizado na América Latina e o idioma oficial é o espanhol.",
        D="está localizado na América Latina e o idioma oficial não é o espanhol.",
        E="não está localizado na América Latina e o idioma oficial não é o espanhol.",
    )),

    Q(4, "Classificação dos vertebrados", r"""
A América Latina é uma região rica em biodiversidade, abrigando uma grande variedade de espécies de mamíferos, como as capivaras (*Hydrochoerus hydrochaeris*), maiores roedores vivos do mundo.

Entre as características que pertencem exclusivamente a classe dos animais citados no texto, destaca-se corretamente a presença de
""", dict(
        A="escamas, coração com quatro cavidades e ectotermia.",
        B="escamas, coração com três cavidades e diafragma.",
        C="pelos, coração com três cavidades e diafragma.",
        D="pelos, glândulas mamárias e ectotermia.",
        E="pelos, glândulas mamárias e diafragma.",
    )),

    Q(5, "Revolução Cubana", r"""
Colônia espanhola até o final do século XIX, o país conquistou a independência em 1898, com a intervenção dos Estados Unidos, país do qual passou a ser praticamente um quintal. A influência de empresas estadunidenses ali cresceu consideravelmente ao longo do século XX. A ascensão de Fulgêncio Batista ao poder e a instalação de uma ditadura, que perseguiu opositores e implantou a censura para atender aos interesses estadunidenses, foram responsáveis por iniciar um movimento revolucionário de oposição.

O texto faz referência à
""", dict(A="Independência do Haiti.", B="Revolta de Demerara.", C="Revolução Francesa.",
          D="Revolução Cubana.", E="Revolução Russa.")),

    Q(6, "Hidrostática", r"""
Segundo o texto, é possível afirmar corretamente que a mencionada obra de engenharia atingiu seu propósito por meio de construções de eclusas e comportas, que se baseiam
""", dict(
        A="no princípio de Pascal e no conceito da termodinâmica.",
        B="no princípio da Inércia e no conceito de força da gravidade.",
        C="no princípio de Arquimedes e no conceito de vasos comunicantes.",
        D="no princípio da Conservação da Energia e no conceito de momento linear.",
        E="no princípio da Reversibilidade da Luz e no conceito de decomposição luminosa.",
    )),

    Q(7, "Geopolítica e transportes nas Américas", r"""
Com base no texto, é correto afirmar que
""", dict(
        A="a independência colombiana ocorreu em função da pressão estadunidense sobre o Panamá, que não aceitava a construção do Canal na América do Sul.",
        B="a França transferiu a administração do Canal do Panamá para os Estados Unidos em 1999, uma vez que este país assumiu a construção das eclusas, parte mais onerosa que compõe a obra.",
        C="a diferença de nível entre os oceanos Atlântico e Pacífico foi resolvida com a construção de eclusas no oceano Índico, com o intuito de permitir uma travessia sem sobressaltos do Canal do Panamá.",
        D="a construção do Canal do Panamá permitiu que os navios evitassem a rota do Cabo Horn, situado no extremo norte do Canadá, uma região de difícil navegação em função da existência de correntes marítimas frias.",
        E="a utilização do Canal do Panamá reduz a distância percorrida por um navio, que parte do Leste dos Estados Unidos para o Oeste deste mesmo país, em comparação a um navio que faz a mesma ligação, porém contornando o extremo sul do continente americano.",
    )),

    Q(8, "Cinemática (velocidade média)", r"""
Antes da construção do canal, um navio cargueiro, que fosse do ponto Atlântico do Canal do Panamá até o ponto Pacífico desse canal, precisaria passar pelo Cabo Horn, conforme descrito no texto.

Suponha que esse navio conseguisse percorrer o trecho, citado no parágrafo anterior, navegando, sem paradas ou intercorrências, a uma velocidade média de cruzeiro de aproximadamente 20 nós.

Adotando 1 nó como 1,9 km/h, é correto afirmar que o navio faria essa viagem, aproximadamente, em
""", dict(A="10 horas.", B="20 horas.", C="50 horas.", D="20 dias.", E="10 dias.")),

    Q(9, "Média aritmética e regionalização da América", r"""
Se considerarmos apenas os países dessa lista que fazem parte da América do Sul, podemos calcular a média aritmética referente à projeção do crescimento percentual desses países para o ano de 2024.

Assinale, dentre as alternativas apresentadas, aquela na qual há um país da América do Sul cujo crescimento do PIB, em 2024, é mais próximo de M.
""", dict(A="Costa Rica", B="El Salvador", C="Jamaica", D="Peru", E="Uruguai"),
      revisao=["O enunciado original usa “M” sem defini-lo explicitamente (subentende-se a média calculada). Transcrito como está."]),

    Q(10, "Porcentagem (aumentos sucessivos)", r"""
Considere que o PIB da Venezuela, no ano de 2022, foi estimado em cerca de US\$ 196 bilhões. Então, de acordo com as previsões da CEPAL, a projeção para o ano de 2024, em bilhões, deve ser próxima de
""", dict(A=r"US\$ 209,96.", B=r"US\$ 209,57.", C=r"US\$ 205,67.", D=r"US\$ 202,86.", E=r"US\$ 196,70.")),

    Q(11, "Leitura de tabelas e regionalização da América", r"""
A partir dos dados apresentados no quadro, o país que teve a maior variação percentual no crescimento do PIB, de 2023 a 2024, foi
""", dict(
        A="Panamá, localizado na América Central.",
        B="Argentina, localizado na América do Sul.",
        C="México, localizado na América do Norte.",
        D="Brasil, localizado na América do Sul.",
        E="Haiti, localizado na América Central.",
    )),

    Q(12, "Geopolítica da América Latina", r"""
O termo “república de bananas” foi cunhado pelo escritor estadunidense William Sydney Porter, no conto *O Almirante*, de 1904. A história do conto se passa na Anchuria, país fictício descrito pelo autor como “uma pequena república de bananas”. Acredita-se, porém, que Porter tenha se inspirado em Honduras, onde morava quando escreveu a história.

Até o fim do século XIX e começo do século XX, algumas empresas estadunidenses começaram a fazer plantações de bananas em série e criaram enclaves modernos em repúblicas da América Central. As "repúblicas de bananas" eram literalmente os países produtores de bananas e, com isso, dependentes da renda de empresas estadunidenses.

O termo acabou ganhando um significado mais amplo ao migrar para os estudos políticos. A expressão passou a fazer referência a países marcados pela monocultura, dotados de instituições governamentais fracas e corruptas, onde uma ou várias empresas estrangeiras têm o poder de influir nas decisões nacionais.

O que chama a atenção é que os anglo-saxões não aplicam a expressão a países que estejam fora da América Latina.

<small>&lt;http://tinyurl.com/36j5hyn6&gt; Acesso em: 26.01.2024. Adaptado.</small>

De acordo com o texto, é correto afirmar que
""", dict(
        A="Honduras exemplifica a expressão “república de bananas” por ser o maior produtor e exportador asiático de bananas, posição assumida desde o final do século XIX.",
        B="a expressão “repúblicas de bananas” refere-se a países latino-americanos monocultores, cuja vida política e econômica sofriam ingerência de empresas estrangeiras.",
        C="William Sydney Porter, presidente dos Estados Unidos no início do século XX, batizou os países da América Central de “república de bananas” para caracterizar o principal produto de exportação desses países.",
        D="os anglo-saxões criaram a denominação “república de bananas” para designar países que não são latino-americanos, que são exportadores de bananas e que sofrem com o imperialismo estadunidense.",
        E="países africanos, governados por empresas estadunidenses, são os principais produtores mundiais de frutas tropicais, pois utilizam tecnologias agrícolas avançadas e, por isso, são chamados de “república de bananas”.",
    )),

    Q(13, "Interpretação de texto", r"""
A partir da leitura do texto, infere-se que, na América Latina,
""", dict(
        A="a mediocridade política impedirá o crescimento econômico.",
        B="o crescimento negativo será agravado pelo cenário geopolítico.",
        C="os desafios macroeconômicos contribuirão para um enorme pessimismo.",
        D="há um certo otimismo diante de um crescimento econômico melhor do que o esperado.",
        E="há uma onda bastante otimista indicando crescimento econômico acima da média mundial.",
    )),

    Q(14, "Conectivos e coesão", r"""
A palavra *Despite*, no texto, é usada para
""", dict(
        A="retomar as causas dos problemas apresentados.",
        B="apresentar informações contrastantes.",
        C="introduzir exemplos de uma tese.",
        D="suprimir o tom negativo do texto.",
        E="marcar as consequências de um temor.",
    )),

    Q(15, "Mudanças de estado físico", r"""
Assinale a alternativa que contém o nome correto da mudança de estado físico, ocorrida com o dióxido de carbono, no processo indicado em (I).
""", dict(A="Condensação", B="Vaporização", C="Sublimação", D="Fusão", E="Ebulição"),
      dependeFigura=True),

    Q(16, "Balanceamento de equações", r"""
Considerando a equação química (II), que representa a reação de produção de metanol, os valores de $x$ e $y$, que tornam a equação corretamente balanceada, são, respectivamente,

$$x\,\mathrm{CO_2} + y\,\mathrm{H_2} \rightarrow 1\,\mathrm{CH_3OH} + 1\,\mathrm{H_2O}$$
""", dict(A="1 e 1.", B="1 e 2.", C="1 e 3.", D="2 e 1.", E="2 e 3.")),

    Q(17, "Ciclo do carbono e combustíveis", r"""
Um processo neutro em carbono ou de carbono neutro é aquele que não contribui para o aumento da quantidade de carbono emitido na atmosfera na forma de gases, como CO e CO$_2$.

Podemos concluir corretamente que a produção da gasolina sintética pode ser considerada neutra em carbono, já que, de acordo com o esquema, o hidrogênio e o dióxido de carbono são transformados em gasolina sintética, cuja
""", dict(
        A="combustão libera água para a atmosfera.",
        B="combustão produz carbono e gás hidrogênio.",
        C="combustão não libera energia.",
        D="produção reaproveita o carbono gerado no processo.",
        E="produção gera metanol, composto não tóxico.",
    ), dependeFigura=True),

    Q(18, "Estequiometria", r"""
O combustível sintético emite, em sua queima, apenas 10 % da quantidade de CO$_2$ emitida na combustão de combustíveis fósseis.

Esta equação química balanceada representa a queima da gasolina (C$_8$H$_{18}$) de origem fóssil.

$$\mathrm{C_8H_{18}(g)} + \tfrac{25}{2}\,\mathrm{O_2(g)} \rightarrow 8\,\mathrm{CO_2(g)} + 9\,\mathrm{H_2O(g)}$$

Considere que um motor realizou a queima de 114 g de C$_8$H$_{18}$ (M = 114 g/mol) de origem fóssil.

Caso esse mesmo motor utilizasse gasolina sintética, a massa de CO$_2$ (M = 44 g/mol) emitida, em gramas, seria de, aproximadamente,
""", dict(A="523.", B="352.", C="207.", D="35.", E="22.")),

    Q(19, "Ecologia: controle biológico", r"""
A América Latina é apontada pela Organização das Nações Unidas para Agricultura e Alimentação (FAO) como celeiro do mundo. Contudo, a produção de alimentos vem sendo ameaçada pelas plantas daninhas de difícil controle (PDDC), que são resistentes à aplicação de herbicidas e de defensivos agrícolas, constituindo um dos principais problemas à agricultura mundial. As PDDC competem com as culturas agrícolas por nutrientes, água, luz e espaço, podendo também ser hospedeiras de pragas e doenças.

Uma das espécies infestantes mais nocivas à agricultura é o capim-amargoso (*Digitaria insularis*), que se desenvolve rapidamente por rizomas e sementes, com alta taxa de dispersão.

Nesses casos, o controle biológico realizado com o uso de fungos fitopatógenos, microrganismos que causam doenças em plantas, tem se mostrado muito promissor, pois esses fungos promovem a inibição do crescimento das plantas de capim-amargoso e diminuem, de forma significativa, a produção de suas sementes.

<small>&lt;http://tinyurl.com/4rsy2rpd&gt; Acesso em: 30.01.2024. Adaptado.</small>

É correto afirmar que o método de controle biológico, citado no texto,
""", dict(
        A="colabora para o aumento da quantidade de resíduos tóxicos de defensivos agrícolas nos alimentos cultivados com as espécies infestantes.",
        B="permite o desenvolvimento e o aumento da taxa de dispersão das espécies infestantes nocivas à agricultura de soja, milho e trigo.",
        C="introduz genes de resistência aos herbicidas nas PDDC, responsáveis pelos principais problemas da agricultura mundial.",
        D="impede o controle e o combate das pragas nas plantações, facilitando a dispersão das sementes das espécies invasoras.",
        E="consiste no uso de organismos para reduzir ou erradicar, nas plantações, a infestação de espécies nocivas.",
    )),

    Q(20, "Bioquímica: proteínas", r"""
Segundo a FAO, a produção de proteína animal é também considerada fundamental para a segurança alimentar da população do mundo. E, nesse aspecto, a contribuição da América Latina é importante, pois ocupa o segundo lugar mundial, perdendo apenas para a Ásia, na produção de carnes, pescados, leite e ovos.

<small>&lt;http://tinyurl.com/4n5fyxxp&gt; Acesso em: 11.02.2024. Adaptado.</small>

Segundo especialistas, no organismo humano, esse tipo de nutriente desempenha várias funções biológicas importantes, como as realizadas
""", dict(
        A="pela hemoglobina, que provoca a coagulação e que estimula a reparação dos vasos sanguíneos lesados.",
        B="pelas enzimas, que se ligam aos gases respiratórios e que distribuem o gás carbônico dos alvéolos pulmonares a todas as células do corpo.",
        C="pelo colágeno, que atua como catalisador de reações químicas e que diminui a elasticidade e a hidratação da pele e das cartilagens humanas.",
        D="pelas imunoglobulinas, que agem na defesa e atuam contra os antígenos que entram no organismo por meio de vacinação ou de uma infecção ativa.",
        E="pela insulina, que atua no controle da ovulação, no desenvolvimento de características sexuais secundárias femininas e pelo controle do ciclo menstrual.",
    )),

    Q(21, "Fusos horários e velocidade média", r"""
A cidade mexicana de La Paz e o Parque Nacional da Patagônia (PNP), no Chile, separados por quase 9 000 quilômetros, são dois lugares da América Latina que aparecem na lista dos 100 “melhores lugares do mundo” a se explorar, segundo ranking de uma revista estadunidense.

<small>&lt;http://tinyurl.com/mtesk8wu&gt; Acesso em: 14.01.2024. Adaptado.</small>

O quadro apresenta as coordenadas de tempo em GMT (*Greenwich Mean Time*), que são utilizadas para definir os fusos horários.

| Lugares | La Paz (México) | PNP (Chile) |
|---|---|---|
| Fuso horário na região | −7 GMT | −4 GMT |

Suponha que seja possível embarcar em um voo direto entre esses dois lugares e que a aeronave faça esse trajeto com velocidade média de 900 km/h.

Se um passageiro embarcasse em La Paz às 09h45min, ele desembarcaria no PNP, aproximadamente, às
""", dict(A="6 h 45 min.", B="12 h 45 min.", C="16 h 45 min.", D="19 h 45 min.", E="22 h 45 min.")),

    Q(22, "Proporção e razão", r"""
O congestionamento de tráfego é um desafio para a saúde econômica da América Latina. Investir em transporte público pode ser uma solução, uma vez que essa modalidade de transporte pode ser vista como uma maneira inteligente de usar o espaço público.

Dados apontam que um carro de médio porte ocupa 8 m² e transporta até 5 pessoas, enquanto um ônibus básico ocupa 56 m² e transporta até 70 pessoas.

Logo, para transportar simultaneamente 70 pessoas, a quantidade mínima de carros necessária é de \_\_\_**I**\_\_\_, o que equivale ao espaço público ocupado por \_\_\_**II**\_\_\_ ônibus.

Assinale a alternativa que completa corretamente os espaços numerados.
""", dict(A="I: 28 — II: 1", B="I: 14 — II: 4", C="I: 14 — II: 2", D="I: 7 — II: 2", E="I: 7 — II: 4")),

    Q(23, "Leitura de gráficos e função afim", r"""
A taxa bruta de matrícula é o indicador mais usado em todo o mundo para monitorar o acesso à educação.

O gráfico apresentado foi elaborado utilizando uma aproximação linear para os valores dessa taxa de matrícula no ensino superior.

**Taxa bruta de matrícula no ensino superior na América Latina e Caribe de 2000 a 2020** (ver figura: reta de 23,1 % em 2000 a 54,1 % em 2020)

<small>Fonte dos dados: &lt;http://tinyurl.com/4w8m89rz&gt; Acesso em: 12.01.2024.</small>

De acordo com o gráfico, pode-se concluir, corretamente, que a taxa bruta de matrículas no ensino superior, estimada no ano de
""", dict(
        A="2000, corresponde à metade daquela aferida no ano de 2010.",
        B="2005, é um número que pertence ao conjunto dos números não positivos.",
        C=r"2010, equivale ao mesmo número representado pela fração irredutível $\frac{193}{500}$.",
        D="2015, quando comparada com aquela medida no ano de 2000, é três vezes maior.",
        E="2020, mostra uma desaceleração no número de matriculados em relação ao ano de 2015.",
    ), figura="fig-q23", dependeFigura=True),

    Q(24, "Energia cinética", r"""
A Organização Pan-Americana de Saúde (OPAS) aderiu à “Década de Ação pela Segurança no Trânsito 2021–2030” com a intenção de diminuir o número de mortes e de lesões em acidentes de trânsito.

Um dos principais motivos observados é o excesso de velocidade. Por isso, têm sido instalados detectores de velocidade. Entretanto, esses detectores precisam ser periodicamente calibrados.

Uma história clássica, ocorrida em 2021, foi a suspensão da Carteira Nacional de Habilitação (CNH) de um motociclista que teria percorrido uma estrada a cerca de 900 km/h ($\cong$ 250 m/s).

Suponha que ele estivesse realmente a essa velocidade e o conjunto moto-piloto tivesse massa igual a 200 kg.

Despreze quaisquer ações dissipativas e assinale a alternativa que apresenta, aproximadamente, o valor da energia cinética, em joules, envolvida no conjunto moto-piloto no momento do registro.

Dado: $E_c = \dfrac{m \cdot v^2}{2}$
""", dict(A=r"$2{,}8 \times 10^{8}$", B=r"$8{,}6 \times 10^{7}$", C=r"$1{,}4 \times 10^{7}$",
          D=r"$6{,}2 \times 10^{6}$", E=r"$5{,}0 \times 10^{5}$")),

    Q(25, "Protozooses (doença de Chagas)", r"""
Segundo a OPAS, na América Latina, mais de 10 mil pessoas morrem, a cada ano, em consequência de complicações causadas pelo mal de Chagas, sendo que cerca de 6 a 8 milhões de pessoas convivem com essa doença, apesar de 70 % delas não saberem que estão infectadas devido à ausência de sintomas clínicos.

<small>&lt;http://tinyurl.com/2s4fbhd2&gt; Acesso em: 30.01.2024. Adaptado.</small>

Para prevenir, detectar, tratar essa enfermidade e quebrar a cadeia de transmissão, é importante saber que essa doença se caracteriza por ser
""", dict(
        A="uma infecção bacteriana transmitida por contato direto com os indivíduos contaminados, a qual causa coceira e infecções generalizadas.",
        B="uma infecção cutânea micótica debilitante, a qual causa necroses nos tecidos epiteliais, nos ossos, nos tecidos moles e gera problemas cardíacos.",
        C="uma doença viral transmitida aos seres humanos por meio de mordidas de animais infectados, a qual pode ocasionar convulsões e problemas pulmonares.",
        D="uma protozoose transmitida aos seres humanos por meio de insetos hematófagos contaminados, a qual pode ser fatal quando os sintomas se desenvolvem.",
        E="uma verminose transmitida aos seres humanos pela picada de fêmeas infectadas de mosquitos, a qual pode provocar hemorragias, patologias hepáticas e morte.",
    )),

    Q(26, "Interpretação de texto", r"""
Segundo o texto apresentado, é correto afirmar que
""", dict(
        A="a televisão, como ferramenta democrática de divulgação de informação, representa diferentes expressões culturais.",
        B="a apropriação cultural ocorre nas gerações anteriores ao desenvolvimento da cultura de massa, fazendo-as se engajarem em movimentos sociais.",
        C="países da América Latina têm acesso pleno à liberdade de expressão, valendo-se de recursos sonoros e escritos para se comunicar livremente.",
        D="o incentivo ao desenvolvimento cultural, à liberdade de expressão e à mobilização social ocorre devido ao aparecimento da televisão e do rádio.",
        E="a mídia de massa gera um alheamento social, resultado da falta de acesso à cultura e da difusão de uma cultura hegemônica.",
    )),

    Q(27, "Figuras de linguagem", r"""
O uso de conotação é recorrente, no texto apresentado, devido a seu caráter literário.

Isso fica evidente na oração “o planeta inteiro é um vasto subúrbio de Dallas”, que é uma
""", dict(A="metáfora.", B="zeugma.", C="personificação.", D="paradoxo.", E="catacrese.")),

    Q(28, "Geometria espacial (volume do cilindro)", r"""
Assinale a alternativa que indica, em metros cúbicos, o volume total de grânulos do radioisótopo mencionado no texto. (Adote $\pi = 3$)
""", dict(A=r"$1{,}0 \times 10^{-6}$", B=r"$1{,}5 \times 10^{-6}$", C=r"$3{,}0 \times 10^{-6}$",
          D=r"$4{,}5 \times 10^{-6}$", E=r"$6{,}0 \times 10^{-6}$")),

    Q(29, "Radioatividade (emissões)", r"""
O radioisótopo cobalto-60 $\left({}^{60}_{27}\mathrm{Co}\right)$ emite uma partícula beta negativa, transformando-se no isótopo estável níquel-60 $\left({}^{60}_{28}\mathrm{Ni}\right)$.

A alternativa que contém a equação nuclear correta para representar a emissão descrita é
""", dict(
        A=r"${}^{60}_{27}\mathrm{Co} + {}^{\;\;0}_{-1}\beta \rightarrow {}^{60}_{28}\mathrm{Ni}$",
        B=r"${}^{27}_{60}\mathrm{Co} + {}^{4}_{2}\beta \rightarrow {}^{28}_{60}\mathrm{Ni}$",
        C=r"${}^{27}_{60}\mathrm{Co} \rightarrow {}^{0}_{0}\beta + {}^{28}_{60}\mathrm{Ni}$",
        D=r"${}^{27}_{60}\mathrm{Co} \rightarrow {}^{+1}_{\;\;0}\beta + {}^{28}_{60}\mathrm{Ni}$",
        E=r"${}^{60}_{27}\mathrm{Co} \rightarrow {}^{\;\;0}_{-1}\beta + {}^{60}_{28}\mathrm{Ni}$",
    ), revisao=["Notação nuclear (índices superior/inferior) transcrita a partir da imagem; conferir com “ver original”."]),

    Q(30, "Meia-vida e potências", r"""
Meia-vida é o tempo necessário para que a atividade radioativa de um elemento seja reduzida pela metade.

Levando em consideração que um ano possui 365 dias, verifica-se que a atividade radioativa do radioisótopo diminuiu, num período de 7300 dias, um percentual equivalente a
""", dict(A="93,75.", B="87,50.", C="25,00.", D="12,50.", E="6,25.")),

    Q(31, "Industrialização na América Latina", r"""
A partir da década de 1960, diversas empresas denominadas “maquiladoras” começaram a se instalar nas cidades do norte do México e passaram a empregar milhares de trabalhadores, que, majoritariamente, recebem baixos salários e desconhecem seus direitos mais básicos.

<small>&lt;http://tinyurl.com/mrx8kpr3&gt; Acesso em: 30.01.2024. Adaptado.</small>

Essas empresas, em sua maioria, são
""", dict(
        A="estadunidenses, que, com a específica intencionalidade de impedir a imigração latino-americana para os Estados Unidos, instalam-se na fronteira sul do México e oferecem altos salários para fixar esses trabalhadores em solo mexicano.",
        B="mexicanas, que preferiram sair da economia de aglomeração, na cidade do México, para obter vantagens comparativas no sul dos Estados Unidos, aproveitando-se dos acordos de isenção de impostos entre este país e o Mercosul.",
        C="europeias, que produzem cosméticos e produtos de beleza, as quais se instalaram na cidade do México em troca de isenção de impostos de importação e exportação previstos nos acordos firmados entre o México e a União Europeia.",
        D="estadunidenses, que se instalaram no México e importam insumos dos Estados Unidos, produzem bens que são exportados de volta para este país, aproveitando os baixos custos da mão de obra local.",
        E="mexicanas, que se estabeleceram no sul do México em razão da existência de grandes jazidas de minérios utilizados na fabricação de diferentes produtos exportados para diversos países.",
    )),

    Q(32, "Evolução", r"""
No século XIX, o cientista inglês Charles Darwin explorou a costa da América do Sul, da Bahia ao arquipélago de Galápagos, situado a aproximadamente 1000 km da costa do Equador. Darwin foi um dos primeiros naturalistas a explorar esse arquipélago, onde observou uma fauna e uma flora que variavam de ilha para ilha e que diferiam de outras encontradas no continente.

As inúmeras observações e pesquisas realizadas por esse naturalista desencadearam reflexões que o levaram a desenvolver suas ideias sobre a evolução da vida, as quais se basearam
""", dict(
        A="na transmissão genética, de um organismo parental aos descendentes, das características adquiridas por geração espontânea.",
        B="nos avanços dos estudos da biotecnologia, da clonagem dos seres vivos e das mutações gênicas.",
        C="nas contribuições dos estudos químicos detalhados de cromossomos do genoma humano.",
        D="nos estudos dos processos de sobrevivência dos seres vivos mais bem adaptados.",
        E="na lei de uso e desuso das estruturas anatômicas do corpo dos animais.",
    )),

    Q(33, "Equilíbrio químico (Le Chatelier)", r"""
Os excrementos de aves e morcegos depositados nas Ilhas Chincha, localizadas na costa Peruana, formam no solo uma espessa camada de guano. O guano pode ser utilizado como fertilizante devido à presença de compostos nitrogenados, como a amônia (NH$_3$).

Esta equação química representa o equilíbrio que ocorre na decomposição da amônia em nitrogênio e hidrogênio:

$$2\,\mathrm{NH_3(g)} \rightleftharpoons \mathrm{N_2(g)} + 3\,\mathrm{H_2(g)}$$

O químico francês Le Chatelier, estudando o comportamento de sistemas em equilíbrio quando sujeitos à variação de fatores como concentração, pressão e temperatura, chegou às seguintes conclusões:

- o aumento da concentração de reagentes desloca o equilíbrio no sentido dos produtos;
- a diminuição da concentração de reagentes desloca o equilíbrio no sentido dos reagentes;
- o aumento da pressão desloca o equilíbrio no sentido do menor volume gasoso; e
- a diminuição da pressão desloca o equilíbrio no sentido de maior volume gasoso.

Desse modo, considerando apenas essas conclusões, para deslocar o equilíbrio da referida equação no sentido da formação de amônia, deve-se
""", dict(
        A="aumentar a concentração de NH$_3$.",
        B="diminuir a concentração de N$_2$.",
        C="diminuir a concentração de H$_2$.",
        D="diminuir a pressão do sistema.",
        E="aumentar a pressão do sistema.",
    )),

    Q(34, "Coesão referencial (pronomes)", r"""
No texto apresentado, o(s) pronome(s)
""", dict(
        A="**que**, no primeiro parágrafo, e **o**, no segundo parágrafo, referem-se à expressão “mapa artístico”.",
        B="**o** e **o qual**, no segundo parágrafo, fazem referência ao artista, Torres-García.",
        C="**o**, no segundo parágrafo, e **ele**, no terceiro parágrafo, referem-se ao termo “autor”.",
        D="**ele**, no terceiro parágrafo, retoma o substantivo “comportamento”.",
        E="**que**, no terceiro parágrafo, refere-se à expressão “as principais capitais latinas”.",
    )),

    Q(35, "Interpretação de texto", r"""
De acordo com os textos, é correto afirmar que
""", dict(
        A="os movimentos artístico-literários das Américas são dependentes de modelos europeus até hoje, no século XXI.",
        B="a arte latino-americana do século XX realizou-se sob a influência de artistas parisienses que foram exilados da Europa.",
        C="a obra de Joaquín Torres-García, apesar de apresentar uma preocupação estética, tem os elementos exigidos pela Geografia para ser considerada também um mapa.",
        D="o desconforto gerado pela falta de uma identidade artística própria motivou artistas da América do Sul a buscarem, em sua cultura e em seu espaço, inspiração para suas obras.",
        E="o desenvolvimento de uma arte genuína, sem influência estrangeira, foi rapidamente concretizado devido à urgência da população em buscar uma identidade cultural própria.",
    )),

    Q(36, "Gêneros textuais", r"""
(Texto em imagem — ver figura: convite “You're invited — 5th Annual Gala Fundraiser”.)

<small>&lt;https://tinyurl.com/4xsxj9xb&gt; Acesso em: 17.01.2024.</small>

O texto apresentado pertence ao gênero
""", dict(
        A="folheto, divulgando um novo curso acadêmico direcionado ao público latino-americano.",
        B="propaganda, anunciando um concerto de música clássica em um ginásio poliesportivo.",
        C="convite, apresentando um jantar beneficente que ocorrerá em um hotel, em St. Augustine.",
        D="pôster, falando de uma degustação gratuita de vinhos latino-americanos.",
        E="campanha, incentivando a criação de bandas latino-americanas nos EUA.",
    ), figura="fig-q36", dependeFigura=True),

    Q(37, "Tectônica de placas", r"""
A América Latina é uma das regiões do globo terrestre especialmente vulnerável à ocorrência de terremotos, pois se localiza perto das bordas de placas tectônicas. No entanto, os terremotos não se distribuem igualmente pelo território latino-americano.

Uma das áreas onde os terremotos se concentram é
""", dict(
        A="na porção ocidental da América do Sul, em função do choque das placas de Nazca e Sul-americana.",
        B="na porção oriental da América do Sul, em função do choque das placas de Cocos e Sul-americana.",
        C="na porção norte do Caribe, em função do afastamento das placas Indiana e Euro-asiática.",
        D="no interior da América do Sul, em função do choque das placas Arábica e Australiana.",
        E="na porção sul do Caribe, em função do afastamento das placas do Pacífico e Filipina.",
    )),

    Q(38, "Lógica proposicional (condicional)", r"""
Três conhecidos, Ceci, Peri e Iracema, estão decidindo se vão visitar Cuba. Contudo, devido a questões pessoais, sabe-se que:

I. Ceci só vai visitar Cuba, se Iracema for;

II. se Peri for visitar Cuba, Ceci também irá.

Assinale a alternativa que apresenta uma conclusão lógica verdadeira.
""", dict(
        A="Ceci e Peri não irão visitar Cuba.",
        B="Se Ceci decidir visitar Cuba, Peri não irá.",
        C="Se Peri decidir visitar Cuba, Iracema não irá.",
        D="Se Iracema não for visitar Cuba, Ceci também não irá.",
        E="Peri e Iracema irão juntos visitar Cuba.",
    )),

    Q(39, "Física moderna", r"""
O físico brasileiro César Lattes tornou-se conhecido por descobrir a partícula subatômica méson pi (píon). A descoberta foi descrita por Lattes no artigo *Processes involving charged mesons*, publicado pela revista *Nature* em 1947. O texto é coassinado por seus colegas de laboratório: Powell, Occhialini e Muirhead. Essa descoberta rendeu, em 1950, um Prêmio Nobel de Física e uma posterior controvérsia.

O comitê do Nobel concedeu o prêmio apenas a Powell pelo desenvolvimento do método fotográfico para estudo de processos nucleares e pelos achados relacionados aos mésons. O motivo de o prêmio não ter ido para o brasileiro foi a política interna do Nobel. Até 1960, a regra era premiar apenas o chefe da equipe responsável pela descoberta. Entretanto, a façanha de Lattes marcou o início de um novo campo de estudos da Física.

<small>&lt;https://tinyurl.com/2ey7cd5d&gt; Acesso em: 29.01.2024. Adaptado.</small>

Podemos afirmar, corretamente, que o campo de estudo relacionado à descoberta de Lattes refere-se a
""", dict(A="Física de Partículas.", B="Física Clássica.", C="Biofísica.", D="Termodinâmica.", E="Eletromagnetismo.")),

    Q(40, "Ecologia: biodiversidade e extinção", r"""
O Relatório Planeta Vivo, produzido pela ONG Fundo Mundial para a Natureza (WWF), apontou que, entre 1970 e 2018, houve uma queda significativa nas populações de espécies monitoradas de animais em todo o planeta. No Brasil, o relatório identificou ameaças específicas a símbolos nacionais, como o boto-cor-de-rosa da Amazônia, a onça-pintada, o tatu-bola, os corais e os lagartos da Caatinga.

<small>&lt;http://tinyurl.com/tddbfhnr&gt; Acesso em: 11.02.2024. Adaptado.</small>

Entre os fatores que impactam a vida dos animais monitorados, é correto afirmar que
""", dict(
        A="a contaminação dos rios, em consequência do garimpo ilegal, preserva a fauna dos botos-cor-de-rosa, que ficam protegidos da pesca predatória.",
        B="o avanço das fronteiras agrícolas gera o desmatamento, que favorece a mudança dos hábitats naturais dos animais e que aumenta suas chances de sobrevivência.",
        C="a introdução de espécies, que não vivem normalmente em determinado ambiente, ocasiona a ocorrência de mutações nas espécies nativas, sem afetar o equilíbrio do ecossistema.",
        D="as mudanças climáticas, por provocarem um aumento na temperatura do planeta, favorecem a reprodução dos animais aquáticos e terrestres, possibilitando o aumento da fauna.",
        E="a retirada ilegal de madeira, a exploração de plantas, o tráfico de animais e plantas silvestres dificultam a sobrevivência de vários organismos, que acabam entrando em extinção.",
    )),

    Q(41, "Ditaduras na América Latina", r"""
A Usina Hidrelétrica de Itaipu corresponde a uma imensa construção que foi desenvolvida a partir dos interesses do Brasil e do Paraguai, e pertence a ambos. Em 1966, os ministros de Relações Exteriores dos dois países assinaram a “Ata do Iguaçu”, para analisar a viabilidade do projeto. No ano de 1970, foi realizada uma licitação para a escolha das empresas responsáveis pela obra. A execução teve início no ano seguinte, 1971. Em 1973, foi assinado o Tratado de Itaipu, que legalizou e oficializou a utilização do rio Paraná para a construção da usina. No ano de 1974, foi instituída uma entidade para gerenciar a construção. Em 1978, o curso do rio Paraná foi desviado e, quatro anos depois, a construção da barragem foi finalizada. A usina entrou em funcionamento em 1984.

<small>&lt;http://tinyurl.com/35hpw5d7&gt; Acesso em: 10.02.2024. Adaptado.</small>

Com base no texto, é correto concluir que o projeto
""", dict(
        A="foi resultado da pressão brasileira sobre o Paraguai, que não desejava participar da execução da obra.",
        B="sofreu sucessivos atrasos em sua execução, uma vez que sua inviabilidade foi atestada pela Ata do Iguaçu.",
        C="foi inteiramente concebido e executado no período em que os dois países viviam sob regimes ditatoriais.",
        D="valorizou a cultura tradicional dos povos indígenas, demarcando e preservando seus territórios originais.",
        E="assegurou a preservação ambiental ao garantir a manutenção do curso original do rio Paraná, por pressão do governo brasileiro.",
    )),

    Q(42, "Ondulatória (cordas e ressonância)", r"""
Heitor Villa-Lobos (1887–1959) foi maestro, compositor, pianista e violonista brasileiro reconhecido mundialmente. Suas obras para violão são estudadas em praticamente todas as faculdades de música do mundo.

O violão acústico é um instrumento musical de cordas que não precisa de energia elétrica, que é geralmente feito de madeira, com um corpo oco, chamado de caixa de ressonância, e que possui um orifício circular na frente.

(Figura: violão com as partes indicadas — caixa de ressonância, corpo, braço, cordas, ponte, orifício circular.)

Sobre os conceitos de Física que envolvem esse instrumento musical, podemos afirmar corretamente que
""", dict(
        A="as cordas, quando tocadas corretamente, vibram em frequências que destoam de uma nota musical.",
        B="a tensão e o comprimento da corda, definidos pela posição dos dedos no braço do instrumento, afetam a frequência da nota musical quando a corda vibra.",
        C="o corpo atua como uma caixa de ressonância, pois diminui a intensidade do som das cordas vibrantes captado pelo orifício circular.",
        D="o corpo, mesmo sendo feito com materiais e em formas diferentes, ressoa sempre da mesma maneira.",
        E="o tocar, mesmo sem microfone, envolve a conversão de energia mecânica em energia elétrica.",
    ), figura="fig-q42"),

    Q(43, "Conflitos territoriais na América do Sul", r"""
Leia o texto e complete a frase.

A região de Essequibo, reivindicada \_\_\_**I**\_\_\_, engloba praticamente toda a área a oeste do Rio Essequibo, no território \_\_\_**II**\_\_\_. A região em questão tem cerca de 159 mil quilômetros quadrados (um pouco maior do que o estado do Ceará) tomados pelo bioma amazônico e é rica em recursos minerais e naturais.

<small>&lt;http://tinyurl.com/4d2mp7uy&gt; Acesso em: 24.01.2024. Adaptado.</small>

Assinale a alternativa que completa, correta e respectivamente, o texto.
""", dict(
        A="I: pela Guiana — II: brasileiro",
        B="I: pela Guiana — II: surinamês",
        C="I: pela Venezuela — II: surinamês",
        D="I: pela Venezuela — II: guianense",
        E="I: pelo Brasil — II: venezuelano",
    )),

    Q(44, "Probabilidade", r"""
Na Copa do Mundo de futebol masculino de 2022, participaram 32 países, dos quais 6 eram latino-americanos: Argentina, Brasil, Costa Rica, Equador, México e Uruguai.

Considere que dois países participantes dessa Copa serão sorteados, aleatoriamente, para disputar uma partida amistosa, então a probabilidade de os dois sorteados serem latino-americanos é
""", dict(
        A="menor que 1 %.",
        B="maior que 1,0 % e menor que 2,2 %.",
        C="maior que 2,2 % e menor que 3,3 %.",
        D="maior que 3,3 % e menor que 4,9 %.",
        E="maior que 4,9 %.",
    ), podeEmbaralhar=False),

    Q(45, "Independências na América espanhola", r"""
Em 1958, num congresso da Conmebol realizado no Rio de Janeiro, ficou definido que seria realizada uma competição continental com os clubes campeões nacionais de futebol da América do Sul. Em 1965, o torneio teve seu nome alterado para Copa Libertadores da América. O motivo da mudança tinha a ver com identidade regional, pois o novo nome homenageava um conjunto de líderes que se destacaram na história do continente.

<small>&lt;http://tinyurl.com/37dxb88m&gt; Acesso em: 10.02.2024. Adaptado.</small>

O conjunto de líderes, a que o texto se refere, foi responsável
""", dict(
        A="pelo fim das ditaduras cívico-militares implementadas nos países do chamado “Cone Sul”, região que abriga México, Guatemala e Honduras.",
        B="pela eliminação das seleções de Alemanha, Itália, Espanha e França das Copas do Mundo de 1934, 1938, 1950 e 1954.",
        C="pela independência dos países de colonização espanhola e portuguesa na porção Sul do Continente Americano.",
        D="pela resistência dos povos indígenas da América Latina à dominação colonial espanhola e portuguesa no continente.",
        E="pela abolição legal do tráfico e do comércio de escravizados africanos, que levou à libertação de milhares de cativos em todo o continente.",
    )),

    Q(46, "Interpretação de texto em inglês", r"""
Baseando-se no texto, assinale a alternativa correta.
""", dict(
        A="O Reino Unido adotou o Sistema Métrico em 1824.",
        B="Todas as ex-colônias britânicas adotam o British Imperial System.",
        C="O sistema de medidas usado nos EUA advém do Sistema Métrico criado em 1965.",
        D="O Imperial System não padronizou as medidas de *pés* e *libras* nos países que as adotam.",
        E="O Sistema Métrico também é conhecido atualmente como Sistema Internacional.",
    )),

    Q(47, "Sistema Internacional de Unidades", r"""
Das informações contidas no texto, é possível inferir corretamente que
""", dict(
        A="Libéria, Myanmar e os Estados Unidos adotam o “metro” e o “quilograma”.",
        B="a América Latina usa o Sistema Imperial de medidas.",
        C="algumas unidades do Sistema Internacional são: m, kg, s, A, K e cd.",
        D="a unidade “ampère” corresponde a todas as grandezas de eletricidade.",
        E="“pés” e “metro” são usados para medir distância tanto no Sistema Imperial, quanto no Sistema Internacional.",
    )),

    Q(48, "Tirinha: linguagem verbal e não verbal", r"""
(Tirinha — ver figura. Uma batata, tomando chá, recebe uma carta: “OBA! É o resultado do meu teste de ancestralidade por DNA.” Ao ler, exclama: “OH MY GOD!”. O papel diz: “Cliente: Sra. Batata Inglesa. Resultado: seus antepassados vieram da América do Sul.”, com um mapa mostrando Peru, Bolívia e Chile.)

<small>&lt;http://tinyurl.com/cwchj35a&gt; Acesso em: 16.02.2024. Original colorido.</small>

A tirinha é um gênero que utiliza linguagem verbal e não verbal na construção de sentido.

Ao analisá-la, conclui-se corretamente que
""", dict(
        A="a personagem mantém hábitos condizentes com sua cultura ancestral.",
        B="o susto expresso pela personagem evidencia sua falta de conhecimento histórico.",
        C="a influência da cultura estrangeira é assimilada conscientemente pela personagem.",
        D="o resultado do teste demonstra a despreocupação da personagem com sua origem.",
        E="a expressão em inglês, dita pela personagem, é incoerente com o espaço em que está.",
    ), figura="fig-q48", dependeFigura=True,
      revisao=["Descrição da tirinha resumida por mim a partir da imagem (o texto dos balões não está na camada de texto); conferir."]),

    Q(49, "Interpretação de texto", r"""
De acordo com o texto, o que pode ter levado à destruição da sociedade em questão foi
""", dict(A="um vulcão.", B="um meteoro.", C="um terremoto.", D="uma epidemia.", E="uma guerra.")),

    Q(50, "Interpretação de texto", r"""
A nova descoberta descrita no texto aponta que, na região Amazônica,
""", dict(
        A="havia apenas o povo maia.",
        B="havia muitos vilarejos isolados, que não se conectavam.",
        C="os nativos eram nômades, extrativistas e viviam em pequenos grupos.",
        D="havia inúmeros grupos primitivos que ainda não praticavam a agricultura.",
        E="as sociedades se conectavam por uma grande estrutura de estradas e canais.",
    )),

    Q(51, "América pré-colombiana", r"""
Com base no texto, é correto afirmar que
""", dict(
        A="as cidades encontradas no Vale Upano, no estado brasileiro do Amazonas, são mais antigas que a chegada dos primeiros europeus ao território americano.",
        B="as cidades do Vale Upano, quando descobertas por Cristóvão Colombo, foram rapidamente destruídas para dar lugar às atuais metrópoles latino-americanas.",
        C="a ausência de agricultura nas cidades pré-colombianas foi a maior responsável pela extinção dessas cidades, que não suportaram o ônus de comprar alimentos das metrópoles.",
        D="o continente americano já era povoado, quando Cristóvão Colombo ali chegou, e abrigava sociedades que detinham conhecimentos e técnicas complexas em diversas áreas.",
        E="as estradas largas e retas foram projetadas para que pudessem servir de caminho para os primeiros automóveis movidos a combustível fóssil, construídos no continente americano.",
    )),

    Q(52, "Sistemas de numeração", r"""
Quéchua é uma família de línguas falada por diversos grupos étnicos, ao longo da região da cordilheira dos Andes.

O quadro mostra os dez primeiros numerais nas línguas portuguesa e quéchua.

| Português | um | dois | três | quatro | cinco | seis | sete | oito | nove | dez |
|---|---|---|---|---|---|---|---|---|---|---|
| Quéchua | shuc | ishcai | quimsa | chuscu | pichca | sucta | canchis | pusac | iscun | chunca |

Nessa família de línguas, no que se refere ao seu sistema de numeração, existem algumas regras que são regulares e não variam. Por exemplo, se o nome de um algarismo está

- antes do numeral 10, isso indica uma multiplicação: *pusac chunca* é oito **vezes** dez, ou seja, 80;
- depois do numeral 10, isso indica uma adição: *chunca pusac* é dez **mais** oito, ou seja, 18.

<small>D’AMORE, B. **Matemática em Algumas Culturas da América Sdo Sul: uma contribuição à Etnomatemática**. Boletim de Educação Matemática, vol.16, n.19, 2003. Adaptado.</small>

Seguindo a lógica de formação numérica apresentada no texto, o numeral trinta e nove (39), na língua quéchua, é
""", dict(
        A="*quimsa chunca iscun.*",
        B="*quimsa iscun chunca.*",
        C="*chunca quimsa iscun.*",
        D="*iscun chunca quimsa.*",
        E="*iscun quinsa chunca.*",
    )),

    Q(53, "Povos andinos", r"""
Os queros são descendentes de uma linhagem inca que, até hoje, fala a língua quéchua e mantém a tradição do culto à Pachamama (Mãe Terra) e aos Apus (espíritos das montanhas). São camponeses e pastores que valorizam o amor, o respeito e a comunicação com a terra, trazendo consigo o Sumak Kausay, o “Bem-Viver”; o Ayni, a reciprocidade com a vida; e o Ayllu, a compreensão da vida coletiva e em comunidade.

<small>&lt;http://tinyurl.com/2umjhehd&gt; Acesso em: 08.02.2024. Adaptado.</small>

Segundo o texto, é correto afirmar que
""", dict(
        A="os queros adotam um estilo de vida displicente e descuidado, privilegiando a religiosidade em detrimento do trabalho.",
        B="o estilo de vida baseado na satisfação dos desejos e interesses individuais, em detrimento das demandas coletivas, é predominante nas comunidades dos queros.",
        C="a organização social e religiosa dos queros baseia-se na valorização da vida em comunidade e no respeito à natureza como elementos centrais para alcançar o “Bem-Viver”.",
        D="os queros modernizaram a língua e a tradição incas, integrando-se à vida urbana das sociedades contemporâneas, modificando tanto hábitos quanto costumes.",
        E="o culto à Pachamama impede que os queros realizem, a contento, as atividades econômicas como o cultivo de terra e o pastoreio de animais.",
    )),

    Q(54, "Colonização espanhola da América", r"""
Leia o texto que um missionário dominicano escreveu aos reis da Espanha em 1565.

> Todas as guerras que chamamos de conquista foram e são injustíssimas. Nós usurpamos todos os reinos e senhorios das Índias. As *encomiendas* e *repartimentos* de índios são cruéis e tirânicos, todos os que se beneficiam delas estão sempre em pecado mortal e, se não renunciarem a essas práticas, não poderão se salvar. Todo o ouro, a prata, as pérolas e outras riquezas que foram à Espanha são roubados e, se não forem devolvidos, quem os tomou não poderá se salvar. Todas as pessoas de quem roubamos, em qualquer parte, têm direito adquirido de nos fazer guerra justíssima e este direito valerá até o dia do Juízo Final.

<small>LUSTOSA, Oscar de Figueiredo. “Notas para um centenário: Bartolomeu de Las Casas (1474-1575)”. In: **Revista de História**. V. 51, nº 102, p. 717-729, 1975. Traduzido e adaptado.</small>

Segundo o texto,
""", dict(
        A="as regras do direito internacional permitiram que os povos colonizados na Ásia renunciassem a práticas tirânicas.",
        B="as guerras contra os nativos foram uma justa resposta aos ataques e aos roubos praticados pelos americanos.",
        C="a colonização do continente americano ocorreu em um contexto de harmonia entre europeus e colonizados.",
        D="a presença europeia na Ásia ocorreu em condições adversas, tornando os espanhóis vítimas da crueldade dos indianos.",
        E="a conquista espanhola da América foi marcada pela opressão e pela violência contra os povos nativos da região.",
    )),
]

REDACAO = dict(
    tema="Como superar a permanente exploração da América Latina?",
    instrucao="A partir da coletânea apresentada, elabore um texto narrativo ou um texto dissertativo-argumentativo explorando o seguinte tema:",
    figura="fig-redacao",
    coletanea=r"""
**Texto I** (figura: mapa-múndi em que a América do Sul e a África aparecem escavadas, enquanto montes de recursos se acumulam sobre a América do Norte e a Europa)

<small>&lt;http://tinyurl.com/495zpe68&gt; Acesso em: 16.02.2024.</small>

**Texto II**

Alguns países se especializam em ganhar e outros em perder. Nossa comarca no mundo, que hoje chamamos América Latina, foi precoce: especializou-se em perder desde os remotos tempos em que os europeus do Renascimento se aventuraram pelos mares e lhe cravaram os dentes na garganta. Passaram-se os séculos e a América Latina aprimorou suas funções. Ela já não é o reino das maravilhas em que a realidade superava a fábula e a imaginação era humilhada pelos troféus da conquista, as jazidas de ouro e as montanhas de prata. Mas a região continua trabalhando como serviçal, continua existindo para satisfazer as necessidades alheias, como fonte e reserva de petróleo e ferro, de cobre e carne, frutas e café, matérias-primas e alimentos destinados aos países ricos que, consumindo-os, ganham muito mais do que ganha a América Latina ao produzi-los.

<small>Eduardo Galeano, *As Veias Abertas da América Latina*.</small>

**Texto III**

O capital humano é essencial em todos os aspectos do progresso humano. Desenvolver o capital humano ajuda as pessoas a melhorarem suas condições socioeconômicas e nos ajuda a alcançar nosso potencial por meio do acúmulo de conhecimento e de habilidades necessárias para tudo, desde conseguir o primeiro emprego até conseguir resolver grandes problemas como a mudança climática. Esse conhecimento também é fundamental para ajudar os países a reduzirem a pobreza e a desigualdade, aumentar a produtividade e acelerar o crescimento econômico. Pesquisas indicam que aumentar as habilidades cognitivas da força de trabalho de um país significa aumentar também o PIB.

Então, para melhorar a vida dos cidadãos e lidar melhor com nossos desafios compartilhados, devemos investir mais no desenvolvimento humano. Este é o caminho para o Brasil e para a América Latina: aumentar nossos investimentos em capital humano.

<small>&lt;https://tinyurl.com/4jb5pmwd&gt; Acesso em: 01.04.2024. Adaptado.</small>
""",
    orientacoes=r"""
- **Narração** – explore adequadamente os elementos desse gênero: fato(s), personagem(ns), tempo e lugar.
- **Dissertação** – selecione, organize e relacione os argumentos, fatos e opiniões para sustentar suas ideias e pontos de vista.

Ao elaborar seu texto: atribua um título; não o redija em versos; organize-o em parágrafos; empregue apenas a norma culta; não copie os textos da coletânea e da prova; faça um rascunho antes.
""",
)
