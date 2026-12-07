"""Renderiza páginas de uma prova em pares lado a lado (conferência visual). Uso: paginas.py <ed> <dest> <dpi> p1 p2 ..."""
import sys, fitz
from PIL import Image
ed, dest, dpi, *pgs = sys.argv[1:]
d = fitz.open(f"provas/{ed}_prova.pdf")
ims = []
for p in map(int, pgs):
    pix = d[p - 1].get_pixmap(dpi=int(dpi))
    ims.append(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
w, h = ims[0].size
for k in range(0, len(ims), 2):
    c = Image.new("RGB", (w * 2, h), "white")
    for j, im in enumerate(ims[k:k + 2]):
        c.paste(im, (j * w, 0))
    c.save(f"{dest}/{ed}_p{pgs[k]}.png")
