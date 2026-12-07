"""Segmenta um caderno de questões da Fatec em questões e textos de apoio.

Uso: py -I -X utf8 scripts/segmentar.py provas/2024-2_prova.pdf extracao/2024-2 public/questoes/2024-2

Gera:
  <saida>/rascunho.json  — texto bruto por questão (linhas na ordem de leitura), textos de
                            apoio, proposta de redação e indícios de figura.
  <img>/qNN.webp          — recorte(s) da questão original (qNN.webp, qNN-2.webp ...)
  <img>/apoio-NN-MM.webp  — recorte do texto de apoio compartilhado

Layout: cada página vira uma sequência de REGIÕES de leitura. Página de coluna única = uma
região; página em duas colunas = faixas de largura total + coluna esquerda + coluna direita.
Questões e apoios são cortados ao longo desse fluxo, então funcionam nos dois formatos.

Marcador de questão: aceita "Questão" e o número em palavras separadas (mesma linha
visual) ou juntos ("Questão 01", "QUESTÃO 1"). A contagem é validada depois (montar.py).
"""
from __future__ import annotations

import io
import json
import re
import sys
import unicodedata
from pathlib import Path

import fitz
from PIL import Image

MARGEM_TOPO = 18
RE_RODAPE = re.compile(r"^(\d{1,2}\s*)?VESTIBULAR\s+\d|^\d{1,2}$|Fatec\s*\d{0,2}$|^\d{1,2}\s+VESTIBULAR", re.I)
ZOOM = 2.2

RE_JUNTO = re.compile(r"^QUEST[AÃ]O\s*(\d{1,2})\b", re.I)
RE_SO_PALAVRA = re.compile(r"^QUEST[AÃ]O$", re.I)
RE_APOIO = re.compile(r"(?:responder|resolver)\s+(?:à|a)s?\s+quest(?:ões|ão)\s+(?:de\s+)?(?:números?\s+)?"
                      r"(\d{1,2})\s+(?:e|a)\s+(\d{1,2})", re.I)
RE_SECAO = re.compile(r"(MULTIDISCIPLINAR|RACIOC[IÍ]NIO L[OÓ]GICO|MATEM[AÁ]TICA|PORTUGU[EÊ]S|INGL[EÊ]S|F[IÍ]SICA|QU[IÍ]MICA|BIOLOGIA|HIST[OÓ]RIA|GEOGRAFIA)")
RE_REDACAO = re.compile(r"(PROPOSTA\s+DE\s+)?REDA[ÇC][ÃA]O", re.I)


def norm(s: str) -> str:
    return unicodedata.normalize("NFKC", s).replace(" ", " ")


# --------------------------------------------------------------------------- spans e layout
_CACHE: dict = {}


def spans_da_pagina(page):
    k = ("spans", page.number)
    if k in _CACHE:
        return _CACHE[k]
    brutas = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            for sp in l["spans"]:
                t = norm(sp["text"])
                if not t.strip():
                    continue
                x0, y0, x1, y1 = sp["bbox"]
                negrito = bool(sp["flags"] & 16) or bool(re.search(r"Bold|Black|Heavy", sp["font"]))
                brutas.append({"x0": x0, "y0": y0, "x1": x1, "y1": y1, "t": t, "size": sp["size"], "b": negrito})
    por_texto, spans = {}, []
    for s in brutas:  # remove duplicatas ("negrito falso": mesmo texto quase na mesma posição)
        t = s["t"].strip()
        if any(abs(o["x0"] - s["x0"]) < 8 and abs(o["y0"] - s["y0"]) < 4 for o in por_texto.get(t, [])):
            continue
        por_texto.setdefault(t, []).append(s)
        spans.append(s)
    _CACHE[k] = spans
    return spans


def fundo_util(page):
    """Limite inferior do conteúdo: topo do rodapé (texto "VESTIBULAR ... Fatec") ou fim da página."""
    # o rodapé ocupa só um canto; o texto dele é filtrado em linhas_na_regiao
    return page.rect.height - 4


