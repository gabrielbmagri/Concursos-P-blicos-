"""Gera o Vade Mecum do sistema GCM Angra: só os artigos citados no edital.

uso: python3 dados/gcm/vade.py <pasta com os htm do Planalto>   (baixa o que faltar)
Saída: painel/gcm/v/<id>.json e painel/gcm/v/indice.json.

- LEIS: id, nome, apelido, matéria, fonte e recorte. Recorte: "1-9,11" (artigos) e,
  com colchetes, partes do artigo: "5[caput,I-IV,§2]".
- Fonte terminada em .txt fica em dados/gcm/leis (textos fora do Planalto).
- O edital (17.6 e 17.7) só cobra norma publicada até 18/11/2026: o que veio nas normas
  de NOVAS é descartado, e a redação anterior, riscada no Planalto, volta.
"""
import html.parser, json, pathlib, re, subprocess, sys, time

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SAI = RAIZ / "painel/gcm/v"
TXT = pathlib.Path(__file__).parent / "leis"
P = "https://www.planalto.gov.br/ccivil_03/"
NOVAS = re.compile(r"\((?:Reda|Inclu|Revoga|Acresc|Renum)[^()]*(?:Constitucional n[ºo°] ?14[23]|Lei n[ºo°] ?15\.(?:555|556|582|587))\b[^()]*\)")
NOTAS = re.compile(r"\((?:Reda[çc]|Inclu|Vide|Renumer|Vig[êe]|Acresc|Regula|Produ|Promulg|Revogad[oa] pel|Alterad)[^()]*(?:\([^()]*\)[^()]*)*\)|\bVig[êe]ncia\b\s*$|Produ[çc][ãa]o de efeitos?\s*$")
ROT = re.compile(r"^\W{0,3}(Art\s?\.? ?\d[\d.]*\s?[ºo°ª]?(?:-[A-Z]{1,2})?|§ ?\d+\s?[ºo°]?(?:-[A-Z])?|Parágrafo único|[IVXLC]+(?:-[A-Z])?(?= ?[-–.])|[a-z]\)|Pena|\d+\.)", re.I)

