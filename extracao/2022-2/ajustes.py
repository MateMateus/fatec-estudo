# Correções manuais de 2º sem 2022 (conferidas contra os recortes do PDF).
# Sem respostas: a alternativa correta vem só do gabarito oficial.

TOPICOS = {
    1: "Saneamento e acesso à água", 2: "Tratamento de água", 3: "Roma Antiga", 4: "Volume e conversão de unidades",
    5: "Proporção e tratamento de água", 6: "Doenças tropicais negligenciadas", 7: "Viroses (dengue)",
    8: "Concentração comum", 9: "Funções orgânicas", 10: "Analogias", 11: "Revolta da Vacina",
    12: "Conjuntos (diagramas de Venn)", 13: "Probabilidade", 14: "Função afim (gráficos)", 15: "Interpretação de texto",
    16: "Quadrinhos e humor", 17: "Leis de Newton", 18: "Mineração em Minas Gerais", 19: "Demografia (fecundidade)",
    20: "Área e proporção", 21: "Desemprego no Brasil", 22: "Porcentagem (variações sucessivas)", 23: "Apartheid",
    24: "Programas sociais (Bolsa Família)", 25: "Calendário e sequências", 26: "Interpretação de texto",
    27: "Figuras de linguagem", 28: "Figuras de linguagem (personificação)", 29: "Lógica (quantificadores)",
    30: "Biomas brasileiros (Pantanal)", 31: "Sustentabilidade e consumo", 32: "Conversão de unidades (velocidade)",
    33: "Escalas termométricas", 34: "Queimadas e clima", 35: "Polímeros e reações inorgânicas",
    36: "Poluição marinha", 37: "Biodegradação", 38: "Porcentagem", 39: "Eletrodinâmica (carga elétrica)",
    40: "Quadrinhos e meio ambiente", 41: "Fermentação (equações)", 42: "Cinética química", 43: "Segunda Revolução Industrial",
    44: "Quadrinhos e ironia", 45: "Leitura de gráficos em inglês", 46: "Raciocínio lógico (divisibilidade)",
    47: "Progressão geométrica (soma infinita)", 48: "Radioatividade", 49: "Interpretação de texto", 50: "Interpretação de texto",
    51: "Eletromagnetismo e transmissão de dados", 52: "Revolução Francesa e mulheres", 53: "Gêneros textuais (discurso)",
    54: "Interlocução e formalidade",
}

FIGURAS = {
    "fig-q05": None, "fig-q20": None, "fig-q38": None, "fig-q51": None,   # caixas de texto/tabela (transcritas)
    "fig-apoio-53-54": None,                                              # caixa do discurso
    "fig-apoio-16-17": (7, 39, 405, 330, 696),                            # quadrinhos
    "fig-redacao": (22, 135, 235, 475, 471),                              # charge do Texto II
}
OK_FIGURAS = ["fig-q02", "fig-q03", "fig-q09", "fig-q11", "fig-q14", "fig-q35", "fig-q40", "fig-q44", "fig-q45", "fig-q46"]
OK = [3, 9, 11, 14, 40, 44, 46]
OK_APOIOS = ["26-28", "36-37", "41-42", "53-54"]

