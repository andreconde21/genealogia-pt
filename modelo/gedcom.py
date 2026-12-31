#!/usr/bin/env python3
"""Exporta a árvore para GEDCOM, o formato que os programas de genealogia leem.

    python3 gedcom.py familia.json familia.ged

Quem pode estar vivo sai só como «Pessoa viva», sem nome, datas nem notas: sem data
de morte, e nascido há menos de 110 anos ou sem ano de nascimento conhecido (a não ser
que um filho ou neto prove que é antigo). --com-vivos desliga isto, para uso privado.

O nível de prova vai numa nota. As hipóteses ficam de fora, porque numa árvore
partilhada espalham-se como factos; --com-hipoteses inclui-as.

Só precisa do Python 3 (biblioteca padrão).
"""
import argparse
from datetime import date
from pathlib import Path

from arvore import NIVEIS, carregar
from verificar import ano

LIMITE = 110


def vivos(pessoas):
    """Quem pode estar vivo. Na dúvida, está."""
    filhos = {}
    for i, p in pessoas.items():
        for lado in ("pai", "mae"):
            if p.get(lado):
                filhos.setdefault(p[lado], []).append(i)

    def nasceu_ate(i):
        """O ano mais tardio em que pode ter nascido, pelo próprio ou pelos descendentes."""
        n = ano(pessoas[i].get("n"))
        limites = [n[0] + (5 if n[1] else 0)] if n else []
        limites += [x - 13 for x in map(nasceu_ate, filhos.get(i, [])) if x]
        return min(limites) if limites else None

    hoje = date.today().year
    return {i for i, p in pessoas.items()
            if not p.get("f") and ((nasceu_ate(i) or hoje) > hoje - LIMITE)}


def linha(nivel, etiqueta, texto=""):
    """Uma linha GEDCOM. Os textos compridos ou com parágrafos partem-se em CONC e CONT."""
    saida = []
    for k, par in enumerate(str(texto).replace("\r", "").split("\n")):
        par = par.replace("@", "@@")
        t, nv = (etiqueta, nivel) if k == 0 else ("CONT", nivel + 1)
        while True:
            # não acabar num espaço nem a meio de «@@»: os leitores cortam ou estragam
            corte = min(len(par), 180)
            while corte < len(par) and corte > 1 and (par[corte - 1] in " @" or par[corte] == " "):
                corte -= 1
            saida.append(f"{nv} {t} {par[:corte]}".rstrip())
            par = par[corte:]
            if not par:
                break
            t, nv = "CONC", nivel + 1
    return saida


def nome(texto):
    """O último nome vai como apelido, que é o que os programas pedem. É uma convenção."""
    partes = texto.replace("/", " ").split()
    if len(partes) < 2:
        return " ".join(partes)
    return f"{' '.join(partes[:-1])} /{partes[-1]}/"


def exportar(d, com_vivos=False, com_hipoteses=False):
    P = d["pessoas"]
    fora = set() if com_hipoteses else {i for i, p in P.items() if p["nivel"] == "hipotese" and i != d["raiz"]}
    # quem só se liga à raiz através de uma hipótese também fica de fora
    if fora:
        dentro, fila = set(), [d["raiz"]]
        while fila:
            i = fila.pop()
            if i in dentro or i in fora:
                continue
            dentro.add(i)
            fila += [P[i][l] for l in ("pai", "mae") if P[i].get(l)]
    else:
        dentro = set(P)
    ocultos = set() if com_vivos else vivos(P)
    num = {i: f"@I{k}@" for k, i in enumerate((x for x in P if x in dentro), 1)}

    familias, sexo = {}, {}
    for i in num:
        pai, mae = (P[i].get(l) if P[i].get(l) in num else None for l in ("pai", "mae"))
        if pai:
            sexo[pai] = "M"
        if mae:
            sexo[mae] = "F"
        if pai or mae:
            familias.setdefault((pai, mae), []).append(i)
    fam = {c: f"@F{k}@" for k, c in enumerate(familias, 1)}

    L = ["0 HEAD", "1 SOUR genealogia-pt", "1 GEDC", "2 VERS 5.5.1", "2 FORM LINEAGE-LINKED",
         "1 CHAR UTF-8", "1 SUBM @S1@", "0 @S1@ SUBM", "1 NAME genealogia-pt"]
    for i, ref in num.items():
        p = P[i]
        L.append(f"0 {ref} INDI")
        L += linha(1, "NAME", "Pessoa viva" if i in ocultos else nome(p["nome"]))
        if i in sexo:
            L.append(f"1 SEX {sexo[i]}")
        if i not in ocultos:
            for campo, etiqueta in (("n", "BIRT"), ("f", "DEAT")):
                if p.get(campo):
                    L.append(f"1 {etiqueta}")
                    a = ano(p[campo])
                    if a:
                        L.append(f"2 DATE {'ABT ' if a[1] else ''}{a[0]}")
                    # a data tal como está escrita, com o lugar
                    L += linha(2, "NOTE", p[campo])
            L += linha(1, "NOTE", "Nível de prova: " + NIVEIS[p["nivel"]][0])
            if p.get("nota"):
                L += linha(1, "NOTE", p["nota"])
            for r in d.get("registos", []):
                # um documento que também nomeia alguém vivo não se cita
                if i in r.get("pessoas", []) and not ocultos & set(r["pessoas"]):
                    livro = d["livros"][r["livro"]]
                    url = r.get("url") or livro.get("url") or ""
                    L += linha(1, "NOTE", f"{r['titulo']}. {livro['titulo']}, {r['ref']}. {url}".strip())
        for c, filhos in familias.items():
            if i in filhos:
                L.append(f"1 FAMC {fam[c]}")
            if i in c:
                L.append(f"1 FAMS {fam[c]}")
    for (pai, mae), filhos in familias.items():
        L.append(f"0 {fam[(pai, mae)]} FAM")
        if pai:
            L.append(f"1 HUSB {num[pai]}")
        if mae:
            L.append(f"1 WIFE {num[mae]}")
        L += [f"1 CHIL {num[i]}" for i in filhos]
    L.append("0 TRLR")
    return "\n".join(L) + "\n", len(num), len(ocultos & set(num)), len(P) - len(num)


def main():
    a = argparse.ArgumentParser(description="Exporta a árvore para GEDCOM.")
    a.add_argument("familia")
    a.add_argument("saida")
    a.add_argument("--com-vivos", action="store_true", help="inclui nomes e datas de quem pode estar vivo")
    a.add_argument("--com-hipoteses", action="store_true", help="inclui as hipóteses")
    o = a.parse_args()
    texto, n, v, h = exportar(carregar(o.familia), o.com_vivos, o.com_hipoteses)
    Path(o.saida).write_text(texto, encoding="utf-8")
    print(f"{n} pessoas em {o.saida}; {v} possivelmente vivas, sem nome; {h} de fora por hipótese")


if __name__ == "__main__":
    main()
