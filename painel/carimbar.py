#!/usr/bin/env python3
"""Carimba a versão das páginas avulsas (Dieta, Academia e CPA) para o aviso de "Nova versão disponível".
A versão é um resumo do conteúdo: só muda quando a página muda. Rode antes de publicar (o build.py já chama)."""
import hashlib, pathlib, re
root = pathlib.Path(__file__).resolve().parent
DECL = re.compile(r"var VERSAO='[0-9a-f]*';")
for rel in ("dieta/index.html", "academia/index.html", "cpa/index.html"):
    p = root / rel
    s = p.read_text(encoding="utf-8")
    if len(DECL.findall(s)) != 1:
        raise SystemExit(f"{rel}: declaração VERSAO não encontrada")
    v = hashlib.sha1(DECL.sub("var VERSAO='';", s).encode()).hexdigest()[:12]
    novo = DECL.sub(f"var VERSAO='{v}';", s)
    if novo != s:
        p.write_text(novo, encoding="utf-8")
    print("versão", rel, v)