APOIOS = {
    "12-13": dict(texto=r"""
No início da epidemia de COVID-19, o governo chinês tomou uma série de medidas na tentativa de inibir a disseminação desse vírus, entre as quais, a suspensão da circulação de trens em três cidades: Wuhan, Huanggang e Ezhou.

Suponha que, na manhã anterior à suspensão de circulação dos trens, em uma estação, 36 passageiros foram selecionados e examinados. Constatou-se que:

- somente 20 dos passageiros selecionados estiveram em Wuhan ou em Huanggang;
- exatamente 6 desses 20 passageiros estiveram em Wuhan e em Huanggang; e
- nenhum desses 20 passageiros esteve em Ezhou.
"""),
    "16-17": dict(figura="fig-apoio-16-17", texto=r"""
(Quadrinhos em inglês — ver figura. 1º: uma cientista trabalha com cálculos — “The effort of many scientists”. 2º: um foguete é lançado — “One of the greatest technological challenges”. 3º: um satélite em órbita da Terra — “All of this to deliver internet...”. 4º: “To Billy”: um homem tira uma selfie com o celular e diz “The Earth is flat!!!!”.)

<small>&lt;https://tinyurl.com/vqlsr54&gt; Acesso em: 20.04.2022. Original colorido.</small>
"""),
    "32-33": dict(texto=r"""
O ODS 7 evoca a necessidade de se pensar em Energia Limpa e Acessível, assegurando o acesso confiável, sustentável e moderno.

Há pouco tempo circulou nas mídias sociais uma *fake news* de que um grande empresário havia encomendado uma embarcação de luxo movida a hidrogênio. O projeto de fato existia, mas não tinha relação com o empresário. O conceito base do projeto chamou atenção por contar com tecnologias que combinam hidrogênio e oxigênio para produzir eletricidade e água, assim evitando a queima de carvão e madeira para alimentar a embarcação.

A embarcação conta com 112 m de comprimento, espaço para 14 convidados e 31 tripulantes. Possui dois tanques de 28 toneladas cada, selados a vácuo, com hidrogênio líquido resfriado a –253 °C. Quando for entregue, a embarcação vai atingir 17 nós de velocidade e viajar por 3 750 milhas náuticas, cerca de 6 945 km.

<small>&lt;https://tinyurl.com/trf8o7x&gt; Acesso em: 10.04.2022. Adaptado.</small>
"""),
    "49-50": dict(texto=r"""
***Radioactive* Review**

Director Marjane Satrapi has made a stuffy and patronising drama that does a great disservice to its undeniably fascinating subject

(Avaliação: 1 de 5 estrelas.)

As of late, it appears that large sectors of the entertainment industry have joined in a nobly intended yet poorly executed project to promote an increased female presence in Stem fields. Call it the Hidden Figures effect if you like, but an increasing number of releases have featured girls and women exploring science and technology. While the real world would be undeniably bettered by gender parity in laboratories and other workplaces, this small movement has made for some frightfully bad art. The messaging errs without exception on the side of the heavy-handed, and characterization often suffers from an imperative to shape a human being into an exemplar of model behavior. When combined, entertainment and moral instruction can have disastrously unstable reactions.

<small>&lt;https://tinyurl.com/rysbdux&gt; Acesso em: 20.04.2022. Adaptado.</small>

**Glossário:** *stuffy*: chata; *patronizing*: paternalista; *Hidden Figures* (filme): Estrelas Além do Tempo
"""),
}