LEIS = [
    # Noções de Direitos Humanos
    ("cfdh", "Constituição Federal", "Tratados de direitos humanos", "dh", "cf|constituicao/constituicaocompilado.htm", "5[§2,§3]"),
    ("dudh", "Declaração Universal dos Direitos Humanos", "ONU, 1948", "dh", "dudh.txt", ""),
    ("cadh", "Pacto de São José da Costa Rica", "Convenção Americana, Decreto 678/1992", "dh", "d678|decreto/d0678.htm", "1,4,5,7,8,11"),
    ("bangkok", "Regras de Bangkok", "Mulheres presas, Resolução ONU 2010/16", "dh", "bangkok.txt", ""),
    ("cat", "Convenção da ONU contra a Tortura", "Decreto 40/1991", "dh", "d40|decreto/1990-1994/d0040.htm", "1"),
    ("l9455", "Lei de Tortura", "Lei 9.455/1997", "dh", "l9455|leis/l9455.htm", "1-4"),
    ("conduta", "Código de Conduta para Agentes da Lei", "ONU, Resolução 34/169", "dh", "conduta.txt", ""),
    ("pbuf", "Princípios Básicos sobre o Uso da Força", "ONU, 1990", "dh", "pbuf.txt", ""),
    ("p855", "Portaria do Uso da Força", "Portaria MJSP 855/2025", "dh", "p855.txt", ""),
    ("l7716", "Lei do Racismo", "Lei 7.716/1989", "dh", "l7716|leis/l7716.htm", "1,2-A,20"),
    ("l11340", "Lei Maria da Penha", "Lei 11.340/2006", "dh", "mp|_ato2004-2006/2006/lei/l11340.htm", "5,7,22,24-A"),
    ("d7053", "População em Situação de Rua", "Decreto 7.053/2009", "dh", "d7053|_ato2007-2010/2009/decreto/d7053.htm", "1[§unico],5"),
    # Penal e Processual Penal
    ("cp", "Código Penal", "Decreto-Lei 2.848/1940", "dp", "cp|decreto-lei/del2848compilado.htm", "1,2,13-18,23-29,121[caput,§1,§2],121-A,121-B,129,135,147,147-A,147-B,147-C,155,157,163,180,180-A,312,316,317,319,327,329,330,331,333"),
    ("cpp", "Código de Processo Penal", "Decreto-Lei 3.689/1941", "pp", "cpp|decreto-lei/del3689compilado.htm", "4-6,158-A,158-B,158-C,158-D,158-E,158-F,240,244,301-306,310"),
    ("d8858", "Uso de Algemas", "Decreto 8.858/2016", "pp", "d8858|_ato2015-2018/2016/decreto/d8858.htm", "1-4"),
    ("sv", "Súmulas Vinculantes", "STF, súmulas 11 e 25", "pp", "sv.txt", ""),
    # Legislação extravagante
    ("l13022", "Estatuto Geral das Guardas Municipais", "Lei 13.022/2014", "le", "l13022|_ato2011-2014/2014/lei/l13022.htm", "1-22"),
    ("l2872", "Lei da Guarda de Angra", "Lei Municipal 2.872/2012", "le", "l2872.txt", ""),
    ("l10826", "Estatuto do Desarmamento", "Lei 10.826/2003", "le", "l10826|leis/2003/l10.826compilado.htm", "6[caput,III,IV,§3],12,14,15,16,20"),
    ("l13869", "Lei de Abuso de Autoridade", "Lei 13.869/2019", "le", "l13869|_ato2019-2022/2019/lei/l13869.htm", "1-8,13,15-A,16,22-25,28,33,38"),
    ("l13060", "Instrumentos de Menor Potencial Ofensivo", "Lei 13.060/2014", "le", "l13060|_ato2011-2014/2014/lei/l13060.htm", "1-8"),
    ("d12341", "Decreto do Uso da Força", "Decreto 12.341/2024", "le", "d12341|_ato2023-2026/2024/decreto/d12341.htm", "1-11"),
    ("l9099", "Lei dos Juizados Especiais", "Lei 9.099/1995", "le", "l9099|leis/l9099.htm", "1-97"),
    ("ctb", "Código de Trânsito Brasileiro", "Lei 9.503/1997", "le", "ctb|leis/l9503compilado.htm", "24,161-312,312-A,312-B"),
    ("r947", "Resolução CONTRAN 947/2022", "Resolução do CONTRAN", "le", "r947.txt", ""),
    ("r996", "Resolução CONTRAN 996/2023", "Ciclomotores, bicicletas elétricas e autopropelidos", "le", "r996.txt", ""),
    ("eca", "Estatuto da Criança e do Adolescente", "Lei 8.069/1990", "le", "l8069|leis/l8069compilado.htm", "2,13,103-109,171-178"),
    ("l9605", "Lei de Crimes Ambientais", "Lei 9.605/1998", "le", "l9605|leis/l9605.htm", "29,32,38,38-A,40,41,54,62,63,65,70"),
    # Administrativo
    ("cfda", "Constituição Federal", "Administração e servidores", "da", "cf|constituicao/constituicaocompilado.htm", "37[caput,I-V,§6],41"),
    ("ctn", "Código Tributário Nacional", "Poder de polícia, Lei 5.172/1966", "da", "ctn|leis/l5172compilado.htm", "78"),
    ("l412", "Estatuto do Servidor de Angra", "Lei Municipal 412/1995", "da", "l412.txt", ""),
    ("cc", "Código Civil", "Bens públicos, Lei 10.406/2002", "da", "cc|leis/2002/l10406compilada.htm", "98-103"),
    ("l8429", "Lei de Improbidade Administrativa", "Lei 8.429/1992", "da", "l8429|leis/l8429compilada.htm", "1,9-12"),
    # Constitucional
    ("cf", "Constituição Federal", "Princípios, direitos, Município, segurança e ambiente", "dc", "cf|constituicao/constituicaocompilado.htm",
     "1-4,5[caput,I-IV,X,XI,XV,XVI,XLI-XLIII,XLIX,LIV-LVII,LXI-LXVI,LXVIII,LXIX],18,21[caput,XXIII],22[caput,XXVI],23[caput,III,IV,VI,VII],29-31,144,177[caput,V],216[caput,I-V,§1],225[caput,§1,III,§3,§4,§6]"),
    ("l4118", "Lei da CNEN", "Lei 4.118/1962", "dc", "l4118|leis/l4118.htm", "1-4"),
    ("l7781", "Lei 7.781/1989", "Altera a política nuclear (Lei 6.189/1974)", "dc", "l7781|leis/l7781.htm", "*"),
    ("l10308", "Lei dos Rejeitos Radioativos", "Lei 10.308/2001", "dc", "l10308|leis/leis_2001/l10308.htm", "1-13"),
    ("l12731", "Lei do SIPRON", "Lei 12.731/2012", "dc", "l12731|_ato2011-2014/2012/lei/l12731.htm", "1-6"),
    ("l14222", "Lei da Autoridade Nacional de Segurança Nuclear", "Lei 14.222/2021", "dc", "l14222|_ato2019-2022/2021/lei/l14222.htm", "1-6"),
    ("l14514", "Lei dos Minérios Nucleares", "Lei 14.514/2022", "dc", "l14514|_ato2019-2022/2022/lei/l14514.htm", "1-8"),
    ("l13675", "Lei do Susp", "Lei 13.675/2018", "dc", "l13675|_ato2015-2018/2018/lei/l13675.htm", "*"),
    # Informática
    ("lgpd", "Lei Geral de Proteção de Dados", "Lei 13.709/2018", "in", "lgpd|_ato2015-2018/2018/lei/l13709compilado.htm", "5[caput,I,II],6"),
]

