#!/usr/bin/env python3
"""Monta as questões da GCM Angra: dados/gcm/questoes/*.txt -> painel/gcm/q/*.json

Cada linha:  F|enunciado|certa;;errada;;errada;;errada;;errada|comentário ## base legal
F, M ou D = fácil, médio, difícil. A certa vem sempre primeiro; o script embaralha.
@t1|texto  define um texto de apoio; {t1} no começo do enunciado usa esse texto.

O gabarito de professor fica em dados/gcm/gabaritos/<tópico>*.txt, uma linha por questão:
id|explicação|erro da 1ª errada;;erro da 2ª;;erro da 3ª;;erro da 4ª   (na ordem do arquivo de questões)
Ele substitui o comentário curto; questão sem linha ali continua com o comentário antigo.
Nunca cite letra de alternativa: o script embaralha. \\n quebra parágrafo.
"""
import hashlib, json, pathlib, random, sys
AQUI = pathlib.Path(__file__).resolve().parent
SAI = AQUI.parent.parent / "painel" / "gcm"
ed = json.loads((AQUI / "edital.json").read_text())
erros, vistos, total, longas = [], {}, 0, 0
conta = {}
prof = {}
for f in sorted((AQUI / "gabaritos").glob("*.txt")):
    for n, ln in enumerate(f.read_text().splitlines(), 1):
        if not ln.strip() or ln.startswith("#"): continue
        p = [x.strip() for x in ln.split("|")]
        w = [x.strip() for x in p[2].split(";;")] if len(p) == 3 else []
        if len(w) != 4 or not all(w) or not p[1]: erros.append(f"{f.name}:{n}: gabarito fora do formato"); continue
        if p[0] in prof: erros.append(f"{f.name}:{n}: gabarito repetido")
        prof[p[0]] = (p[1].replace("\\n", "\n"), w)
com_prof = 0
for m in ed["materias"]:
    for t in m["topicos"]:
        tid = t[0]
        textos, qs, letras = {}, [], [0] * 5
        for f in sorted((AQUI / "questoes").glob(tid + "*.txt")):
            for n, ln in enumerate(f.read_text().splitlines(), 1):
                ln = ln.strip()
                if not ln or ln.startswith("#"): continue
                onde = f"{f.name}:{n}"
                if ln[0] == "@":
                    k, x = ln[1:].split("|", 1); textos[k] = x.replace("\\n", "\n"); continue
                p = [x.strip() for x in ln.split("|")]
                if len(p) != 4 or p[0] not in "FMD": erros.append(f"{onde}: {len(p)} campos"); continue
                alts = [a.strip() for a in p[2].split(";;")]
                if len(alts) != 5 or len(set(alts)) != 5: erros.append(f"{onde}: {len(alts)} alternativas ou repetidas"); continue
                en = p[1]; tx = None
                if en.startswith("{"):
                    tx, en = en[1:].split("}", 1); en = en.strip()
                    if tx not in textos: erros.append(f"{onde}: texto {tx} não existe")
                qid = hashlib.sha1(p[1].encode()).hexdigest()[:8]
                if qid in vistos: erros.append(f"{onde}: repetida de {vistos[qid]}"); continue
                vistos[qid] = onde
                if len(alts[0]) > 1.35 * max(map(len, alts[1:])) and len(alts[0]) > 40:
                    longas += 1; print("aviso, certa longa:", onde)
                com, _, base = p[3].partition("##")
                r = random.Random(qid)
                resto = alts[1:]; r.shuffle(resto)
                menor = min(letras); c = r.choice([i for i in range(5) if letras[i] == menor]); letras[c] += 1
                resto.insert(c, alts[0])
                q = {"id": qid, "n": "FMD".index(p[0]), "e": en.replace("\\n", "\n"), "a": resto, "c": c, "k": com.strip()}
                if qid in prof:
                    q["k"], w = prof.pop(qid); d = dict(zip(alts[1:], w)); q["w"] = [d.get(a, "") for a in resto]; com_prof += 1
                if base.strip(): q["b"] = base.strip()
                if tx: q["x"] = tx
                qs.append(q)
        qs.sort(key=lambda q: q["n"])
        conta[tid] = len(qs); total += len(qs)
        if len(qs) < ed["meta"]: erros.append(f"{tid}: só {len(qs)} questões")
        (SAI / "q").mkdir(parents=True, exist_ok=True)
        (SAI / "q" / f"{tid}.json").write_text(json.dumps({"textos": textos, "q": qs}, ensure_ascii=False, indent=0))
        for g in m["topicos"]:
            if g[0] == tid: n_ = g
ed["n"] = conta
# questões que trocaram de tópico: o app leva junto o progresso já gravado
ed["mv"] = json.loads((AQUI / "movidas.json").read_text())
(SAI / "edital.json").write_text(json.dumps(ed, ensure_ascii=False))
erros += [f"gabarito sem questão: {i}" for i in prof]
print(total, "questões;", com_prof, "com gabarito de professor;", conta)
if erros: print("\n".join(erros)); sys.exit(1)
