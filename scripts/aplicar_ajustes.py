"""Combina a fonte automática (fonte.auto.py) com as correções manuais (ajustes.py) e grava fonte.py.

Uso: py -I -X utf8 scripts/aplicar_ajustes.py <ed>

ajustes.py define (todos opcionais, exceto TOPICOS e REDACAO):
  TOPICOS  = {numero: "tópico"}                       # obrigatório para as 54/60/64 questões
  SUBST    = {numero: dict(enunciado=..., alternativas={...} | {"C": ...}, figura=..., dependeFigura=...,
                           podeEmbaralhar=..., revisao=[...])}   # substitui só os campos informados
  OK       = [numeros]          # questões marcadas # REVISAR que conferi e estão corretas como extraídas
  APOIOS   = {"06-07": dict(texto=..., figura=...)}   # substitui campos de textos de apoio
  OK_APOIOS = ["08-10"]
  FIGURAS  = {"fig-q21": (pág, x0, y0, x1, y1) | None}  # None remove a figura automática
  OK_FIGURAS = ["fig-q21"]
  REDACAO  = dict(tema=..., instrucao=..., coletanea=..., orientacoes=..., figura=...)

Toda marca # REVISAR da fonte automática precisa ser resolvida (SUBST/OK, APOIOS/OK_APOIOS,
FIGURAS/OK_FIGURAS); as que sobrarem continuam em fonte.py e o montar.py se recusa a publicar.
"""
from __future__ import annotations

import re
import runpy
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def lit(s: str) -> str:
    s = s.strip("\n")
    if '"""' in s:
        s = s.replace('"""', "'''")
    if s.endswith("\\"):
        s += " "
    return 'r"""' + s + '"""'


def main(ed):
    pasta = RAIZ / "extracao" / ed
    auto_txt = (pasta / "fonte.auto.py").read_text(encoding="utf-8")
    auto = runpy.run_path(str(pasta / "fonte.auto.py"))
    aj = runpy.run_path(str(pasta / "ajustes.py")) if (pasta / "ajustes.py").exists() else {}

    marc_q = {int(n): m for n, m in re.findall(r"# REVISAR Q(\d+): (.*)", auto_txt)}
    marc_a = set(re.findall(r'"(\d\d-\d\d)": dict\(.*# REVISAR', auto_txt))
    marc_f = set(re.findall(r'"(fig-[\w-]+)": .*# REVISAR', auto_txt))

    topicos, subst, ok = aj.get("TOPICOS", {}), aj.get("SUBST", {}), set(aj.get("OK", []))
    ap_subst, ok_ap = aj.get("APOIOS", {}), set(aj.get("OK_APOIOS", []))
    fig_aj, ok_fig = aj.get("FIGURAS", {}), set(aj.get("OK_FIGURAS", []))

    figuras = dict(auto["FIGURAS"])
    for k, v in fig_aj.items():
        if v is None:
            figuras.pop(k, None)
        else:
            figuras[k] = v

    out = [f"# Fonte FINAL de {auto['ROTULO']} ({ed}) — gerada por aplicar_ajustes.py (fonte.auto.py + ajustes.py).",
           "# Não edite à mão: corrija em ajustes.py e rode o script de novo.",
           "# NÃO contém respostas: alternativa correta e disciplina vêm do gabarito oficial em montar.py.",
           f'EDICAO = "{ed}"', f'ROTULO = "{auto["ROTULO"]}"', f'EXAME = "{auto["EXAME"]}"', "", "FIGURAS = {"]
    for k, v in figuras.items():
        pend = k in marc_f and k not in fig_aj and k not in ok_fig
        out.append(f'    "{k}": {tuple(v)},' + ("  # REVISAR figura (auto)" if pend else ""))
    out += ["}", "", "APOIOS = {"]
    for ch, a in auto["APOIOS"].items():
        a = dict(a, **ap_subst.get(ch, {}))
        a["texto"] = re.sub(r"^\s*# REVISAR[^\n]*", "", a["texto"])  # marca que o gerador põe na 1ª linha
        if a.get("figura") and a["figura"] not in figuras:
            a["figura"] = None
        pend = ch in marc_a and ch not in ap_subst and ch not in ok_ap
        extra = f', figura="{a["figura"]}"' if a.get("figura") else ""
        out.append(f'    "{ch}": dict(questoes={a["questoes"]}{extra}, texto={lit(a["texto"])}),' + ("  # REVISAR apoio" if pend else ""))
    out += ["}", "", "",
            "def Q(numero, topico, enunciado, alternativas, figura=None, dependeFigura=False,",
            "      podeEmbaralhar=True, revisao=None):",
            "    return dict(numero=numero, topico=topico, enunciado=enunciado.strip(),",
            "                alternativas=alternativas, figura=figura, dependeFigura=dependeFigura,",
            "                podeEmbaralhar=podeEmbaralhar, revisao=revisao or [])", "", "", "QUESTOES = ["]
    sem_topico = []
    for q in auto["QUESTOES"]:
        n = q["numero"]
        s = subst.get(n, {})
        q = dict(q)
        for campo in ("enunciado", "figura", "dependeFigura", "podeEmbaralhar", "revisao"):
            if campo in s:
                q[campo] = s[campo]
        if "alternativas" in s:
            q["alternativas"] = dict(q["alternativas"], **s["alternativas"])
        if q.get("figura") and q["figura"] not in figuras:
            q["figura"] = None
        topico = topicos.get(n, "")
        if not topico:
            sem_topico.append(n)
        if n in marc_q and n not in subst and n not in ok:
            out.append(f"    # REVISAR Q{n}: {marc_q[n]}")
        out.append(f'    Q({n}, "{topico}", {lit(q["enunciado"])}, dict(')
        for k in "ABCDE":
            if k in q["alternativas"]:
                out.append(f'        {k}={lit(q["alternativas"][k])},')
        extras = []
        if q.get("figura"):
            extras.append(f'figura="{q["figura"]}"')
        if q.get("dependeFigura"):
            extras.append("dependeFigura=True")
        if not q.get("podeEmbaralhar", True):
            extras.append("podeEmbaralhar=False")
        if q.get("revisao"):
            extras.append(f"revisao={q['revisao']!r}")
        out.append("    )" + "".join(", " + e for e in extras) + "),")
        out.append("")
    out += ["]", ""]
    red = aj.get("REDACAO")
    if red:
        out.append("REDACAO = dict(")
        for campo in ("tema", "instrucao", "figura", "coletanea", "orientacoes"):
            v = red.get(campo)
            out.append(f"    {campo}={lit(v) if isinstance(v, str) else repr(v)},")
        out.append(")")
    else:
        out.append("REDACAO = None  # REVISAR: proposta de redação não transcrita em ajustes.py")
    (pasta / "fonte.py").write_text("\n".join(out) + "\n", encoding="utf-8")
    pend = sum(1 for l in out if "REVISAR" in l)
    print(f"{ed}: fonte.py gravada · {pend} pendência(s) · sem tópico: {sem_topico or 'nenhuma'}")


if __name__ == "__main__":
    main(sys.argv[1])