SUBST = {
    1: dict(enunciado=r"""
De acordo com um relatório da Organização Mundial da Saúde (OMS), publicado em 2021, 3 em cada 10 pessoas em todo o mundo não podiam lavar as mãos com água e sabão em casa durante a pandemia de COVID-19.

O documento afirma ainda que, sem uma injeção urgente de dinheiro, bilhões de pessoas em todo o mundo podem continuar sem acesso à água potável, ao saneamento e a serviços de higiene até 2030. Apesar dos dados alarmantes, o relatório apresentou algumas boas notícias sobre o acesso universal a serviços de água, saneamento e higiene. Entre os anos de 2016 a 2020, o acesso à água potável aumentou de 70 % para 74 %; os serviços de saneamento subiram de 47 % para 54 %; e instalações de lavagem das mãos com água e sabão passaram de 67 % para 71 %.

<small>&lt;https://tinyurl.com/msv3sc5r&gt; Acesso em: 21.04.2022. Adaptado.</small>

Analisando os dados trazidos pela reportagem, podemos concluir corretamente que
""", alternativas=dict(C="é possível erradicar a COVID-19 e aumentar a qualidade de vida das pessoas mais pobres oferecendo a elas acesso adequado a banheiros e a água potável.")),
    2: dict(enunciado=r"""
Considerando que a vida na Terra é fortemente dependente de água, entre os ODS destaca-se a melhoria da qualidade da água, a fim de se obter a água potável para todos.

O processo convencional de tratamento de água é dividido em etapas que aparecem numeradas no esquema (ver figura).

As etapas numeradas 3, 4 e 5 do esquema são denominadas, correta e respectivamente,
""", alternativas=dict(A="3: coagulação — 4: desinfecção — 5: filtração", B="3: filtração — 4: coagulação — 5: decantação",
                       C="3: floculação — 4: decantação — 5: filtração", D="3: decantação — 4: filtração — 5: floculação",
                       E="3: floculação — 4: decantação — 5: desinfecção")),
    4: dict(enunciado=r"""
É comum que a camada de gelo da Groenlândia derreta durante o verão do Hemisfério Norte. As altas temperaturas registradas em 2019 fizeram o fenômeno começar mais cedo. Só no mês de julho, a Groenlândia perdeu cerca de 198 bilhões de toneladas de gelo, o equivalente a \_\_\_\_\_\_\_\_\_\_ de piscinas olímpicas.

<small>&lt;https://tinyurl.com/qlk43pb&gt; Acesso em: 22.04.2022. Adaptado.</small>

Dados:

- Uma piscina olímpica tem a forma de um bloco retangular de dimensões 50 m de comprimento, 25 m de largura e 2 m de profundidade.
- Densidade do gelo: 0,9 kg/L
- 1 m³ = 1 000 L
- 1 t = 1 000 kg

O valor que preenche corretamente a lacuna do texto é
""", alternativas=dict(A="75 milhões.", C="75 bilhões.", D="80 bilhões.")),
    5: dict(enunciado=r"""
Existem soluções baratas e eficientes para resolver o problema da falta de água potável na região semiárida do país. Um exemplo de solução acessível é o Aqualuz, um dispositivo premiado pela ONU e desenvolvido por uma estudante da Bahia para a desinfecção de água armazenada em cisterna por meio da radiação solar.

A água armazenada na cisterna passa por um filtro que retém as partículas sólidas. Depois, ocorre a desinfecção da água com a exposição à radiação solar para eliminar microrganismos e impurezas, sem a utilização de compostos químicos nocivos à saúde.

O Aqualuz consegue purificar, a cada quatro horas, dez litros de água.

<small>&lt;https://tinyurl.com/2p8u5695&gt; Acesso em: 19.04.2022. Adaptado.</small>

A cerca das informações relacionadas ao tema tratado no texto, complete a frase:

> O Aqualuz gasta \_\_\_**I**\_\_\_ horas para tratar a água de uma cisterna de 240 litros e não utiliza \_\_\_**II**\_\_\_, que é uma substância simples nociva à saúde utilizada para desinfectar a água em uma etapa nas estações de tratamento.

Assinale a alternativa que preenche, correta e respectivamente, os espaços em branco.
""", alternativas=dict(A="I: 96 — II: cloreto de ferro (III)", B="I: 96 — II: cloro", C="I: 96 — II: sulfato de alumínio",
                       D="I: 44 — II: cloro", E="I: 44 — II: cloreto de ferro (III)"), figura=None, dependeFigura=False),
    8: dict(enunciado=r"""
Devido ao consumo exagerado de bebidas alcoólicas, vários problemas sociais e de saúde são ocasionados. O etilômetro (bafômetro) é um aparelho que mede a concentração de etanol no sangue de uma pessoa mediante análise do ar expirado.

A concentração em gramas por litro expressa a razão entre a massa do soluto dissolvido em um litro de solução.

Considere que uma pessoa adulta, após ingerir 100 mL de vinho, submeteu-se ao teste do etilômetro.

Supondo que todo etanol ingerido esteja diluído no sangue, é correto afirmar que a concentração de etanol no sangue dessa pessoa, apresentada pelo etilômetro é, em g/L, aproximadamente,

Dados:

- concentração de etanol no vinho = 80,2 g/L
- uma pessoa adulta apresenta, em média, 5 L de sangue
""", alternativas=dict(E="4,16.")),
    13: dict(enunciado=r"""
Escolhendo-se um passageiro ao acaso, dentre os selecionados e examinados, a probabilidade de ele ter estado em exatamente duas das três cidades citadas no texto é de
""", alternativas=dict(A=r"$\dfrac{1}{6}$.", B=r"$\dfrac{1}{3}$.", C=r"$\dfrac{5}{9}$.", D=r"$\dfrac{7}{9}$.", E=r"$\dfrac{17}{36}$.")),
    14: dict(enunciado=r"""
Considere os grupos A e B que não possuem acesso universal a serviços de água potável. O plano cartesiano da figura apresenta os gráficos com as previsões de essas populações atingirem o acesso universal a serviços de água potável nos próximos 15 anos.

Suponha que essas previsões tenham crescimentos lineares.

(Gráfico — ver figura: previsão de acesso a serviços de água potável (%) × anos, de 0 a 15; duas retas, Grupo A (contínua) e Grupo B (tracejada), com a marca de 100 %.)

Analise o gráfico e assinale a alternativa correta.
"""),
    15: dict(enunciado=r"""
Considere o excerto da música *Idiots are taking over*, da banda de punk rock NOFX.

(Trecho da letra, em inglês — ver imagem original da questão.)

<small>&lt;https://tinyurl.com/twd3lby&gt; Acesso em: 20.04.2022. Adaptado.</small>

**Glossário:** *fittest*: mais apto; *mob*: multidão; *worsen*: piorar; *inbred*: inato

Segundo o texto, é correto afirmar que
""", dependeFigura=True, revisao=["Letra de canção não transcrita: aparece na imagem original."]),
    20: dict(enunciado=r"""
João, preocupado com nosso planeta, irá instalar placas solares em sua residência. Para atender ao consumo de energia de sua casa, serão necessários 2 120 W de potência por dia.

Após estudar o problema, adquiriu módulos solares fotovoltaicos com forma retangular e as seguintes características:

- potência diária gerada por módulo: 265 W; e
- dimensão de cada módulo: 1,65 m por 1,00 m, com espessura desprezível.

Os módulos serão instalados no telhado, um ao lado do outro, sem sobreposição.

*Despreze quaisquer formas de perda de energia.*

Assinale a alternativa que apresenta a área total mínima, em m², que será ocupada pelos módulos que João deverá instalar para atender suas necessidades.
""", alternativas=dict(B="13,2", C="14,6"), figura=None, dependeFigura=False),
    22: dict(enunciado=r"""
Leia a reportagem publicada em 21.05.2019.

> Segundo estudo do Instituto Brasileiro de Economia da Fundação Getúlio Vargas, o índice que mede a desigualdade de renda dos brasileiros vem subindo consecutivamente desde 2015, e atingiu em março de 2019 o maior patamar desde o começo da série histórica em 2012.
>
> O estudo revela que a variação da renda média acumulada pelos 10 % mais pobres apresentou:
>
> - aumento de 10 % da renda acumulada, no período de 2012 a 2015; e
> - redução de 20 % da renda acumulada, no período de 2016 a março de 2019.

<small>&lt;https://tinyurl.com/5bh2rp9v&gt; Acesso em: 22.04.2022. Adaptado.</small>

A partir das informações do texto, assinale a alternativa que apresenta a queda acumulada na variação de renda da população mais pobre, de 2012 a março de 2019.
""", alternativas=dict(A="10 %", B="11 %", C="12 %", D="13 %", E="14 %")),
    29: dict(enunciado=r"""
Uma das metas estabelecidas pelos ODS é acabar com o tráfico de espécies da fauna e da flora. Suponha que, em uma determinada agência governamental,

- todas as investigações sobre tráfico de espécies ou são apenas casos que envolvem espécies da fauna ou são apenas casos que envolvem espécies da flora; e
- as investigações sobre casos que envolvem espécies da fauna não serão arquivadas.

É correto concluir que
"""),
    30: dict(alternativas=dict(B="Apesar de estarem em solo encharcado, as plantas desse bioma não absorvem água com eficiência devido às constantes temperaturas do solo abaixo de 5 °C e sofrem com a desidratação, processo chamado de seca fisiológica.")),
    35: dict(enunciado=r"""
A reciclagem terciária é a aplicação de processos químicos para quebrar os polímeros constituintes dos plásticos de modo a obter moléculas menores, os monômeros. Esse processo permite que o material, que antes era inutilizável, possa ser polimerizado para ser utilizado na fabricação de novos materiais.

Um dos processos utilizados na reciclagem terciária de polímeros como o policloreto de vinila (PVC) é a pirólise (decomposição pelo calor).

A pirólise do PVC libera ácido clorídrico, HCℓ (reação 1).

**Reação 1**: $\mathrm{PVC \rightarrow HC\ell + C_2H_4}$

Em seguida, o HCℓ gerado passa por um filtro onde é absorvido pelo hidróxido de cálcio, formando o cloreto de cálcio, X (reação 2).

**Reação 2**: $\mathrm{2\,HC\ell + Ca(OH)_2 \rightarrow 2\,H_2O + X}$

O nome do composto orgânico formado na reação 1 e a fórmula do composto X produzido na reação 2 são, respectivamente,
""", alternativas=dict(
        A=r"Reação 1: etino — Reação 2: $\mathrm{CaC\ell_2}$", B=r"Reação 1: etino — Reação 2: $\mathrm{C\ell Ca}$",
        C=r"Reação 1: eteno — Reação 2: $\mathrm{C\ell_2Ca}$", D=r"Reação 1: eteno — Reação 2: $\mathrm{CaC\ell}$",
        E=r"Reação 1: eteno — Reação 2: $\mathrm{CaC\ell_2}$"), figura=None, dependeFigura=False),
    38: dict(figura=None, dependeFigura=False),
    41: dict(enunciado=r"""
Nos biodigestores, ocorre a fermentação da Matéria Orgânica (MO) por microrganismos sem a presença de oxigênio com liberação de energia e de gases tais como $\mathrm{CH_4}$, $\mathrm{H_2}$, $\mathrm{H_2S}$, $\mathrm{CO_2}$, $\mathrm{NH_3}$, $\mathrm{N_2}$ e $\mathrm{H_2O}$.

De acordo com o texto, a equação química simplificada que descreve a fermentação ocorrida nos biodigestores é
""", alternativas=dict(
        A=r"$\mathrm{MO + energia \rightarrow CH_4 + H_2 + H_2S + CO_2 + NH_3 + N_2 + H_2O}$",
        B=r"$\mathrm{MO + O_2 + energia \rightarrow CH_4 + H_2 + H_2S + CO_2 + NH_3 + N_2 + H_2O}$",
        C=r"$\mathrm{MO \rightarrow CH_4 + H_2 + H_2S + CO_2 + NH_3 + N_2 + H_2O + energia}$",
        D=r"$\mathrm{MO + O_2 \rightarrow CH_4 + H_2 + H_2S + CO_2 + NH_3 + N_2 + H_2O + energia}$",
        E=r"$\mathrm{MO + energia \rightarrow CH_4 + H_2 + H_2S + CO_2 + NH_3 + N_2 + H_2O + O_2}$",
    ), dependeFigura=False),
    45: dict(enunciado=r"""
Leia as informações publicadas em 23.10.2019 no site da World Economic Forum.

> In terms of wealth per adult, the biggest winners were in Switzerland in the period 2018–2019, with a growth of \$17,790. Australia was at the other end of the scale, with losses of \$28,670 per adult, largely down to exchange rate effects. Australia lost 124,000 millionaires following a fall in average wealth, and was the only country recording a drop of more than 2 % in house prices (–6 %).

**Change in wealth per adult 2018-19, biggest gains and losses** (gráfico de barras em USD — ver figura. Ganhos, do maior para o menor: Switzerland, United States, Japan, Netherlands, New Zealand, Singapore, Israel, Canada, Spain. Perdas: Belgium, Turkey, Norway e, a maior, Australia.)

USD: American Dollar

<small>Fonte dos dados: &lt;https://tinyurl.com/rloougx&gt; Acesso em: 20.04.2022.</small>

Considerando as informações dadas sobre as riquezas de indivíduos entre 2018 e 2019, é correto afirmar que
"""),
    46: dict(enunciado=r"""
Aurora é uma garota de 10 anos que ama Lógica e Matemática. Certo dia, em sua sala de aula, foi proposto um desafio. Dentro de uma caixa trancada por um cadeado com segredo, havia vários bombons, e o primeiro aluno a descobrir o segredo ganharia os bombons.

Foram dadas as seguintes pistas:

- o segredo do cadeado é composto por 3 algarismos indo-arábicos distintos em ordem decrescente;
- algarismos divisores de 5 não fazem parte deste segredo;
- algarismos múltiplos de 3 não fazem parte deste segredo; e
- o maior algarismo do segredo é ímpar.

Com essas afirmações, Aurora foi a mais rápida e ganhou os bombons ao descobrir que o segredo é
"""),
    47: dict(enunciado=r"""
Uma pessoa, com 95 kg de massa, preocupada com sua saúde, resolveu procurar um médico especialista que lhe receitou uma dieta para emagrecimento saudável.

No primeiro trimestre, ela conseguiu reduzir 14 kg. A partir daí, a cada trimestre ela percebe que só consegue reduzir metade da massa reduzida no trimestre anterior. Suponha que essa dieta seja a única maneira para ela reduzir sua massa e que seja mantida indefinidamente.

Assim sendo, mantendo os parâmetros de redução de massa apresentados, sua massa se aproximará cada vez mais de

Lembre-se de que: Soma S dos infinitos termos de uma Progressão Geométrica: $S = \dfrac{a_1}{1-q}$, $-1 < q < 1$, em que $a_1$ é o termo inicial e $q$ é a razão da sequência.
""", alternativas=dict(A="55 kg.", B="60 kg.", C="62 kg.", D="67 kg.", E="70 kg.")),
    51: dict(enunciado=r"""
Leia as manchetes apresentadas, veiculadas em janeiro de 2020.

> Aplicativo de relacionamento usa inteligência artificial como arma contra o abuso
>
> <small>&lt;https://tinyurl.com/qufhtur&gt; Acesso em: 05.04.2022. Adaptado.</small>

> Inteligência artificial emitiu aviso sobre coronavírus em dezembro
>
> <small>&lt;https://tinyurl.com/uoj2s7w&gt; Acesso em: 05.04.2022. Adaptado.</small>

> A inteligência artificial invade o mundo da arte
>
> <small>&lt;https://tinyurl.com/vqyk5qy&gt; Acesso em: 05.04.2022. Adaptado.</small>

Metas propostas pela Agenda 2030 da ONU, tais como “Igualdade de Gênero” (ODS 5), “Saúde e Bem Estar” (ODS 3) e “Redução das Desigualdades” (ODS 10), recebem reforço com o uso de Inteligência Artificial (IA).

A IA tem sido uma aliada para estimular o consumo e a produção responsáveis de informações. Basicamente, se utiliza de algoritmos bem definidos para mapear, rastrear, coletar, analisar e armazenar rapidamente informações em forma de dados. Esses dados trafegam por toda a internet em forma de bits (*binary digits* ou dígitos binários) usando principalmente conceitos de Física.

Podemos afirmar que os campos da Física que apresentam correlação direta com essa transmissão de dados são
""", figura=None, dependeFigura=False),
}