def split_da_pagina(page):
    """Coordenada x da divisão entre colunas, ou None se a página é de coluna única."""
    k = ("split", page.number)
    if k in _CACHE:
        return _CACHE[k]
    W = page.rect.width
    fundo = fundo_util(page)
    blocos = [b for b in page.get_text("blocks") if b[4].strip() and b[1] < fundo]
    direita = [b for b in blocos if 0.42 * W < b[0] < 0.62 * W and b[2] < W - 8]
    esquerda = [b for b in blocos if b[0] < 0.2 * W and b[2] < 0.56 * W]
    split = None
    if len(direita) >= 3 and len(esquerda) >= 3:
        # divisão = faixa vertical entre as colunas com menor cobertura de texto
        cobertura = {}
        for x in range(int(0.40 * W), int(0.62 * W)):
            cobertura[x] = sum(b[3] - b[1] for b in blocos if b[0] < x < b[2])
        menor = min(cobertura.values())
        xs = [x for x, c in cobertura.items() if c <= menor + 1]
        # trecho contíguo mais largo com cobertura mínima
        trechos, atual = [], [xs[0]]
        for x in xs[1:]:
            if x == atual[-1] + 1:
                atual.append(x)
            else:
                trechos.append(atual)
                atual = [x]
        trechos.append(atual)
        melhor = max(trechos, key=len)
        split = (melhor[0] + melhor[-1]) / 2
    _CACHE[k] = split
    return split


def regioes_area(page, area):
    """Divide uma área em faixas de largura total e pares de colunas (ordem de leitura)."""
    split = split_da_pagina(page)
    ax0, ay0, ax1, ay1 = area
    if split is None or not (ax0 < split - 15 and ax1 > split + 15):
        return [area]
    blocos = [b for b in page.get_text("blocks") if b[4].strip() and b[3] > ay0 and b[1] < ay1]
    largos = [(max(b[1], ay0), min(b[3], ay1)) for b in blocos if b[0] < split - 15 and b[2] > split + 15]
    for img in page.get_text("dict")["blocks"]:
        if img["type"] == 1:
            x0, y0, x1, y1 = img["bbox"]
            if x0 < split - 15 and x1 > split + 15 and (x1 - x0) < page.rect.width and y1 > ay0 and y0 < ay1:
                largos.append((max(y0, ay0), min(y1, ay1)))
    largos.sort()
    faixas = []
    for a, z in largos:
        if faixas and a <= faixas[-1][1] + 4:
            faixas[-1][1] = max(faixas[-1][1], z)
        else:
            faixas.append([a, z])
    regs, y = [], ay0
    for a, z in faixas + [[ay1, ay1]]:
        if a - y > 8:
            regs += [(ax0, y, split, a - 1), (split, y, ax1, a - 1)]
        if z > a:
            regs.append((ax0, max(ay0, a - 1), ax1, min(ay1, z + 1)))
        y = z + 1
    return regs or [area]


def regioes(page):
    W = page.rect.width
    return regioes_area(page, (0, MARGEM_TOPO, W, fundo_util(page)))


def linhas_ordenadas(page, area):
    """Linhas de uma área na ordem de leitura (respeitando colunas internas)."""
    out = []
    for r in regioes_area(page, area):
        out += linhas_na_regiao(page, r)
    return out


