"""Gera um rascunho de extracao/<ed>/fonte.py a partir do rascunho.json (camada de texto).

Uso: py -I -X utf8 scripts/gerar_fonte.py <ed> "<rótulo>" <AAAA-MM-DD>

O arquivo gerado é o PONTO DE PARTIDA da revisão manual: questões com indícios de
fórmula quebrada, figura ou texto fora de ordem recebem a marca  # REVISAR: <motivo>
e um tópico vazio. Nenhuma resposta é escrita aqui.
Não sobrescreve um fonte.py existente (grava fonte.auto.py nesse caso).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RE_ALT = re.compile(r"^\(([A-E])\)\s*(.*)$")
RE_LIXO = re.compile(r"^·?\s*([0-9+\-–−.,]{1,4}|[a-zA-Z]{1,2}|\.)\s*$")


def eh_verso(linhas, i):
    """Linha i faz parte de um bloco de >= 4 linhas curtas seguidas (poema/letra de música)."""
    def curta(l):
        t = l.lstrip("·").strip()
        return not l.startswith("·") and 0 < len(t) < 62 and not RE_ALT.match(t)
    if not curta(linhas[i]):
        return False
    a = i
    while a > 0 and curta(linhas[a - 1]):
        a -= 1
    z = i
    while z + 1 < len(linhas) and curta(linhas[z + 1]):
        z += 1
    if z - a + 1 < 4:
        return False
    # em colunas estreitas a prosa também tem linhas curtas; verso costuma começar com maiúscula
    seguintes = [linhas[k].lstrip("·*").strip() for k in range(a + 1, z + 1)]
    maiusc = sum(1 for t in seguintes if t[:1].isupper() or t[:1].isdigit() or t[:1] in "“\"«(")
    return maiusc >= 0.6 * len(seguintes)


def juntar(linhas: list[str]) -> str:
    """Une linhas quebradas em parágrafos; linhas de fonte pequena (·) viram <small>.
    Blocos de versos mantêm a quebra de linha (markdown: dois espaços no fim)."""
    pars, atual = [], ""
    versos = [eh_verso(linhas, i) for i in range(len(linhas))]
    for i, l in enumerate(linhas):
        if versos[i]:
            t = l.strip()
            if i > 0 and versos[i - 1]:
                atual += "  \n" + t  # continua o bloco de versos
            else:
                if atual:
                    pars.append(atual)
                atual = t
            if i + 1 >= len(linhas) or not versos[i + 1]:
                pars.append(atual)
                atual = ""
            continue
        pequeno = l.startswith("·")
        t = l.lstrip("·").strip()
        if not t:
            continue
        if pequeno:
            if atual:
                pars.append(atual)
                atual = ""
            t = t.replace("<", "&lt;").replace(">", "&gt;")
            if pars and pars[-1].startswith("<small>") and not pars[-1].endswith(("Adaptado.</small>", ".</small>")):
                pars[-1] = pars[-1][:-8] + " " + t + "</small>"
            else:
                pars.append(f"<small>{t}</small>")
            continue
        if t.startswith("•"):
            if atual:
                pars.append(atual)
            atual = "- " + t.lstrip("• ").strip()
            continue
        if not atual:
            atual = t
        elif atual.endswith("-") and not atual.endswith(" -"):
            atual += t
        else:
            atual += " " + t
        if len(t) < 70 and re.search(r"[.:;?!”\"]$", t):
            pars.append(atual)
            atual = ""
    if atual:
        pars.append(atual)
    # itens de lista ficam juntos
    out = []
    for p in pars:
        if out and p.startswith("- ") and out[-1].startswith("- "):
            out[-1] += "\n" + p
        else:
            out.append(p)
    texto = "\n\n".join(out).replace("$", r"\$")
    texto = re.sub(r"\*\*(\s+)\*\*", r"\1", texto)  # negrito que atravessa a quebra de linha
    # expoente de unidade perdido na camada de texto: "450 cm2" -> "450 cm²" (só logo após um número)
    texto = re.sub(r"(\d)\s?(k?m|cm|dm|mm)([23])\b", lambda m: f"{m.group(1)} {m.group(2)}{'²' if m.group(3) == '2' else '³'}", texto)
    return texto


def limpar_negrito(l: str) -> str:
    l = re.sub(r"\*\*(\([A-E]\))\*\*", r"\1", l)          # (A) em negrito
    l = re.sub(r"^(·?)\*\*(\([A-E]\))\s*", r"\1\2 **", l)   # "**(A) texto**"
    return l


def analisar(q) -> tuple[str, dict, list[str]]:
    q = dict(q, linhas=[limpar_negrito(l) for l in q["linhas"]])
    linhas = [l for l in q["linhas"] if not re.match(r"^(\*\*)?Quest[aã]o\s*\d*(\*\*)?(\s*\*?\*?\d+\*?\*?)?$", l.lstrip("·"), re.I)]
    linhas = [l for l in linhas if not re.fullmatch(r"(\*\*)?\d{1,2}(\*\*)?", l.strip())]
    # faixas de seção por disciplina (provas antigas): "MATEMÁTICA", "HISTÓRIA" ...
    secao = r"(MULTIDISCIPLINAR|RACIOC[IÍ]NIO L[OÓ]GICO|MATEM[AÁ]TICA|PORTUGU[EÊ]S|INGL[EÊ]S|F[IÍ]SICA|QU[IÍ]MICA|BIOLOGIA|HIST[OÓ]RIA|GEOGRAFIA)"
    linhas = [re.sub(r"\s*\*\*" + secao + r"\*\*\s*$", "", l) for l in linhas
              if not re.fullmatch(r"·?(\*\*)?" + secao + r"(\*\*)?", l.strip())]
    motivos = []
    i0 = next((i for i, l in enumerate(linhas) if RE_ALT.match(l.lstrip("·"))), len(linhas))
    enun, resto = linhas[:i0], linhas[i0:]
    alts, cur = {}, None
    sobra_pos = []
    for l in resto:
        m = RE_ALT.match(l.lstrip("·"))
        if m:
            cur = m.group(1)
            alts[cur] = [m.group(2)]
        elif cur:
            if l.startswith("·") and len(l) > 12:
                sobra_pos.append(l)  # provável fonte/citação após as alternativas
            else:
                alts[cur].append(l)
    lixo = [l for l in linhas if RE_LIXO.match(l)]
    if lixo:
        motivos.append(f"fórmula/índices soltos ({len(lixo)} linhas)")
    if sorted(alts) != list("ABCDE"):
        motivos.append(f"alternativas detectadas: {''.join(sorted(alts))}")
    if q["figurasRaster"] or q["desenhosVetoriais"] > 8:
        motivos.append(f"figura? raster={len(q['figurasRaster'])} vetoriais={q['desenhosVetoriais']}")
    pequenas = [l for l in enun if l.startswith("·") and len(l) > 3]
    if len(pequenas) > 3:
        motivos.append("muitas linhas de fonte pequena (tabela/figura com texto)")
    if sobra_pos:
        motivos.append("texto após as alternativas")
    alt_txt = {k: juntar(v).replace("\n\n", " ") for k, v in alts.items()}
    return juntar(enun + sobra_pos), alt_txt, motivos


def main(ed, rotulo, exame):
    rasc = json.loads((RAIZ / "extracao" / ed / "rascunho.json").read_text(encoding="utf-8"))
    out = [
        f"# Fonte — Vestibular Fatec {rotulo} (gerada por gerar_fonte.py; revisar marcas # REVISAR)",
        "# NÃO contém respostas: alternativa correta e disciplina vêm do gabarito oficial em montar.py.",
        f'EDICAO = "{ed}"', f'ROTULO = "{rotulo}"', f'EXAME = "{exame}"', "",
        "FIGURAS = {",
    ]
    def fig(nome, reg):
        if not reg["figurasRaster"]:
            return None
        f = max(reg["figurasRaster"], key=lambda f: (f[3] - f[1]) * (f[4] - f[2]))
        out.append(f'    "{nome}": ({f[0]}, {f[1]}, {f[2]}, {f[3]}, {f[4]}),  # REVISAR figura (auto)')
        return nome
    figs_q = {q["numero"]: fig(f"fig-q{q['numero']:02d}", q) for q in rasc["questoes"]}
    figs_a = {tuple(a["questoes"]): fig(f"fig-apoio-{a['questoes'][0]:02d}-{a['questoes'][-1]:02d}", a) for a in rasc["apoios"]}
    out += ["}", "", "APOIOS = {"]
    for a in rasc["apoios"]:
        ch = f"{a['questoes'][0]:02d}-{a['questoes'][-1]:02d}"
        linhas = a["linhas"]
        linhas = [limpar_negrito(l) for l in linhas]
        if linhas and re.match(r"^(\*\*)?(Leia|Analise|Observe)", linhas[0]):
            # remove o banner "Leia ... para responder às questões ..." (1 ou 2 linhas)
            # o banner ocupa 1 linha, ou 2 quando a 1ª não termina no número da questão
            fim_1a = re.search(r"\d{1,2}\.?\s*$", linhas[0].replace("**", ""))
            seg_banner = len(linhas) > 1 and re.match(r"^(de\s+)?(números?\s+)?\d{1,2}\b|^.{0,40}quest", linhas[1].replace("**", ""))
            k = 1 if fim_1a or not seg_banner else 2
            linhas = linhas[k:]
        marca = ""
        if any(RE_LIXO.match(l) for l in linhas) or a["figurasRaster"] or a["desenhosVetoriais"] > 8:
            marca = f"  # REVISAR: figura/fórmula? raster={len(a['figurasRaster'])} vet={a['desenhosVetoriais']}"
        fa = figs_a.get(tuple(a["questoes"]))
        extra = f', figura="{fa}"' if fa else ""
        out.append(f'    "{ch}": dict(questoes={a["questoes"]}{extra}, texto=r"""{marca}')
        out.append(juntar(linhas))
        out.append('"""),')
    out += ["}", "", "",
            "def Q(numero, topico, enunciado, alternativas, figura=None, dependeFigura=False,",
            "      podeEmbaralhar=True, revisao=None):",
            "    return dict(numero=numero, topico=topico, enunciado=enunciado.strip(),",
            "                alternativas=alternativas, figura=figura, dependeFigura=dependeFigura,",
            "                podeEmbaralhar=podeEmbaralhar, revisao=revisao or [])", "", "", "QUESTOES = ["]
    for q in rasc["questoes"]:
        enun, alts, motivos = analisar(q)
        if motivos:
            out.append(f"    # REVISAR Q{q['numero']}: " + "; ".join(motivos))
        out.append(f'    Q({q["numero"]}, "", r"""')
        out.append(enun)
        out.append('""", dict(')
        for k in "ABCDE":
            v = alts.get(k, "").replace('"""', "'''")
            out.append(f'        {k}=r"""{v}""",')
        fq = figs_q.get(q["numero"])
        vet = q["desenhosVetoriais"] > 8
        extras = []
        if fq:
            extras.append(f'figura="{fq}", dependeFigura=True')
        elif vet:
            extras.append("dependeFigura=True")
        out.append("    )" + ("".join(", " + e for e in extras)) + "),")
        out.append("")
    out.append("]")
    out.append("")
    if rasc.get("redacao"):
        out.append('REDACAO = dict(tema="", instrucao="", figura=None, orientacoes="", coletanea=r"""  # REVISAR: redação')
        out.append(juntar(rasc["redacao"]["linhas"]))
        out.append('""")')
    else:
        out.append("REDACAO = None  # REVISAR: proposta de redação não encontrada automaticamente")
    destino = RAIZ / "extracao" / ed / "fonte.auto.py"  # combinada com ajustes.py por aplicar_ajustes.py
    destino.write_text("\n".join(out) + "\n", encoding="utf-8")
    n = sum(1 for l in out if l.startswith("    # REVISAR Q"))
    print(f"{destino.relative_to(RAIZ)}: {len(rasc['questoes'])} questões, {n} marcadas para revisão")


if __name__ == "__main__":
    main(*sys.argv[1:4])
