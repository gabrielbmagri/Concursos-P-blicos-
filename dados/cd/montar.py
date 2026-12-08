#!/usr/bin/env python3
"""Monta o sistema de questões da Câmara (painel/cd/).

Fontes:
  dados/cd/simulados/sNN_p1.py, sNN_p2.py, sNN_disc.py  -> simulado NN (P1 = itens 1–90, P2 = 91–180, discursiva)
  dados/cd/banco/*.py                                   -> banco de treino (TEXTOS e GRUPOS, mesmo formato)
Item: (meta_id, "C"/"E", enunciado, comentário, para lembrar)

Saída: painel/cd/dados/index.json, banco.json e sNN.json.
Uso: python3 dados/cd/montar.py
"""
import json, pathlib, re, sys, hashlib, datetime, importlib.util

R = pathlib.Path(__file__).resolve().parent
ROOT = R.parent.parent
OUT = ROOT / "painel" / "cd" / "dados"
OUT.mkdir(parents=True, exist_ok=True)

MATERIAS = [
    ("POR", 1, "Língua Portuguesa"), ("ING", 1, "Língua Inglesa"),
    ("ADM", 1, "Direito Administrativo e Administração Pública"), ("CON", 1, "Direito Constitucional"),
    ("RI", 1, "Regimento Interno e Regimento Comum"), ("TI", 1, "Tecnologia da Informação e Dados"),
    ("LIN", 2, "Linguística"), ("ASR", 2, "Reconhecimento de fala, transcrição e IA"),
    ("PL", 2, "Processo legislativo, RICD e RCCN"), ("CP", 2, "Ciência Política"),
]
# distribuição da prova (igual em todos os simulados)
DIST = {"POR": 22, "ING": 10, "ADM": 18, "CON": 13, "RI": 12, "TI": 15, "LIN": 23, "ASR": 27, "PL": 30, "CP": 10}
PROVAS = {1: "CONHECIMENTOS BÁSICOS", 2: "CONHECIMENTOS ESPECÍFICOS"}

# Meta de itens novos no banco por assunto. Padrão: 50.
# Português e Inglês (pedido de 08/12/2026): ~60 itens por semana em cada × 6 semanas até a prova = 360 por matéria,
# repartidos pela incidência nas provas Cebraspe da CD (2025 e 2026). Português: piso de 12 por assunto + 180
# proporcionais (52 itens contados: interpretação/tipologia 18, termos 8, reescrita I 7, colocação/tempos 4, pontuação 3,
# reescrita II 2, subordinação 2, crase 2, concordância verbal 2, e 1 cada em coesão, classes, coordenação e
# concordância nominal; regência 0). Inglês: ~70% dos itens são de compreensão, então as missões só de compreensão
# (Ing 1) ficam com 44 e as que somam gramática ou inglês contemporâneo, com 38.
# Revisão de 08/12/2026 (pedido do usuário: proporção pela relevância): o piso de 12 deixou os 5 assuntos que somam
# ~77% da prova com só 55% do banco. Reforço de +180 itens neles (interpretação +70, termos +35, reescrita I +35,
# colocação/tempos +20, pontuação +20) leva a ~70%. Inglês: provas cobram compreensão, tempos e conectivos; idioms e
# phrasal verbs quase não aparecem, então o reforço vai para compreensão (S4/S7) e gramática de sentido (S5).
# Ciência Política (08/12/2026): 10 itens na prova; na de 2025 caíram formas/sistemas de governo e teoria da democracia
# (CP1), presidencialismo de coalizão e Lijphart (CP3) e política internacional (CP8). Meta total ~300, com peso nesses.
META_PADRAO = 50
META_BANCO = {
    "S8-P10": 144, "S2-P2a": 75, "S7-P9a": 71, "S6-P6": 46, "S3-P3": 42, "S7-P9b": 19, "S2-P2c": 19, "S5-P5b": 19,
    "S3-P4a": 19, "S6-P8": 16, "S2-P2b": 15, "S4-P4b": 15, "S1-P1a": 14, "S1-P1b": 14, "S5-P5a": 12,
    "S1-CP1": 60, "S3-CP3": 50, "S2-CP2": 35, "S4-CP4a": 25, "S5-CP4b": 30, "S9-CP8": 30,
    "S6-CP5a": 20, "S7-CP5b": 15, "S8-CP6": 20, "S8-CP7": 15,
    "S1-ING": 44, "S4-ING": 74, "S7-ING": 64, "S5-ING": 58, "S2-ING": 38, "S3-ING": 38, "S6-ING": 38, "S8-ING": 38, "S9-ING": 38,
}