def linhas_na_regiao(page, r):
    """Linhas visuais (spans na mesma altura unidos) dentro do retângulo r."""
    x0r, y0r, x1r, y1r = r
    sp = [s for s in spans_da_pagina(page)
          if x0r - 2 <= s["x0"] < x1r - 2 and y0r - 2 <= (s["y0"] + s["y1"]) / 2 <= y1r + 2]
    sp.sort(key=lambda s: (round(s["y0"]), s["x0"]))
    linhas = []
    for s in sp:
        cy = (s["y0"] + s["y1"]) / 2
        for l in linhas:
            vizinho = min(abs(s["x0"] - o["x1"]) for o in l["spans"]) < 25 and abs(s["size"] - l["size"]) < 1
            if abs(l["cy"] - cy) < 3.0 and ((s["size"] >= 8 and l["size"] >= 8) or vizinho):
                l["spans"].append(s)
                break
        else:
            linhas.append({"cy": cy, "size": s["size"], "spans": [s]})
    out = []
    for l in linhas:
        l["spans"].sort(key=lambda s: s["x0"])
        texto, ultimo_x1 = "", None
        for s in l["spans"]:
            if ultimo_x1 is not None and s["x0"] - ultimo_x1 > 1.5 and not texto.endswith(" "):
                texto += " "
            t = s["t"]
            if s.get("b") and len(t.strip()) > 1 and s["size"] >= 8.5:
                esp_i = t[:len(t) - len(t.lstrip())]
                esp_f = t[len(t.rstrip()):]
                t = f"{esp_i}**{t.strip()}**{esp_f}"
            texto += t
            ultimo_x1 = s["x1"]
        texto = re.sub(r"\*\*(\s*)\*\*", r"\1", texto)  # une trechos em negrito vizinhos
        out.append({"y0": min(s["y0"] for s in l["spans"]), "y1": max(s["y1"] for s in l["spans"]),
                    "x0": l["spans"][0]["x0"], "x1": max(s["x1"] for s in l["spans"]), "size": round(l["size"], 1),
                    "t": re.sub(r"[ \t]+", " ", texto).strip()})
    out.sort(key=lambda l: (l["y0"], l["x0"]))
    yr = y_rodape(page)
    # rodapé: texto "VESTIBULAR ... Fatec", número da página e o "o"/"º" sobrescrito de "1º SEM"
    return [l for l in out if not RE_RODAPE.search(l["t"].replace("**", ""))
            and not (l["y0"] > yr - 8 and len(l["t"].replace("**", "").strip()) <= 3)]


def y_rodape(page):
    """Topo do rodapé (linha "VESTIBULAR ... SEM/AAAA"); fim da página se não houver."""
    k = ("rod", page.number)
    if k not in _CACHE:
        H = page.rect.height
        ys = [s["y0"] for s in spans_da_pagina(page)
              if s["y0"] > H * 0.75 and re.search(r"VESTIBULAR", s["t"]) and len(s["t"]) < 40]
        _CACHE[k] = min(ys) if ys else H - 40
    return _CACHE[k]


# --------------------------------------------------------------------------- marcadores
def marcadores(page, r):
    """Marcadores (y, tipo, dado) dentro da região r."""
    ms = []
    x0r, y0r, x1r, y1r = r
    words = [w for w in page.get_text("words")
             if x0r - 2 <= w[0] < x1r - 2 and y0r - 2 <= (w[1] + w[3]) / 2 <= y1r + 2]
    for w in words:
        txt = norm(w[4])
        m = RE_JUNTO.match(txt)
        if m and len(txt) > 7:
            ms.append((w[1], "questao", int(m.group(1)), w[0], w[3]))
            continue
        if RE_SO_PALAVRA.match(txt):
            cand = [v for v in words if re.fullmatch(r"\d{1,2}", norm(v[4]))
                    and abs(((v[1] + v[3]) / 2) - ((w[1] + w[3]) / 2)) < 6 and 0 < v[0] - w[2] < 60]
            if cand:
                cand.sort(key=lambda v: v[0])
                ms.append((min(w[1], cand[0][1]), "questao", int(norm(cand[0][4])), w[0], max(w[3], cand[0][3])))
    ls = [dict(l, t=l["t"].replace("**", "")) for l in linhas_na_regiao(page, r)]  # sem marcação de negrito
    for i, l in enumerate(ls):
        junto = l["t"] + " " + (ls[i + 1]["t"] if i + 1 < len(ls) else "")
        m = RE_APOIO.search(junto)
        if m and m.start() < len(l["t"]) and "caderno" not in junto.lower():
            y = l["y0"]
            if i > 0 and ls[i - 1]["y1"] > l["y0"] - 6 and re.match(r"^Leia|^Analise|^Observe", ls[i - 1]["t"]) \
                    and not re.match(r"^Leia|^Analise|^Observe", l["t"]):
                y = ls[i - 1]["y0"]
            ms.append((y - 8, "apoio", (int(m.group(1)), int(m.group(2))), l["x0"], l["x1"]))
        if RE_REDACAO.fullmatch(l["t"].strip()):
            ms.append((l["y0"] - 10, "redacao", 0, l["x0"], l["x1"]))
    final = []
    for m in sorted(ms, key=lambda m: m[0]):
        if any(f[1] == m[1] and f[2] == m[2] for f in final):
            continue
        final.append(m)
    return final


