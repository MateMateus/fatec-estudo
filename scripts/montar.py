"""Monta o JSON final de uma edição a partir de:
  - extracao/<ed>/fonte.py       (texto revisado, tópicos, flags — SEM respostas)
  - provas/<ed>_gabarito.pdf     (resposta correta e disciplina — fonte única)
  - extracao/<ed>/rascunho.json  (texto bruto do PDF, para conferência automática)
  - extracao/inventario.json     (contagem esperada, anuladas, retificadas)

Uso: py -I scripts/montar.py 2024-2
Saída: public/data/<ed>.json, public/questoes/<ed>/fig-*.webp, extracao/<ed>/relatorio.md
Atualiza public/data/index.json (lista de edições disponíveis).
"""
from __future__ import annotations

import io
import json
import re
import runpy
import sys
import unicodedata
from pathlib import Path

import fitz
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
from gabarito import ler_gabarito  # noqa: E402

ZOOM = 2.5


# descrições escritas na revisão: "(Figura: …)", "(Tirinha — ver figura …)", "(Trecho da letra — ver imagem …)" etc.
RE_DESCRICAO = re.compile(r"\((?:[^()]|\([^()]*\))*?(?:[Ff]igura|[Tt]irinha|[Tt]recho|ver imagem|Texto em imagem|gráfico)(?:[^()]|\([^()]*\))*\)")


def palavras(s: str, fonte: bool = True) -> list[str]:
    s = re.sub(r"<[^>]+>|&lt;.*?&gt;", " ", s)
    if fonte:
        s = s.replace("\\$", " ")
        s = RE_DESCRICAO.sub(" ", s)  # descrições de figura escritas na revisão
        s = re.sub(r"\$\$.*?\$\$", " ", s, flags=re.S)
        s = re.sub(r"\$[^$]*\$", " ", s)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return [w for w in re.findall(r"[a-z]{4,}", s)]


def cobertura(texto: str, bruto: str) -> float:
    ws = palavras(texto)
    base = set(palavras(bruto, fonte=False))
    return 1.0 if not ws else sum(w in base for w in ws) / len(ws)


def chave_tokens(s: str) -> str:
    """Texto minúsculo, sem acentos e sem marcação (para comparar palavra a palavra)."""
    s = re.sub(r"<[^>]+>|[*_“”\"]", " ", s)
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def chave_texto(s: str) -> str:
    s = re.sub(r"\b(?:I{1,3}|IV|V|Reação \d|\d)\s*:\s*|\s—\s|, no intervalo", " ", s)  # rótulos "I: x — II: y"
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("Å", " ")  # símbolo que a camada de texto do PDF não traz
    s = re.sub(r"\$[^$]*\$", " ", s)
    s = s.replace("\\$", "$")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def recortar_figura(pdf, pagina, x0, y0, x1, y1, destino: Path):
    page = fitz.open(str(pdf))[pagina - 1]
    pix = page.get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM), clip=fitz.Rect(x0, y0, x1, y1))
    img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    img.save(destino, "WEBP", quality=85, method=6)