# avisos ao aluno, fora do texto da lei (o app mostra em destaque)
NOTAS_APP = {
    ("l10826", "6"): "O STF derrubou o inciso IV e o limite de habitantes do inciso III (ADC 38, ADI 5.538 e ADI 5.948): o porte vale para guardas de qualquer Município.",
    ("cf", "144"): "Texto que vale para a prova. A Emenda 142/2026 mudou este artigo depois de 18/11/2026 e não é cobrada.",
    ("l9605", "29"): "Texto que vale para a prova. A Lei 15.587/2026 mudou este artigo depois de 18/11/2026 e não é cobrada.",
    ("l9605", "32"): "Texto que vale para a prova. A Lei 15.587/2026 mudou este artigo depois de 18/11/2026 e não é cobrada.",
}


def ler(f):
    b = f.read_bytes()
    if b[:2] == b"\xff\xfe": return b.decode("utf-16")
    if b[:3] == b"\xef\xbb\xbf" or b"charset=utf-8" in b[:3000].lower(): return b.decode("utf-8", "replace")
    return b.decode("cp1252", "replace")


class Risca(html.parser.HTMLParser):
    """texto da página com um parágrafo por linha; o riscado (tag ou CSS) sai entre ⟦ ⟧"""
    VAZIAS = {"br", "img", "hr", "meta", "link", "input", "base", "col"}

    def __init__(self):
        super().__init__(); self.o, self.pilha, self.mudo = [], [], 0

    def handle_starttag(self, t, at):
        if t in ("script", "style", "title"): self.mudo += 1
        if t == "br": self.o.append("\n")
        if t in self.VAZIAS: return
        if t == "p": self.fecha("p")
        self.pilha.append((t, t in ("strike", "s", "del") or "line-through" in (dict(at).get("style") or "")))

    def fecha(self, t):
        for i in range(len(self.pilha) - 1, -1, -1):
            if self.pilha[i][0] == t:
                # fechar o parágrafo não encerra um <strike> aberto fora dele
                self.pilha = self.pilha[:i] + ([] if t == "p" or t in ("div", "tr", "td", "table") else self.pilha[i + 1:]); return

    def handle_endtag(self, t):
        if t in ("script", "style", "title"): self.mudo = max(0, self.mudo - 1)
        self.fecha(t)
        if t in ("p", "div", "tr", "h1", "h2", "h3", "h4", "h5"): self.o.append("\n")

    def handle_data(self, d):
        if self.mudo: return
        d = re.sub(r"\s+", " ", d)
        self.o.append("⟦" + d + "⟧" if d.strip() and any(x[1] for x in self.pilha) else d)