erros = []

def carregar(p):
    spec = importlib.util.spec_from_file_location(p.stem, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

# ---------- assuntos = metas do cronograma ----------
cron = json.loads((ROOT / "dados" / "cronograma.json").read_text(encoding="utf-8"))
meta_mat, ass = {}, {k: [] for k, _, _ in MATERIAS}
def chave(ed):
    nums = re.findall(r"\d+(?:\.\d+)*", ed or "")
    return [int(x) for x in nums[0].split(".")] if nums else [99]
for s in cron["semanas"]:
    for m in s["metas"]:
        mat = m.get("materia")
        if m.get("tipo") not in ("teoria_questoes", "ingles") or not mat:
            continue
        ed = m.get("edital") or ""
        k = {"REG": "RI" if ed.startswith("P1") else "PL"}.get(mat, mat)
        if k not in ass:
            continue
        meta_mat[m["id"]] = k
        ed_limpo = re.sub(r"^P[12]\s*", "", ed)
        ass[k].append({"id": m["id"], "n": m["assunto"].replace("Inglês · ", ""), "ed": ed_limpo, "_o": chave(ed_limpo)})
for k in ass:
    ass[k].sort(key=lambda a: (a["_o"], a["id"]))
    for a in ass[k]:
        del a["_o"]

def norm(t):
    return re.sub(r"\s+", " ", t).strip()

def item(src, m, t, tx, tag):
    if len(t) != 5:
        erros.append(f"{tag}: item precisa de 5 campos")
        return None
    a, g, e, c, l = t
    if g not in ("C", "E"):
        erros.append(f"{tag}: gabarito {g}")
    if meta_mat.get(a) != m:
        erros.append(f"{tag}: assunto {a} não é de {m}")
    if not e or not c:
        erros.append(f"{tag}: enunciado ou comentário vazio")
    o = {"m": m, "a": a, "g": g, "e": norm(e), "c": norm(c)}
    if l:
        o["l"] = norm(l)
    if tx:
        o["tx"] = tx
    return o

# ---------- simulados ----------
index_sims, banco_itens, banco_txt = [], [], {}
nums = sorted({int(re.match(r"s(\d+)_", p.name).group(1)) for p in (R / "simulados").glob("s*_p1.py")})
enunciados = {}
for num in nums:
    sid = f"S{num:02d}"
    partes = [carregar(R / "simulados" / f"s{num:02d}_p{p}.py") for p in (1, 2)]
    disc = carregar(R / "simulados" / f"s{num:02d}_disc.py").DISC
    textos, itens, provas = {}, [], []
    n = 0
    for p, mod in zip((1, 2), partes):
        textos.update(mod.TEXTOS)
        grupos = []
        for gi, g in enumerate(mod.GRUPOS):
            if g.get("tx") and g["tx"] not in mod.TEXTOS:
                erros.append(f"{sid} P{p} grupo {gi}: texto {g['tx']} inexistente")
            ini = n + 1
            for t in g["itens"]:
                n += 1
                o = item(sid, g["m"], t, g.get("tx"), f"{sid}-{n:03d}")
                if not o:
                    continue
                o["n"] = n
                o["id"] = f"{sid}-{n:03d}"
                itens.append(o)
                ch = o["e"].lower()[:90]
                if ch in enunciados:
                    erros.append(f"{o['id']}: enunciado repetido de {enunciados[ch]}")
                enunciados[ch] = o["id"]
            grupos.append({"m": g["m"], "cmd": g["cmd"], "tx": g.get("tx"), "ini": ini, "fim": n})
        provas.append({"p": p, "nome": PROVAS[p], "grupos": grupos})
        if n != 90 * p:
            erros.append(f"{sid}: prova P{p} termina no item {n} (esperado {90 * p})")
    cont = {}
    for o in itens:
        cont[o["m"]] = cont.get(o["m"], 0) + 1
    if cont != DIST:
        erros.append(f"{sid}: distribuição {cont} difere de {DIST}")
    for p in (1, 2):
        ps = [o for o in itens if (o["n"] <= 90) == (p == 1)]
        c = sum(o["g"] == "C" for o in ps)
        if not 0.4 <= c / max(1, len(ps)) <= 0.6:
            erros.append(f"{sid} P{p}: {c} certos em {len(ps)} (fora de 40–60%)")
    for q in disc["questoes"] + [disc["peca"]]:
        tot = round(sum(a[2] for a in q["aspectos"]), 2)
        if tot != q["valor"]:
            erros.append(f"{sid} {q['titulo']}: aspectos somam {tot}, valor {q['valor']}")
    dd = json.loads(json.dumps(disc))
    for q in dd["questoes"] + [dd["peca"]]:
        q["aspectos"] = [{"c": a[0], "d": a[1], "v": a[2], "x": a[3]} for a in q["aspectos"]]
    meta = getattr(partes[0], "META", {})
    sim = {"id": sid, "titulo": meta.get("titulo", f"Simulado {num}"), "criado": meta.get("criado", datetime.date.today().isoformat()),
           "provas": provas, "textos": textos, "itens": itens, "disc": dd}
    (OUT / f"s{num:02d}.json").write_text(json.dumps(sim, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    h = hashlib.sha1(json.dumps(sim, ensure_ascii=False).encode()).hexdigest()[:8]
    index_sims.append({"id": sid, "titulo": sim["titulo"], "criado": sim["criado"], "arquivo": f"dados/s{num:02d}.json?v={h}", "n": len(itens)})
    for k, t in textos.items():
        banco_txt[f"{sid}:{k}"] = t
    cmd_de = {}
    for pr in provas:
        for g in pr["grupos"]:
            for k in range(g["ini"], g["fim"] + 1):
                cmd_de[k] = g["cmd"]
    for o in itens:
        b = dict(o, src=sid, sn=o["n"], k=cmd_de.get(o["n"], ""))
        del b["n"]
        if b.get("tx"):
            b["tx"] = f"{sid}:{b['tx']}"
        banco_itens.append(b)
    cs = [sum(o["g"] == "C" for o in itens if (o["n"] <= 90) == (p == 1)) for p in (1, 2)]
    print(f"{sid}: {len(itens)} itens | {cont} | certos P1 {cs[0]}/90, P2 {cs[1]}/90")

# ---------- banco de treino ----------
for p in sorted((R / "banco").glob("*.py")) if (R / "banco").exists() else []:
    mod = carregar(p)
    for k, t in getattr(mod, "TEXTOS", {}).items():
        banco_txt[f"B:{p.stem}:{k}"] = t
    for gi, g in enumerate(mod.GRUPOS):
        for i, t in enumerate(g["itens"]):
            tx = f"B:{p.stem}:{g['tx']}" if g.get("tx") else None
            o = item("B", g["m"], t, tx, f"{p.name} g{gi} i{i}")
            if not o:
                continue
            o["id"] = "B" + hashlib.sha1((o["a"] + "|" + o["e"]).encode()).hexdigest()[:10]
            o["src"] = "B"
            o["k"] = g["cmd"]
            ch = o["e"].lower()[:90]
            if ch in enunciados:
                erros.append(f"{p.name}: enunciado repetido de {enunciados[ch]}")
            enunciados[ch] = o["id"]
            banco_itens.append(o)

ids = [o["id"] for o in banco_itens]
if len(ids) != len(set(ids)):
    erros.append("ids repetidos no banco")

if erros:
    print("\nERROS:")
    for e in erros:
        print(" -", e)
    sys.exit(1)

banco = {"textos": banco_txt, "itens": banco_itens}
bj = json.dumps(banco, ensure_ascii=False, separators=(",", ":"))
(OUT / "banco.json").write_text(bj, encoding="utf-8")
hb = hashlib.sha1(bj.encode()).hexdigest()[:8]
index = {"materias": [{"k": k, "p": p, "n": n, "ass": ass[k]} for k, p, n in MATERIAS], "metaMat": meta_mat,
         "sims": index_sims, "banco": {"arquivo": f"dados/banco.json?v={hb}", "n": len(banco_itens)}}
(OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
pa = {}
for o in banco_itens:
    if o["src"] == "B":
        x = pa.setdefault(o["a"], [0, 0])
        x[0] += 1
        x[1] += o["g"] == "C"
for a_, (n_, c_) in sorted(pa.items()):
    print(f"  {a_}: {n_}/{META_BANCO.get(a_, META_PADRAO)} itens novos, {c_} certos ({round(100 * c_ / n_)}%)" + ("  <- desequilibrado" if not 0.35 <= c_ / n_ <= 0.65 else ""))
print("progresso do banco (itens novos / meta):")
for k, _, _ in MATERIAS:
    meta_k = sum(META_BANCO.get(a["id"], META_PADRAO) for a in ass[k])
    feito = sum(min(pa.get(a["id"], [0])[0], META_BANCO.get(a["id"], META_PADRAO)) for a in ass[k])
    print(f"  {k}: {feito}/{meta_k}")
por = {}
for o in banco_itens:
    por[o["m"]] = por.get(o["m"], 0) + 1
print(f"banco: {len(banco_itens)} itens | {por}")
