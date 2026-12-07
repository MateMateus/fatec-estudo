"""Leitura dos gabaritos oficiais (Fatec / CPS).

Lê a camada de texto do PDF e reconhece triplas (questão, alternativa, disciplina)
em qualquer um dos layouts conhecidos (numeração "1" ou "001", "C - Retificada",
"ANULADA" na coluna de alternativa ou na de disciplina).
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

import fitz  # PyMuPDF

DISCIPLINAS = {
    "MATEMATICA": "Matemática",
    "PORTUGUES": "Português",
    "INGLES": "Inglês",
    "FISICA": "Física",
    "QUIMICA": "Química",
    "BIOLOGIA": "Biologia",
    "HISTORIA": "História",
    "GEOGRAFIA": "Geografia",
    "RACIOCINIO LOGICO": "Raciocínio Lógico",
    "RAC LOGICO": "Raciocínio Lógico",
    "RAC. LOGICO": "Raciocínio Lógico",
    "MULTIDISCIPLINAR": "Multidisciplinar",
}


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).strip()
    return s


def _key(s: str) -> str:
    s = unicodedata.normalize("NFKD", _norm(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s.upper()).strip()


def disciplina_canonica(s: str) -> str | None:
    return DISCIPLINAS.get(_key(s))


def ler_gabarito(pdf: str | Path) -> dict:
    doc = fitz.open(str(pdf))
    texto = "\n".join(_norm(p.get_text()) for p in doc)
    m = re.search(r"Exame:\s*(\d{1,2})\s*/\s*(\d{1,2})\s*/\s*(\d{4})", texto)
    exame = f"{int(m.group(1)):02d}/{int(m.group(2)):02d}/{m.group(3)}" if m else None
    retificado = "RETIFIC" in _key(texto)

    toks = [t.strip() for t in texto.splitlines() if t.strip()]
    questoes: dict[int, dict] = {}
    k = 0
    while k < len(toks) - 2:
        a, b, c = toks[k], toks[k + 1], toks[k + 2]
        alt_m = re.fullmatch(r"([A-E])(\s*-\s*Retificad[ao])?", b, re.I)
        b_anulada = _key(b).startswith("ANULAD")
        if re.fullmatch(r"\d{1,3}", a) and (alt_m or b_anulada):
            c_anulada = _key(c).startswith("ANULAD")
            disc = disciplina_canonica(c)
            if disc is None and not c_anulada:
                k += 1
                continue
            n = int(a)
            questoes[n] = {
                "numero": n,
                "resposta": None if (b_anulada or c_anulada) else alt_m.group(1).upper(),
                "anulada": b_anulada or c_anulada,
                "retificada": bool(alt_m and alt_m.group(2)),
                "disciplina": disc,
                "disciplinaBruta": c,
            }
            k += 3
        else:
            k += 1
    return {"exame": exame, "retificado": retificado, "questoes": questoes}


if __name__ == "__main__":
    for f in sys.argv[1:]:
        g = ler_gabarito(f)
        qs = g["questoes"]
        n = max(qs) if qs else 0
        faltando = [i for i in range(1, n + 1) if i not in qs]
        print(f"{Path(f).name}: exame={g['exame']} retificado={g['retificado']} "
              f"questoes={len(qs)} faltando={faltando} "
              f"anuladas={[q['numero'] for q in qs.values() if q['anulada']]} "
              f"retificadas={[(q['numero'], q['resposta']) for q in qs.values() if q['retificada']]} "
              f"sem_disciplina={[q['numero'] for q in qs.values() if not q['disciplina']]}")
