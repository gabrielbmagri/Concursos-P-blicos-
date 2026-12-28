#!/usr/bin/env python3
"""Carimba a versão do site da GCM Angra para o aviso de "Nova versão disponível".
A versão é um resumo de tudo o que está em painel/gcm: só muda quando algo muda.
O deploy chama este script sozinho (predeploy em firebase.gcm.json)."""
import hashlib, json, pathlib, re, time
SITE = pathlib.Path(__file__).resolve().parent.parent.parent / "painel" / "gcm"
DECL = re.compile(r'<meta name="versao" content="[^"]*">')
idx = SITE / "index.html"
s = idx.read_text(encoding="utf-8")
if len(DECL.findall(s)) != 1:
    raise SystemExit("index.html: meta versao não encontrada")
h = hashlib.sha1(DECL.sub("", s).encode())
for f in sorted(SITE.rglob("*")):
    if f.is_file() and f.name not in ("index.html", "versao.json"):
        h.update(f.relative_to(SITE).as_posix().encode() + b"\0" + f.read_bytes())
v = h.hexdigest()[:12]
arq = SITE / "versao.json"
ant = json.loads(arq.read_text()) if arq.exists() else {}
t = ant["t"] if ant.get("v") == v else int(time.time() * 1000)
arq.write_text(json.dumps({"v": v, "t": t}) + "\n")
novo = DECL.sub(f'<meta name="versao" content="{v} {t}">', s)
if novo != s:
    idx.write_text(novo, encoding="utf-8")
print("versão", v)
