"""Gera extracao/<ed>/preview.html para conferência visual da extração (abre direto no navegador).
Uso: py -I -X utf8 scripts/preview.py 2024-2
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ed = sys.argv[1]
dados = json.loads((RAIZ / "public" / "data" / f"{ed}.json").read_text(encoding="utf-8"))
html = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prévia da extração __ED__</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"></script>
<style>
body{font-family:system-ui,sans-serif;max-width:860px;margin:0 auto;padding:16px;background:#f6f6f4;color:#222}
.q{background:#fff;border-radius:10px;padding:16px;margin:16px 0;box-shadow:0 1px 3px #0002}
.meta{font-size:12px;color:#555;display:flex;gap:8px;flex-wrap:wrap}
.tag{background:#eef;padding:2px 6px;border-radius:4px}.rev{background:#fde68a}
.apoio{background:#f3f4f6;padding:10px;border-left:3px solid #999;margin:8px 0;font-size:14px}
.alt{padding:6px 8px;border-radius:6px;margin:4px 0}.ok{background:#d1fae5;font-weight:600}
img{max-width:100%}details{margin-top:8px}table{border-collapse:collapse}td,th{border:1px solid #ccc;padding:2px 6px}
</style></head><body><h1>Prévia — __ROT__</h1><div id="r"></div>
<script>
const D=__DADOS__;
function md(s){
  const keep=[];s=s.replace(/\\$\\$([\\s\\S]+?)\\$\\$/g,(m,x)=>{keep.push(katex.renderToString(x,{displayMode:true,throwOnError:false}));return '@@K'+(keep.length-1)+'@@'});
  s=s.replace(/\\\\\\$/g,'@@DOLLAR@@');
  s=s.replace(/\\$([^$]+?)\\$/g,(m,x)=>{keep.push(katex.renderToString(x,{throwOnError:false}));return '@@K'+(keep.length-1)+'@@'});
  let h=marked.parse(s).replace(/src="questoes[/]/g,'src="../../public/questoes/');return h.replace(/@@K(\\d+)@@/g,(m,i)=>keep[i]).replace(/@@DOLLAR@@/g,'$');
}
const r=document.getElementById('r');let ultimoApoio=null;
for(const q of D.questoes){
  const a=q.apoioId?D.apoios[q.apoioId]:null;
  let h='<div class="q"><div class="meta"><b>Q'+q.numero+'</b><span class="tag">'+q.disciplina+'</span><span class="tag">'+q.topico+'</span>'+
   (q.podeEmbaralhar?'':'<span class="tag">não embaralhar</span>')+(q.retificada?'<span class="tag">retificada</span>':'')+
   (q.anulada?'<span class="tag rev">ANULADA</span>':'')+(q.revisao.length?'<span class="tag rev">revisar: '+q.revisao.join(' / ')+'</span>':'')+'</div>';
  if(a&&a.id!==ultimoApoio){h+='<div class="apoio"><b>Texto de apoio (questões '+a.questoes.join(', ')+')</b>'+md(a.texto)+(a.figura?'<img src="../../public/'+a.figura+'">':'')+'</div>';}
  else if(a){h+='<div class="apoio">↑ usa o texto de apoio das questões '+a.questoes.join(', ')+'</div>';}
  ultimoApoio=a?a.id:null;
  h+=md(q.enunciado)+(q.figura?'<img src="../../public/'+q.figura+'">':'');
  if(q.dependeFigura&&!q.figura)h+=q.imagemOriginal.map(i=>'<img style="border:1px dashed #aaa" src="../../public/'+i+'">').join('');
  for(const L of 'ABCDE')h+='<div class="alt '+(L===q.resposta?'ok':'')+'">('+L+') '+md(q.alternativas[L]).replace(/^<p>|<\\/p>\\s*$/g,'')+'</div>';
  h+='<details><summary>ver original</summary>'+q.imagemOriginal.map(i=>'<img src="../../public/'+i+'">').join('')+'</details></div>';
  r.insertAdjacentHTML('beforeend',h);
}
if(D.redacao){r.insertAdjacentHTML('beforeend','<div class="q"><h2>Redação: '+D.redacao.tema+'</h2>'+md(D.redacao.coletanea)+(D.redacao.figura?'<img src="../../public/'+D.redacao.figura+'">':'')+'</div>')}
</script></body></html>"""
html = html.replace("__ED__", ed).replace("__ROT__", dados["rotulo"]).replace("__DADOS__", json.dumps(dados, ensure_ascii=False))
(RAIZ / "extracao" / ed / "preview.html").write_text(html, encoding="utf-8")
print("ok")