def linhas(f):
    """linhas do texto em vigor em 18/11/2026, sem as notas de alteração"""
    s = ler(f)
    p = Risca(); p.feed(s); p.close(); s = "".join(p.o)
    cru = [re.sub(" +", " ", x).strip() for x in s.split("\n")]
    cru = [x for x in cru if x.replace("⟦", "").replace("⟧", "").strip()]
    rot = lambda x: re.sub(r"\W|[ºo°ª]$", "", m[1].lower()) if (m := ROT.match(x.strip())) else None
    dentro = lambda x: "".join(re.findall(r"⟦(.*?)⟧", x)).strip()
    fora = lambda x: re.sub(r"⟦.*?⟧", "", x).strip()
    out = []  # [texto vivo, texto riscado]
    for x in cru:
        v, r = fora(x), dentro(x)
        if NOVAS.search(v):
            corpo = NOTAS.sub("", v).strip(" .")
            if not corpo:            # "⟦texto⟧ (Revogado pela nova)": o texto ainda valia
                v = r
            else:                    # redação nova: volta a riscada mais próxima com o mesmo rótulo
                if "Inclu" not in NOVAS.search(v)[0]:
                    for o in reversed(out[-8:]):
                        if o[1] and rot(o[1]) == rot(v):
                            if not o[0]: o[0] = o[1]
                            break
                v = ""
        out.append([v, r])
    r = []
    for v, _ in out:
        v = re.sub(" +", " ", NOTAS.sub("", v)).strip()
        v = re.sub(r"\s+([.,;:])", r"\1", v)
        v = re.sub(r"\b(\d+)[oO°](?=[\s.,;-]|$)", r"\1º", v)
        v = re.sub(r"\s+(CAP[ÍI]TULO|SE[ÇC][ÃA]O|T[ÍI]TULO) [IVXLC]+.*$", "", v) if ROT.match(v) else v
        v = v.replace("Comp osição", "Composição").replace("COMPETÉNCIAS", "COMPETÊNCIAS")
        # rubrica e artigo colados no parágrafo anterior (CP, 147-B)
        for w in re.sub(r"(?<=[.;]) ([A-ZÁÉ][^.;:]{5,70}) (Art\. \d+-[A-Z]\.)", r"\n\1\n\2", re.sub(r"(?<=[.;]) (Art\. \d+-[A-Z]\.)", r"\n\1", v)).split("\n"):
            if not re.search(r"\w", w): continue
            if re.sub(ROT, "", w).strip(" -–.;") in ("", "(revogado)", "(Revogado)", "(VETADO)", "revogado") and not titulo(w): continue
            r.append(w)
    return r


ART = re.compile(r"^\W{0,3}(?:Art\s?\.?|ARTIGO) ?(\d[\d.]*)\s?[ºo°ª]?\.?((?:-[A-Z]{1,2})?)(?![\w])\s*[.\-–]?\s*", re.I)
CAP = re.compile(r"^(T[ÍI]TULO|CAP[ÍI]TULO|SE[ÇC][ÃA]O|SUBSE[ÇC][ÃA]O|LIVRO|PARTE|DISPOSI\w*)\b", re.I)


def titulo(x):
    return not ROT.match(x) and len(x) < 130 and not re.search(r"[.;:,]$|”$|\"$", x) or bool(CAP.match(x))


def caixa(x):
    return x.capitalize() if x.upper() == x else x


def artigos(ls):
    r, solto = [], []
    for x in ls:
        m = None if x[0] in "\"“'”‘’" else ART.match(x)
        if m:
            tit = [] if r else solto[-1:]
            while r and len(r[-1]["t"]) > 1 and titulo(r[-1]["t"][-1]): tit.insert(0, r[-1]["t"].pop())
            tit = [t for t in tit if not CAP.match(t)]
            r.append({"n": m[1].strip(".").replace(".", "") + m[2].upper(), "r": caixa(tit[-1]) if tit else "", "t": [x[m.end():].strip()] if x[m.end():].strip() else []})
        elif r:
            r[-1]["t"].append(x)
        elif titulo(x) and not re.search(r"Subchefia|Presid|Casa Civil|Vide|Vig[êe]|Mensagem|n[ºo°]|DECRETO|\d", x):
            solto.append(x)
    if r:
        while len(r[-1]["t"]) > 1 and re.match(r"Bras[íi]lia,|Este texto|\*|Senado Federal,|[A-ZÁÉÍÓÚÃÕÇ .]+$", r[-1]["t"][-1]): r[-1]["t"].pop()
        for i, x in enumerate(r[-1]["t"]):
            if re.match(r"(Bras[íi]lia|Rio de Janeiro), ", x): r[-1]["t"] = r[-1]["t"][:i]; break
    return r


def unicos(arts):
    """número repetido (veto e depois promulgação): vale o último texto completo"""
    tam = lambda a: sum(map(len, a["t"])); por = {}
    for a in arts: por.setdefault(a["n"], []).append(a)
    r = [[a for a in v if tam(a) >= .4 * max(map(tam, v))][-1] for v in por.values()]
    for a in r: # a promulgação da Lei 13.869 emenda os artigos seguintes entre aspas
        c = next((i for i, x in enumerate(a["t"]) if x.startswith("“CAPÍTULO")), None)
        if c: a["t"] = a["t"][:c]
    return sorted(r, key=lambda a: (int(re.match(r"\d+", a["n"])[0]), a["n"]))


def rom(s):
    v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}; t = 0
    for i, c in enumerate(s): t += -v[c] if i + 1 < len(s) and v[s[i + 1]] > v[c] else v[c]
    return t


