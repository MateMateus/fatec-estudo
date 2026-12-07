"""Gera public/data/topicos.json a partir de extracao/resumos.py e confere a cobertura.

Falha se algum tópico usado em public/data/<ed>.json não tiver resumo, ou se algum resumo
fugir de 5 a 10 linhas. Uso: py -I -X utf8 scripts/resumos.py
"""
import json
import runpy
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
mod = runpy.run_path(str(RAIZ / "extracao" / "resumos.py"))
RESUMOS, DISCIPLINA = mod["RESUMOS"], mod["DISCIPLINA"]

uso = Counter()
for arq in sorted((RAIZ / "public" / "data").glob("20*.json")):
    for q in json.loads(arq.read_text(encoding="utf-8"))["questoes"]:
        if not q["anulada"]:
            uso[q["topico"]] += 1

erros = []
for t in sorted(uso):
    if t not in RESUMOS:
        erros.append(f"sem resumo: {t}")
    if t not in DISCIPLINA:
        erros.append(f"sem disciplina: {t}")
for t, linhas in RESUMOS.items():
    if not 5 <= len(linhas) <= 10:
        erros.append(f"{t}: {len(linhas)} linhas (esperado 5 a 10)")
    if any("TODO" in l or not l.strip() for l in linhas):
        erros.append(f"{t}: linha vazia ou TODO")
if erros:
    print("\n".join(erros))
    sys.exit(1)

saida = {
    "geradoPorIA": True,
    "topicos": {
        t: {"disciplina": DISCIPLINA[t], "questoes": uso.get(t, 0), "resumo": RESUMOS[t]}
        for t in sorted(RESUMOS, key=lambda x: (DISCIPLINA[x], x))
    },
}
(RAIZ / "public" / "data" / "topicos.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(RESUMOS)} resumos gravados; {len(uso)} tópicos em uso, todos cobertos.")
sem_uso = sorted(set(RESUMOS) - set(uso))
if sem_uso:
    print("Resumos ainda sem questões:", ", ".join(sem_uso))
