# Relatório da Fase 2 — Explicações

Todas as explicações foram **geradas por IA** e ficam gravadas nos JSONs; o site não chama IA.

## Números

| Edição | Questões | Anuladas | Com explicação | No treino | Fora do treino (revisão) |
|---|---|---|---|---|---|
| 2024-2 | 54 | 0 | 54 | 54 | — |
| 2024-1 | 54 | 0 | 54 | 53 | Q26 |
| 2023-2 | 54 | 1 (Q39) | 53 | 53 | — |
| 2023-1 | 54 | 0 | 54 | 54 | — |
| 2022-2 | 54 | 0 | 54 | 54 | — |
| 2020-1 | 54 | 2 (Q51, Q52) | 52 | 52 | — |
| 2018-2 | 54 | 2 (Q32, Q34) | 52 | 52 | — |
| 2018-1 | 54 | 0 | 54 | 53 | Q36 |
| **Total** | **432** | **5** | **427** | **425** | **2** |

- 77 resumos de teoria (um por tópico em uso, 5 a 10 linhas cada) em `public/data/topicos.json`.
- 754 fórmulas nas explicações e resumos renderizadas com KaTeX: 0 erros.

## Como cada explicação foi feita

1. Leitura do enunciado, alternativas e figura (a imagem original foi aberta sempre que a questão depende dela:
   gráficos, mapas, charges, diagramas, balanças, enigmas).
2. Resolução própria **antes** de olhar o gabarito; depois, comparação com a letra do gabarito oficial.
3. `montar.py` recusa publicar se a letra da explicação for diferente da oficial, ou se faltar `dica1`, `dica2`,
   `resolucao` ou a linha de alguma alternativa errada.

## Fora do treino (resolução não chegou ao gabarito)

Seguindo a regra “não force”, estas questões ficam com explicação gravada, mas **fora do treino** até você conferir:

- **2024-1 Q26** — a contagem dos 36 espaços da mandala não pôde ser verificada com segurança a partir da imagem.
- **2018-1 Q36** — pela equação de Gauss (p = 25 cm, p' = 5 cm) a vergência dá **24 di**; o gabarito oficial é
  **20 di**, que só sai usando f ≈ p' = 5 cm (objeto muito distante). O enunciado também tem a fórmula com erro
  de digitação (“1/f = 1/p = 1/p′”). Se você aceitar a leitura do gabarito, basta mudar `confere=False` para
  `confere=True` em `extracao/2018-1/explicacoes.py` e rodar `montar.py 2018-1`.

## Observações registradas nas próprias explicações

- **2023-2 Q40** — a conta oficial (280 ÷ 227 ≈ 1,23 °C) usa o número de “Calories” do rótulo como se fosse cal;
  a explicação avisa que, em rigor, a Caloria de rótulo vale 1 kcal.
- **2018-2 Q33** — a projeção pela média de crescimento dá ≈ 167,4; o gabarito (166,96) é a alternativa mais
  próxima, como pede o “aproximadamente”.
- **2020-1 Q20** — a questão fala em “moléculas” de NaHCO₃ (composto iônico); a explicação comenta isso sem mudar a conta.
- **2023-2 Q12** — a “vista lateral” é lida como o formato da face lateral (lado oblíquo 13 cm), que é o que leva ao
  gabarito (1220 cm²).

## Direitos autorais

Letras de música (2022-2 Q15) e o poema longo (2018-2 Q54) **não** são reproduzidos nas explicações; o texto remete
à imagem original da questão.

## Onde está cada coisa

- `extracao/<ed>/explicacoes.py` — explicações por prova (fonte editável).
- `extracao/resumos.py` — resumos por tópico; `scripts/resumos.py` gera `public/data/topicos.json`.
- `public/data/<ed>.json` — cada questão traz `explicacao: {dica1, dica2, resolucao, porQueErrada}` e `noTreino`.