def main(ed: str):
    fonte = runpy.run_path(str(RAIZ / "extracao" / ed / "fonte.py"))
    canonico = runpy.run_path(str(RAIZ / "extracao" / "topicos.py"))["canonico"]
    arq_exp = RAIZ / "extracao" / ed / "explicacoes.py"
    explicacoes = runpy.run_path(str(arq_exp))["EXPLICACOES"] if arq_exp.exists() else {}
    inv = {e["edicao"]: e for e in json.loads((RAIZ / "extracao" / "inventario.json").read_text(encoding="utf-8"))["edicoes"]}
    esperado = inv.get(ed)
    gab = ler_gabarito(RAIZ / "provas" / f"{ed}_gabarito.pdf")
    rasc = json.loads((RAIZ / "extracao" / ed / "rascunho.json").read_text(encoding="utf-8"))
    rasc_q = {q["numero"]: q for q in rasc["questoes"]}
    # cobertura de palavras: contra o texto de toda a prova (o recorte automático pode ter cortado frases)
    # (texto reconstruído pelo segmentador: a camada "plana" de alguns PDFs junta palavras sem espaço)
    texto_prova = " ".join(" ".join(r["linhas"]) for r in rasc["questoes"] + rasc["apoios"] + [rasc.get("redacao") or {"linhas": []}])
    texto_prova += " " + " ".join(p.get_text() for p in fitz.open(str(RAIZ / "provas" / f"{ed}_prova.pdf")))
    pasta_img = RAIZ / "public" / "questoes" / ed
    pasta_img.mkdir(parents=True, exist_ok=True)

    erros, avisos = [], []
    pendentes = [l.strip() for l in (RAIZ / "extracao" / ed / "fonte.py").read_text(encoding="utf-8").splitlines()
                 if "REVISAR" in l or "TODO" in l]
    if pendentes:
        erros.append(f"{len(pendentes)} marca(s) REVISAR pendentes na fonte (ex.: {pendentes[0][:90]})")

    # ---- validações de inventário
    n_gab = len(gab["questoes"])
    n_fonte = len(fonte["QUESTOES"])
    n_rasc = len(rasc["questoes"])
    if esperado is None:
        avisos.append(f"Edição {ed} não está no inventário informado.")
    else:
        for nome, n in (("gabarito", n_gab), ("fonte revisada", n_fonte), ("extração do PDF", n_rasc)):
            if n != esperado["questoes"]:
                erros.append(f"Contagem ({nome}) = {n}, inventário = {esperado['questoes']}")
        anul_gab = sorted(q["numero"] for q in gab["questoes"].values() if q["anulada"])
        if anul_gab != sorted(esperado.get("anuladas", [])):
            erros.append(f"Anuladas no gabarito {anul_gab} ≠ inventário {esperado.get('anuladas', [])}")
        for num, alt in esperado.get("retificadas", {}).items():
            g = gab["questoes"].get(int(num))
            if not g or g["resposta"] != alt or not g["retificada"]:
                erros.append(f"Retificação da questão {num} não confere com o gabarito")
    numeros = [q["numero"] for q in fonte["QUESTOES"]]
    if numeros != list(range(1, len(numeros) + 1)):
        erros.append("Numeração da fonte não é sequencial")

    # ---- figuras
    figuras = {}
    for nome, (pg, x0, y0, x1, y1) in fonte.get("FIGURAS", {}).items():
        arq = f"{nome}.webp"
        recortar_figura(RAIZ / "provas" / f"{ed}_prova.pdf", pg, x0, y0, x1, y1, pasta_img / arq)
        figuras[nome] = f"questoes/{ed}/{arq}"

    def resolver_figs(texto: str) -> str:
        """![legenda](fig:nome) dentro do markdown -> caminho do recorte da figura."""
        def troca(m):
            nome = m.group(1)
            if nome not in figuras:
                erros.append(f"Figura embutida inexistente: {nome}")
                return m.group(0)
            return f"({figuras[nome]})"
        return re.sub(r"\(fig:([\w-]+)\)", troca, texto)

    # ---- textos de apoio
    apoios = {}
    apoio_de = {}
    for chave, a in fonte["APOIOS"].items():
        aid = f"{ed}-apoio-{chave}"
        orig = f"apoio-{chave}.webp"
        apoios[aid] = {
            "id": aid,
            "questoes": a["questoes"],
            "texto": resolver_figs(a["texto"].strip()),
            "figura": figuras.get(a.get("figura")) if a.get("figura") else None,
            "imagemOriginal": [f"questoes/{ed}/{orig}"] if (pasta_img / orig).exists() else [],
        }
        for n in a["questoes"]:
            apoio_de[n] = aid
        ra = next((r for r in rasc["apoios"] if r["questoes"] == a["questoes"]), None)
        if ra is None:
            erros.append(f"Apoio {chave}: não encontrado no PDF")
        else:
            cob = cobertura(a["texto"], texto_prova)
            if cob < 0.92:
                avisos.append(f"Apoio {chave}: texto cobre só {cob:.0%} das palavras do PDF — conferir.")

    # ---- questões
    saida_q = []
    for q in fonte["QUESTOES"]:
        n = q["numero"]
        g = gab["questoes"].get(n)
        revisao = list(q["revisao"])
        if g is None:
            erros.append(f"Q{n}: ausente no gabarito")
            continue
        if not g["disciplina"] and not g["anulada"]:
            erros.append(f"Q{n}: disciplina não lida do gabarito")
        if not q["topico"].strip():
            erros.append(f"Q{n}: tópico vazio")
        if any(not v.strip() for v in q["alternativas"].values()):
            erros.append(f"Q{n}: alternativa vazia")
        if sorted(q["alternativas"]) != list("ABCDE"):
            erros.append(f"Q{n}: alternativas incompletas {sorted(q['alternativas'])}")
        # conferência automática do texto contra a camada de texto do PDF
        bruto = chave_texto(" ".join(rasc_q.get(n, {}).get("linhas", [])))
        descritas = any(any(p in r.lower() for p in ("descri", "diagrama", "desenho", "gráfico")) for r in q["revisao"])  # alternativas descritas por mim (gráficos)
        for letra, txt in ({} if descritas else q["alternativas"]).items():
            k = chave_texto(txt)
            if "$" in txt:
                continue  # fórmula: conferida visualmente (ver revisao)
            if " — " in txt:
                # linha de tabela reescrita como "rótulo: valor — rótulo: valor": confere token a token
                rotulos = {"original", "reescrito", "enzimas", "processo", "mulher", "marido", "gcal", "kg", "reacao", "i", "ii", "iii", "iv", "v"}
                toks = [t for t in re.findall(r"[a-z0-9]+", chave_tokens(txt)) if t not in rotulos and len(t) > 1]
                base_toks = set(re.findall(r"[a-z0-9]+", chave_tokens(" ".join(rasc_q.get(n, {}).get("linhas", [])))))
                if any(t not in base_toks for t in toks):
                    revisao.append(f"Alternativa {letra}: texto não bate exatamente com a camada de texto do PDF — conferir.")
                continue
            if k and k not in bruto:
                revisao.append(f"Alternativa {letra}: texto não bate exatamente com a camada de texto do PDF — conferir.")
        cob = cobertura(q["enunciado"], texto_prova)
        if cob < 0.92:
            revisao.append(f"Enunciado cobre só {cob:.0%} das palavras do PDF — conferir.")
        imagens = [f"questoes/{ed}/{i}" for i in rasc_q.get(n, {}).get("imagens", [])]
        saida_q.append({
            "id": f"{ed}-q{n:02d}",
            "edicao": ed,
            "numero": n,
            "disciplina": g["disciplina"],
            "topico": canonico(q["topico"], g["disciplina"]),
            "assunto": q["topico"],
            "apoioId": apoio_de.get(n),
            "enunciado": resolver_figs(q["enunciado"]),
            "figura": figuras.get(q["figura"]) if q["figura"] else None,
            "dependeFigura": q["dependeFigura"],
            "imagemOriginal": imagens,
            "alternativas": q["alternativas"],
            "resposta": g["resposta"],
            "anulada": g["anulada"],
            "retificada": g["retificada"],
            "podeEmbaralhar": q["podeEmbaralhar"],
            "revisao": revisao,
            "noTreino": not g["anulada"],
            "explicacao": None,
        })

    # ---- explicações (Fase 2): só entra no treino a questão com explicação que confere com o gabarito
    for q in saida_q:
        n = q["numero"]
        if q["anulada"]:
            continue
        e = explicacoes.get(n)
        if e is None:
            q["noTreino"] = False
            q["revisao"].append("Sem explicação ainda (Fase 2): fora do treino.")
            continue
        faltam = [k for k in ("dica1", "dica2", "resolucao") if not e.get(k, "").strip()]
        erradas = sorted(e.get("porQueErrada", {}))
        esperadas = sorted(L for L in "ABCDE" if L != q["resposta"])
        if faltam or erradas != esperadas:
            erros.append(f"Q{n}: explicação incompleta (faltam {faltam}; porQueErrada={erradas}, esperado {esperadas})")
        if e.get("resposta") and e["resposta"] != q["resposta"]:
            erros.append(f"Q{n}: explicação escrita para {e['resposta']}, gabarito oficial é {q['resposta']}")
        q["explicacao"] = {k: e[k] for k in ("dica1", "dica2", "resolucao", "porQueErrada")}
        if not e.get("confere", True):
            q["noTreino"] = False
            q["revisao"].append("Resolução não chegou à alternativa do gabarito oficial: fora do treino até conferência. "
                                + e.get("nota", ""))

    red = fonte.get("REDACAO")
    redacao = None
    if red:
        redacao = {
            "tema": red["tema"], "instrucao": red["instrucao"], "coletanea": resolver_figs(red["coletanea"].strip()),
            "orientacoes": red["orientacoes"].strip(),
            "figura": figuras.get(red.get("figura")),
            "imagemOriginal": [f"questoes/{ed}/{i}" for i in (rasc.get("redacao") or {}).get("imagens", [])],
        }

    dados = {
        "edicao": ed,
        "rotulo": fonte["ROTULO"],
        "exame": fonte["EXAME"],
        "simulado": bool(esperado and esperado.get("simulado")),
        "gabaritoRetificado": gab["retificado"],
        "totalQuestoes": len(saida_q),
        "apoios": apoios,
        "questoes": saida_q,
        "redacao": redacao,
    }
    if erros:
        print("ERROS:\n - " + "\n - ".join(erros))
        sys.exit(1)

    (RAIZ / "public" / "data").mkdir(parents=True, exist_ok=True)
    (RAIZ / "public" / "data" / f"{ed}.json").write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")

    # índice de edições
    idx_path = RAIZ / "public" / "data" / "index.json"
    idx = json.loads(idx_path.read_text(encoding="utf-8")) if idx_path.exists() else {"edicoes": []}
    idx["edicoes"] = [e for e in idx["edicoes"] if e["edicao"] != ed] + [{
        "edicao": ed, "rotulo": dados["rotulo"], "exame": dados["exame"], "simulado": dados["simulado"],
        "totalQuestoes": dados["totalQuestoes"], "arquivo": f"data/{ed}.json",
    }]
    idx["edicoes"].sort(key=lambda e: e["exame"], reverse=True)
    idx_path.write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")

    # relatório
    com_img = [q for q in saida_q if q["figura"] or q["dependeFigura"] or (q["apoioId"] and apoios[q["apoioId"]]["figura"])]
    rev = [q for q in saida_q if q["revisao"]]
    anul = [q for q in saida_q if q["anulada"]]
    from collections import Counter
    por_disc = Counter(q["disciplina"] or "—" for q in saida_q)
    linhas = [
        f"# Relatório de extração — {dados['rotulo']} ({ed})",
        "",
        f"- Exame: {dados['exame']} · gabarito {'RETIFICADO' if gab['retificado'] else 'oficial'}",
        f"- Total de questões: **{len(saida_q)}** (inventário: {esperado['questoes'] if esperado else '?'})",
        f"- Com imagem/figura junto do enunciado: **{len(com_img)}** — " + ", ".join(str(q['numero']) for q in com_img),
        f"- Anuladas (fora do treino): **{len(anul)}** " + (", ".join(str(q['numero']) for q in anul) if anul else ""),
        f"- Retificadas: " + (", ".join(f"{q['numero']} (vale {q['resposta']})" for q in saida_q if q['retificada']) or "nenhuma"),
        f"- Alternativas não embaralháveis: " + (", ".join(str(q['numero']) for q in saida_q if not q['podeEmbaralhar']) or "nenhuma"),
        f"- Textos de apoio compartilhados: {len(apoios)}",
        f"- Marcadas para revisão manual: **{len(rev)}**",
        "",
        "## Por disciplina (do gabarito oficial)",
        "",
        *[f"- {d}: {c}" for d, c in sorted(por_disc.items())],
        "",
        "## Revisão manual",
        "",
        *([f"- **Q{q['numero']}** — " + " / ".join(q["revisao"]) for q in rev] or ["Nenhuma."]),
        "",
        "## Avisos",
        "",
        *(avisos or ["Nenhum."]),
    ]
    (RAIZ / "extracao" / ed / "relatorio.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("\n".join(linhas))


if __name__ == "__main__":
    main(sys.argv[1])
