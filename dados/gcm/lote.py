#!/usr/bin/env python3
"""Mostra as questões que ainda não têm gabarito de professor: python3 dados/gcm/lote.py dp3 [quantas]"""
import hashlib, pathlib, signal, sys
signal.signal(signal.SIGPIPE, signal.SIG_DFL)
AQUI = pathlib.Path(__file__).resolve().parent
feitas = {l.split("|")[0] for f in (AQUI / "gabaritos").glob("*.txt") for l in f.read_text().splitlines()}
tid, falta = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 999
for f in sorted((AQUI / "questoes").glob(tid + "*.txt")):
    for l in f.read_text().splitlines():
        l = l.strip()
        if not l or l[0] in "#": continue
        if l[0] == "@": print(l); continue
        p = [x.strip() for x in l.split("|")]
        i = hashlib.sha1(p[1].encode()).hexdigest()[:8]
        if i not in feitas and falta > 0: falta -= 1; print(i + "|" + "|".join(p[1:]))