def figuras_na_regiao(page, r):
    """Indícios de figura: imagens raster que não são fundo de caixa de texto e desenhos vetoriais."""
    x0r, y0r, x1r, y1r = r
    imgs = []
    linhas = linhas_na_regiao(page, (0, 0, page.rect.width, page.rect.height))
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 1:
            continue
        x0, by0, x1, by1 = b["bbox"]
        if not (by0 >= y0r - 2 and by1 <= y1r + 2 and x0 >= x0r - 4 and x1 <= x1r + 4):
            continue
        if (x1 - x0) * (by1 - by0) <= 6000 or x1 > page.rect.width or x0 < 0:
            continue
        dentro = [l for l in linhas if l["size"] >= 8.5 and by0 <= (l["y0"] + l["y1"]) / 2 <= by1 and x0 - 5 <= l["x0"] <= x1]
        cobertura = sum(l["y1"] - l["y0"] for l in dentro) / max(1, by1 - by0)
        if cobertura > 0.45 or (by1 - by0) < 40:
            continue  # fundo cinza de caixa de texto / faixa de título
        imgs.append([round(v) for v in b["bbox"]])
    yr = y_rodape(page)
    desenhos = sum(1 for d in page.get_drawings()
                   if d["rect"].y0 >= y0r and d["rect"].y1 <= y1r and d["rect"].x0 >= x0r - 4
                   and d["rect"].y0 < yr - 6  # selo do rodapé
                   and d["rect"].x1 <= x1r + 4 and d["rect"].width * d["rect"].height < 200000)
    return imgs, desenhos


def recortar(page, rect, destino: Path):
    x0, y0, x1, y1 = rect
    clip = fitz.Rect(max(0, x0 + (18 if x0 == 0 else 0)), max(0, y0 - 4),
                     min(page.rect.width, x1 - (18 if x1 >= page.rect.width - 1 else 0)), min(page.rect.height, y1 + 2))
    pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), clip=clip)
    img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    destino.parent.mkdir(parents=True, exist_ok=True)
    img.save(destino, "WEBP", quality=82, method=6)
    return destino.name


def extensao(page, m):
    """Faixa horizontal (x0, x1) ocupada pelo item que o marcador abre."""
    W = page.rect.width
    split = split_da_pagina(page)
    if split is None:
        return (0, W)
    y, tipo, _, x0, extra = m
    if tipo == "questao":
        # a régua horizontal que sai do cabeçalho "Questão NN" vai até a borda da coluna (ou da página)
        # só a régua que começa logo depois do rótulo "Questão NN" (outra questão pode estar na mesma altura)
        reguas = [d["rect"] for d in page.get_drawings()
                  if d["rect"].height <= 4 and d["rect"].width > 60 and y - 6 <= d["rect"].y0 <= extra + 10
                  and x0 - 10 <= d["rect"].x0 <= x0 + 150]
        x1 = min(reguas, key=lambda r: r.x0).x1 if reguas else (split if x0 < split else W)
    else:
        # faixa cinza do "Leia o texto..." (imagem ou retângulo) que contém o texto
        cx, cy = x0 + 4, y + 14
        caixas = [b["bbox"] for b in page.get_text("dict")["blocks"] if b["type"] == 1]
        caixas += [tuple(d["rect"]) for d in page.get_drawings() if d["rect"].width > 120]
        caixas = [c for c in caixas if c[0] - 2 <= cx <= c[2] + 2 and c[1] - 4 <= cy <= c[3] + 4 and c[3] - c[1] < 80]
        if caixas:
            x0, x1 = min(c[0] for c in caixas), max(c[2] for c in caixas)
        else:
            x1 = extra
    if x0 < split - 20 and x1 > split + 20:
        return (0, W)
    return (0, split) if x0 < split else (split, W)


