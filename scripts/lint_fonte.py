"""Aponta trechos suspeitos de formatação perdida na fonte de uma edição.
Uso: py -I -X utf8 scripts/lint_fonte.py <ed>
"""
import re
import runpy
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
REGRAS = [
    ("potência de 10 sem expoente", re.compile(r"[x×]\s?10(?![\d^{,])(?!\s?\^)|\b10\s(?:m/s|m|s|kWh|J|kg|km|W|Hz|N)\b(?![²³])")),
    ("unidade com expoente perdido", re.compile(r"\b(?:c?m|km|dm|mm)[23]\b")),
    ("fórmula química sem índice", re.compile(r"(?<![\w$])(?:[A-Z][a-z]?\d?){1,4}[A-Z][a-z]?\d(?![\d,.%])(?![^$]*\$)")),
    ("lixo de índice/expoente", re.compile(r"<small>[^<]{0,4}</small>")),
    ("espaço antes de pontuação", re.compile(r"\w\s+[,.;:](?=\s|$)")),
    ("lacuna I/II solta", re.compile(r"\b(?:I{1,3}|IV)\s+(?:I{1,3}|IV)\b")),
]


def main(ed):
    arq = RAIZ / "extracao" / ed / "fonte.py"
    if not arq.exists():
        arq = arq.with_name("fonte.auto.py")
    f = runpy.run_path(str(arq))
    achados = 0
    def ver(rotulo, texto):
        nonlocal achados
        for nome, rx in REGRAS:
            for m in rx.finditer(texto):
                ctx = texto[max(0, m.start() - 30): m.end() + 20].replace("\n", " ")
                print(f"{rotulo}: [{nome}] …{ctx}…")
                achados += 1
    for ch, a in f["APOIOS"].items():
        ver(f"apoio {ch}", a["texto"])
    for q in f["QUESTOES"]:
        ver(f"Q{q['numero']}", q["enunciado"])
        for k, v in q["alternativas"].items():
            ver(f"Q{q['numero']}{k}", v)
        vals = [v.strip() for v in q["alternativas"].values()]
        if len(set(vals)) < len(vals):
            print(f"Q{q['numero']}: [alternativas repetidas] {vals}")
            achados += 1
    print(f"— {achados} achado(s)")


if __name__ == "__main__":
    main(sys.argv[1])
