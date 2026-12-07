"""Imprime cartões compactos (texto de apoio, enunciado, alternativas e gabarito OFICIAL) para escrever as explicações.
Uso: py -I -X utf8 scripts/cartoes.py <ed> [de] [ate]
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ed = sys.argv[1]
de = int(sys.argv[2]) if len(sys.argv) > 2 else 1
ate = int(sys.argv[3]) if len(sys.argv) > 3 else 99
d = json.loads((RAIZ / "public" / "data" / f"{ed}.json").read_text(encoding="utf-8"))


def limpo(t):
    t = re.sub(r"<small>.*?</small>", "", t, flags=re.S)
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "[fig]", t)
    return re.sub(r"\n{2,}", "\n", t).strip()


vistos = set()
for q in d["questoes"]:
    if not (de <= q["numero"] <= ate) or q["anulada"]:
        continue
    a = q["apoioId"]
    if a and a not in vistos:
        vistos.add(a)
        print(f"=== APOIO {d['apoios'][a]['questoes']}\n{limpo(d['apoios'][a]['texto'])}")
    fig = " [FIG]" if (q["figura"] or q["dependeFigura"]) else ""
    print(f"--- Q{q['numero']} [{q['disciplina']} / {q['topico']} / {q['assunto']}]{fig} GABARITO={q['resposta']}")
    print(limpo(q["enunciado"]))
    for L in "ABCDE":
        print(f"({L}) {limpo(q['alternativas'][L])}")