def areas_da_pagina(page, ms):
    """Áreas da página na ordem de leitura: [("marc"|"cont", (x0,y0,x1,y1), marcador|None)].
    "cont" = conteúdo antes do primeiro marcador do seu espaço (continua o item anterior)."""
    W = page.rect.width
    topo, fundo = MARGEM_TOPO, fundo_util(page)
    split = split_da_pagina(page)
    ms = sorted(ms, key=lambda m: m[0])
    if split is None:
        out = []
        if not ms or ms[0][0] > topo + 12:
            out.append(("cont", (0, topo, W, (ms[0][0] - 2) if ms else fundo), None))
        for i, m in enumerate(ms):
            out.append(("marc", (0, m[0], W, (ms[i + 1][0] - 2) if i + 1 < len(ms) else fundo), m))
        return out
    ext = [(m, extensao(page, m)) for m in ms]
    cheios = [m for m, e in ext if e == (0, W)]
    limites = [topo] + [m[0] for m in cheios] + [fundo]
    out = []
    for b in range(len(limites) - 1):
        ya, yb = limites[b], limites[b + 1]
        f = cheios[b - 1] if b > 0 else None
        col = [(m, e) for m, e in ext if e != (0, W) and ya <= m[0] < yb]
        ini_col = min((m[0] for m, _ in col), default=yb)
        if f is not None:
            out.append(("marc", (0, f[0], W, ini_col - 2), f))
            zona = ini_col
        else:
            zona = ya
            if not col:
                out.append(("cont", (0, ya, W, yb - 2), None))
                continue
        for lado in ((0, split), (split, W)):
            ml = sorted([m for m, e in col if e == lado], key=lambda m: m[0])
            if not ml or ml[0][0] > zona + 12:
                out.append(("cont", (lado[0], zona, lado[1], (ml[0][0] - 2) if ml else yb - 2), None))
            for i, m in enumerate(ml):
                out.append(("marc", (lado[0], m[0], lado[1], (ml[i + 1][0] - 2) if i + 1 < len(ml) else yb - 2), m))
    return out


