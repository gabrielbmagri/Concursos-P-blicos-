#!/usr/bin/env python3
"""Gera painel/index.html (autônomo) e o fragmento para Artifact a partir de dados/cronograma.json."""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "dados"))
from leiseca import refs
root = pathlib.Path(__file__).resolve().parent
src = json.load(open(root.parent / "dados" / "cronograma.json", encoding="utf-8"))
K = dict(ordem="o", bloco="b", materia="k", assunto="a", edital="e", tipo="t",
         itens_alvo="i", repeticoes="rp", o_que_fazer="w", fonte_teoria="ft", lei_seca="ls", guia="g", topicos="tp", legado="lg")
def meta(m):
    out = {"id": m["id"]}
    for a, b in K.items():
        v = m.get(a)
        if v not in (None, "", []) and not (a == "repeticoes" and v == 1):
            out[b] = v
    if m.get("lei_seca"):
        lr = refs(m["lei_seca"])
        if lr: out["lr"] = lr
    return out
data = {
    "curso": src["meta"]["concurso"].split(" (")[0],
    "prova": src["meta"]["prova"],
    "fol": src["meta"].get("dias_sem_estudo", []),
    "adi": src["meta"].get("reagendamentos", {}),
    "ideias": src["meta"].get("ideias_discursiva", []),
    "med": json.load(open(root.parent / "dados" / "meditacoes.json", encoding="utf-8")),
    "info": json.load(open(root.parent / "dados" / "informacoes.json", encoding="utf-8")),
    "ing": json.load(open(root.parent / "dados" / "ingles.json", encoding="utf-8"))["missoes"],
    "rev": {"iv": src["meta"]["revisoes"]["intervalos_dias"], "i": src["meta"]["revisoes"]["itens"], "pd": src["meta"]["revisoes"].get("por_desempenho"),
            "d1": src["meta"]["revisoes"].get("primeira_dias", 1), "cap": src["meta"]["revisoes"].get("max_por_dia"),
            "ret": src["meta"]["revisoes"].get("retomada"), "dsem": src["meta"]["revisoes"].get("dias_semana")},
    "rit": src["meta"].get("ritmo_diario", []),
    "rgsab": src["meta"].get("rg_sabado_desde"),
    "mat": {k: {"n": v["nome"], "p": v["prova"]} for k, v in src["meta"]["materias"].items()},
    "sem": [{"id": s["id"], "i": s["inicio"], "f": s["fim"], "fase": s["fase"], "fer": s["feriado"],
             "obs": s["observacao"], "rg": 0 if s.get("rg") is False else 1, "m": [meta(m) for m in s["metas"]]} for s in src["semanas"]],
}
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
import datetime
build = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
frag = (root / "template.html").read_text(encoding="utf-8").replace("__DATA__", blob).replace("__BUILD__", build)
out = sys.argv[1] if len(sys.argv) > 1 else None
if out:
    pathlib.Path(out).write_text(frag, encoding="utf-8")
head = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta name="theme-color" content="#087a40"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Atlas"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="apple-touch-icon.png?v=4"><link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png?v=4"><link rel="icon" type="image/png" sizes="192x192" href="icon-192.png?v=4"><link rel="shortcut icon" href="favicon.ico?v=4">'
        '<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js"></script>'
        '<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-auth-compat.js"></script>'
        '<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore-compat.js"></script>'
        '<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-messaging-compat.js"></script>'
        '<script src="firebase-config.js"></script>'
        '<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}[hidden]{display:none!important}</style></head><body>')
(root / "index.html").write_text(head + frag + "</body></html>", encoding="utf-8")
(root.parent / "functions" / "meditacoes.json").write_text((root.parent / "dados" / "meditacoes.json").read_text(encoding="utf-8"), encoding="utf-8")
print("ok", len(frag) // 1024, "KB")
import runpy
runpy.run_path(str(root / "carimbar.py"))
# conferência das contas da dieta: se falhar, o build para (não publique). Para pular sem Playwright: SEM_TESTE_DIETA=1
import os, shutil, subprocess
if not os.environ.get("SEM_TESTE_DIETA"):
    if not shutil.which("node"):
        sys.exit("ERRO: node não encontrado para conferir a dieta (testes/dieta.js). Instale ou rode com SEM_TESTE_DIETA=1 se não mexeu na dieta.")
    r = subprocess.run(["node", str(root.parent / "testes" / "dieta.js")], cwd=str(root.parent))
    if r.returncode != 0:
        sys.exit("ERRO: a conferência da dieta falhou. Corrija antes de publicar.")