def parte(linhas_, spec):
    """só o caput, os incisos e os parágrafos pedidos"""
    itens = spec.split(","); inc = set(); par = set(); cap = "caput" in itens; pai = None; incpar = {}
    for i in itens:
        if i.startswith("§"): par.add(i[1:]); pai = i[1:]
        elif i != "caput":
            a, _, b = i.partition("-"); f = set(range(rom(a), rom(b or a) + 1))
            if pai: incpar.setdefault(pai, set()).update(f)
            else: inc |= f
    r, onde, viva = [], "caput", cap
    for k, x in enumerate(linhas_):
        m = re.match(r"\W{0,2}(?:§ ?(\d+)|(Parágrafo único))", x); n = re.match(r"([IVXLC]+)(?:-[A-Z])? ?[-–.]", x)
        if m: onde = m[1] or "unico"; viva = onde in par
        elif n and onde == "caput": viva = rom(n[1]) in inc
        elif n and onde in incpar: viva = rom(n[1]) in incpar[onde]
        elif k and titulo(x) and not re.match(r"[a-z]\)", x): continue
        if viva: r.append(x)
    return r


def recorta(arts, spec):
    if spec == "*": return arts, []
    r, falta = [], []
    for p in re.findall(r"[^,\[]+(?:\[[^\]]*\])?", spec):
        p = p.strip(","); n, _, dentro = p.partition("["); dentro = dentro.rstrip("]")
        m = re.fullmatch(r"(\d+)-(\d+)", n)
        if m: a = [x for x in arts if int(m[1]) <= int(re.match(r"\d+", x["n"])[0]) <= int(m[2])]
        else: a = [x for x in arts if x["n"] == n]
        if not a: falta.append(n)
        for x in a:
            if dentro: x = {**x, "t": parte(x["t"], dentro), "p": 1}
            if not any(y["n"] == x["n"] and y["t"] == x["t"] for y in r): r.append(x)
    return r, falta


def texto(f):
    """dados/gcm/leis/*.txt: '# Rótulo | título' abre um artigo; cada linha é um parágrafo; '@url' é a fonte"""
    r, url = [], ""
    for x in f.read_text(encoding="utf-8").splitlines():
        x = x.strip()
        if not x: continue
        if x.startswith("@"): url = x[1:]
        elif x.startswith("# "):
            a, _, b = x[2:].partition("|"); r.append({"n": a.strip(), "r": b.strip(), "t": []})
        else: r[-1]["t"].append(x)
    return r, url


def main():
    pasta = pathlib.Path(sys.argv[1]); pasta.mkdir(parents=True, exist_ok=True); SAI.mkdir(exist_ok=True)
    idx, cache, falhou = [], {}, False
    for id_, nome, sub, mat, fonte, spec in LEIS:
        if fonte.endswith(".txt"):
            if not (TXT / fonte).exists(): print("FALTA", fonte); continue
            arts, url = texto(TXT / fonte)
        else:
            arq, url = fonte.split("|"); url = P + url; f = pasta / (arq + ".htm")
            if not f.exists():
                subprocess.run(["curl", "-sSL", "--http1.1", "-A", "Mozilla/5.0 Chrome/130.0", "-o", str(f), url], check=True); time.sleep(1)
            if arq not in cache: cache[arq] = artigos(linhas(f))
            todos = cache[arq]
            if arq == "cf": # o ADCT repete a numeração
                todos = todos[:next(i for i, a in enumerate(todos) if a["n"] == "250") + 1]
            if arq not in ("d40", "d678"): todos = unicos(todos)
            if arq in ("d40", "d678"): # a convenção vem depois dos artigos do decreto
                todos = todos[max(i for i, a in enumerate(todos) if a["n"] == "1"):]
            arts, falta = recorta(todos, spec)
            if falta: print("ERRO", id_, "sem artigos", falta); falhou = True
        arts = [{**a, "t": a["t"] + ["* " + NOTAS_APP[id_, a["n"]]]} if (id_, a["n"]) in NOTAS_APP else a for a in arts if a["t"]]
        vazio = [a["n"] for a in arts if not a["t"]]
        if vazio: print("ERRO", id_, "vazios", vazio); falhou = True
        (SAI / (id_ + ".json")).write_text(json.dumps({"url": url, "a": arts}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        idx.append([id_, nome, sub, mat, [a["n"] for a in arts]])
        print(f"{id_:8} {len(arts):4} {(SAI/(id_+'.json')).stat().st_size//1024:4} KB")
    (SAI / "indice.json").write_text(json.dumps(idx, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    sys.exit(falhou)


if __name__ == "__main__": main()