# --------------------------------------------------------------------------- principal
def main(pdf, saida, pasta_img, pular_paginas=(1,)):
    doc = fitz.open(pdf)
    saida, pasta_img = Path(saida), Path(pasta_img)
    saida.mkdir(parents=True, exist_ok=True)
    segs = []  # {"tipo","dado","partes":[(pno, rect)]}
    for pno in range(doc.page_count):
        if pno + 1 in pular_paginas:
            continue
        page = doc[pno]
        texto_util = [l for l in linhas_na_regiao(page, (0, 0, page.rect.width, page.rect.height))]
        ms = []
        for r in regioes(page):
            for m in marcadores(page, r):
                if not any(o[1] == m[1] and o[2] == m[2] for o in ms):  # regiões vizinhas se tocam
                    ms.append(m)
        if not ms and any(l["t"].strip().upper().startswith("RASCUNHO") for l in texto_util) and len(texto_util) < 8:
            continue  # página de rascunho
        for kind, area, m in areas_da_pagina(page, ms):
            if not linhas_ordenadas(page, area) and kind == "cont":
                continue
            if kind == "cont":
                if segs:
                    segs[-1]["partes"].append((pno, area))
            else:
                segs.append({"tipo": m[1], "dado": m[2], "partes": [(pno, area)]})

    questoes, apoios, redacao = [], [], None
    for s in segs:
        if s["tipo"] == "questao":
            base = f"q{s['dado']:02d}"
        elif s["tipo"] == "redacao":
            base = "redacao"
        else:
            base = f"apoio-{s['dado'][0]:02d}-{s['dado'][1]:02d}"
        linhas, figs, desenhos, imagens, pedacos = [], [], 0, [], []
        for pno, rect in s["partes"]:
            page = doc[pno]
            ls = linhas_ordenadas(page, rect)
            im, dr = figuras_na_regiao(page, rect)
            im = [[pno + 1] + f for f in im]  # [página, x0, y0, x1, y1]
            # pedaço só com a faixa de seção ("HISTÓRIA", "FÍSICA"...) das provas antigas: descarta
            ls = [l for l in ls if not RE_SECAO.fullmatch(l["t"].replace("**", "").strip())]
            if not ls and not im:
                continue
            linhas += ls
            figs += im
            desenhos += dr
            fundo = max([l["y1"] for l in ls] + [f[4] for f in im] + [rect[1] + 20])
            topo = min([l["y0"] for l in ls] + [f[2] for f in im] + [rect[3]])
            caixa = [rect[0], max(rect[1], topo - 2), rect[2], min(rect[3], fundo + 4)]
            # pedaço contíguo (logo abaixo) na mesma página: junta num recorte só
            ant = pedacos[-1][1] if pedacos and pedacos[-1][0] == pno else None
            lado_a_lado = ant and min(ant[3], caixa[3]) - max(ant[1], caixa[1]) > 0.5 * min(ant[3] - ant[1], caixa[3] - caixa[1])
            if ant and (caixa[1] >= ant[3] - 8 or lado_a_lado):
                pedacos[-1] = (pno, [min(ant[0], caixa[0]), min(ant[1], caixa[1]), max(ant[2], caixa[2]), max(ant[3], caixa[3])])
            else:
                pedacos.append((pno, caixa))
        for k, (pno, caixa) in enumerate(pedacos):
            nome = base + ("" if k == 0 else f"-{k + 1}") + ".webp"
            imagens.append(recortar(doc[pno], tuple(caixa), pasta_img / nome))
        registro = {
            "paginas": sorted({p + 1 for p, _ in s["partes"]}),
            "imagens": imagens,
            "figurasRaster": figs,
            "desenhosVetoriais": desenhos,
            "linhas": [("·" if l["size"] < 9 else "") + l["t"] for l in linhas],
        }
        if s["tipo"] == "questao":
            registro["numero"] = s["dado"]
            questoes.append(registro)
        elif s["tipo"] == "redacao":
            redacao = registro
        else:
            registro["questoes"] = list(range(s["dado"][0], s["dado"][1] + 1))
            apoios.append(registro)

    numeros = [q["numero"] for q in questoes]
    rel = {
        "pdf": str(pdf),
        "questoesEncontradas": len(questoes),
        "duplicadas": sorted({n for n in numeros if numeros.count(n) > 1}),
        "faltando": [n for n in range(1, max(numeros) + 1) if n not in numeros] if numeros else [],
        "apoios": [a["questoes"] for a in apoios],
        "redacao": bool(redacao),
        "foraDeOrdem": [b for a, b in zip(numeros, numeros[1:]) if b < a],
        "semAlternativasAE": [q["numero"] for q in questoes
                              if not set("ABCDE") <= set(re.findall(r"\(([A-E])\)", " ".join(q["linhas"])))],
        "paginasDuasColunas": [p + 1 for p in range(doc.page_count) if split_da_pagina(doc[p]) is not None],
    }
    (saida / "rascunho.json").write_text(json.dumps(
        {"relatorio": rel, "questoes": questoes, "apoios": apoios, "redacao": redacao},
        ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(rel, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
