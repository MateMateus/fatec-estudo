"""Monta uma folha de contato com recortes de uma edição (conferência visual).
Uso: py -I -X utf8 scripts/folha.py <ed> <saida.png> <largura> q04 q19 apoio-06-07 ...
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parent.parent
ed, saida, larg, *nomes = sys.argv[1:]
larg = int(larg)
ims = []
for n in nomes:
    for f in sorted((RAIZ / "public" / "questoes" / ed).glob(f"{n}*.webp")):
        if f.stem != n and not f.stem.startswith(n + "-"):
            continue
        im = Image.open(f).convert("RGB")
        im = im.resize((larg, int(im.height * larg / im.width)))
        ImageDraw.Draw(im).text((4, 2), f.stem, fill=(220, 0, 0))
        ims.append(im)
cols = 2
linhas = [ims[i:i + cols] for i in range(0, len(ims), cols)]
H = sum(max(i.height for i in l) + 6 for l in linhas)
folha = Image.new("RGB", (cols * (larg + 6), H), "white")
y = 0
for l in linhas:
    for j, im in enumerate(l):
        folha.paste(im, (j * (larg + 6), y))
    y += max(i.height for i in l) + 6
folha.save(saida)
print(saida, folha.size)
