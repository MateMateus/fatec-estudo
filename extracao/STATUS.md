# Status do material (conferido em 16/11/2026)

Arquivos originais em `Downloads` → copiados e renomeados para `provas/` pela data "Exame:" da capa.

| Edição | Exame | Prova | Gabarito | Questões (capa / gabarito) | Situação |
|---|---|---|---|---|---|
| 2026-2 | 28/06/2026 | Prova.pdf | — falta | 60 / — | simulado (reservada) — **falta gabarito** |
| 2026-1 | 14/12/2025 | Prova (1).pdf | — falta | 60 / — | simulado (reservada) — **falta gabarito** |
| 2025-2 | 29/06/2025 | Prova (2).pdf | — falta | 64 / — | fora do banco — **falta gabarito** |
| 2024-2 | 30/06/2024 | Prova (3).pdf | Gabarito_retificado.pdf (RETIFICADO) | 54 / 54 | **extraída** · Q44 retificada = C |
| 2024-1 | 07/01/2024 | Prova (4).pdf | Gabarito (4).pdf | 54 / 54 | **extraída** |
| 2023-2 | 25/06/2023 | Prova (5).pdf | Gabarito (5).pdf (RETIFICADO) | 54 / 54 | **extraída** · Q39 anulada |
| 2023-1 | 08/01/2023 | Prova (6).pdf | Gabarito (6).pdf | 54 / 54 | **extraída** |
| 2022-2 | 17/07/2022 | Prova (7).pdf | Gabarito (7).pdf | 54 / 54 | **extraída** |
| 2020-1 | 08/12/2019 | Prova (8).pdf | Gabarito-retificado.pdf | 54 / 54 | **extraída** · Q51, Q52 anuladas |
| 2019-2 | 30/06/2019 | — falta | Gabarito (8).pdf (RETIFICADO) | — / 54 | fora do banco — **falta prova** · Q34 anulada |
| 2019-1 | 09/12/2018 | — falta | Gabarito (9).pdf | — / 54 | fora do banco — **falta prova** · Q30 anulada |
| 2018-2 | 01/07/2018 | Prova (9).pdf | Gabarito (10).pdf (= (2) = Gabarito.pdf) | 54 / 54 | **extraída** · Q32, Q34 anuladas |
| 2018-1 | 14/01/2018 | Prova (10).pdf | Gabarito (1).pdf (= (3) = (11)) | 54 / 54 | **extraída** |

Cópias idênticas descartadas (mesmo MD5): Gabarito (3).pdf, Gabarito (11).pdf (2018-1); Gabarito (2).pdf, Gabarito.pdf (2018-2).

Observação: o arquivo `Gabarito-retificado.pdf` (2020-1) não traz a palavra "RETIFICADO" no conteúdo; as
questões 51 e 52 aparecem com letra na coluna "Alternativa" e "ANULADA" na coluna "Disciplina".
Foram tratadas como anuladas (confere com o inventário).

## Pipeline (para incluir uma prova nova, ex.: quando chegar o gabarito de 2025-2)

1. `py -I -X utf8 scripts/segmentar.py provas/<ed>_prova.pdf extracao/<ed> public/questoes/<ed>`
   → `rascunho.json` + recortes "ver original" (lida com coluna única, duas colunas e layout misto).
2. `py -I -X utf8 scripts/gerar_fonte.py <ed> "<rótulo>" <AAAA-MM-DD>` → `fonte.auto.py` (rascunho com marcas `# REVISAR`).
3. Revisão manual em `extracao/<ed>/ajustes.py` (tópicos, fórmulas em LaTeX, tabelas, figuras, redação).
   Ferramentas: `scripts/folha.py` (folha de contato dos recortes), `scripts/lint_fonte.py` (formatação perdida).
4. `py -I -X utf8 scripts/aplicar_ajustes.py <ed>` → `fonte.py` (falha se sobrar marca `REVISAR` sem decisão).
5. `py -I -X utf8 scripts/montar.py <ed>` → `public/data/<ed>.json` (resposta e disciplina do gabarito oficial),
   figuras e `relatorio.md`. Recusa publicar se a contagem divergir do inventário ou houver pendência.
6. `py -I -X utf8 scripts/preview.py <ed>` → `preview.html` para conferência visual.

Para refazer tudo do zero basta rodar 1, 2, 4 e 5: as correções manuais ficam em `ajustes.py` e são reaplicadas.
7. **Fase 2 — explicações:** escrever `extracao/<ed>/explicacoes.py` (uma entrada `X(...)` por questão não anulada:
   `dica1`, `dica2`, `resolucao`, `porQueErrada` com uma linha por alternativa errada). `montar.py` confere se a
   letra da explicação é a do gabarito oficial. Questão sem explicação, ou com `confere=False`, fica **fora do treino**.
   Use `py -I -X utf8 scripts/cartoes.py <ed>` para listar enunciado + alternativas + gabarito ao escrever.
8. Se a prova trouxer um tópico novo, acrescentar o resumo em `extracao/resumos.py` e rodar
   `py -I -X utf8 scripts/resumos.py` → `public/data/topicos.json` (falha se faltar resumo para algum tópico em uso).