REDACAO = dict(
    tema="Desigualdade de gênero e mercado de trabalho no Brasil contemporâneo",
    instrucao="A partir da coletânea apresentada, elabore um texto narrativo ou um texto dissertativo-argumentativo explorando o seguinte tema:",
    figura="fig-redacao",
    coletanea=r"""
**TEXTO I**

A desigualdade salarial de gênero é formada, muitas vezes, antes da entrada dos indivíduos no mercado de trabalho. No entanto, o mercado de trabalho pode funcionar como um reprodutor e consolidador dessa desigualdade. Por exemplo, algumas pessoas argumentam que mulheres, coincidentemente, têm preferência por certas profissões que pagam menos e, por isso, a desigualdade salarial não tem relação direta com a desigualdade de gênero.

Para diversos cientistas sociais, compreender como essas preferências profissionais são firmadas é muito importante. O essencial aqui seria perguntar o porquê de mulheres estarem concentradas em cursos como educação e humanidades, além de comporem apenas 20 % dos profissionais de Engenharia ou 40 % dos profissionais de Economia. Será que existe um incentivo menor, na nossa cultura como um todo, para mulheres seguirem carreiras nas áreas mais ligadas às engenharias?

<small>&lt;https://tinyurl.com/rfc4tbc&gt; Acesso em: 20.04.2022. Adaptado.</small>

**TEXTO II** (charge — ver figura: um homem lê o jornal e diz “Leu essa notícia, querida?! Estudo da Organização Internacional do Trabalho mostra que as mulheres trabalham mais do que os homens!”; a mulher, sobrecarregada de tarefas, responde “Tive tempo ainda não!”)

<small>&lt;https://tinyurl.com/3mfjdxmc&gt; Acesso em: 21.04.2022. Original colorido.</small>
""",
    orientacoes=r"""
- **Narração** – explore adequadamente os elementos desse gênero: fato(s), personagem(ns), tempo e lugar.
- **Dissertação** – selecione, organize e relacione os argumentos, fatos e opiniões para sustentar suas ideias e pontos de vista.

Ao elaborar seu texto: atribua um título; não o redija em versos; organize-o em parágrafos; empregue apenas a norma-padrão; não copie os textos da coletânea e da prova; faça um rascunho antes.
""",
)
