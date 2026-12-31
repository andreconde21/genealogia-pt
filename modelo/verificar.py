#!/usr/bin/env python3
"""Verifica a árvore e diz o que provar primeiro.

    python3 verificar.py familia.json
    python3 verificar.py familia.json --amostra 10

1. Datas que não batem certo (só avisa, não corrige).
2. Os elos fracos: por cada pessoa «provável» ou «hipótese», quantos antepassados
   ficam pendurados nela. Prove primeiro quem está no topo da lista.
3. Com --amostra N, sorteia documentos para reler às cegas: escreve pedido.json
   (o que se dá a quem relê) e chave.json (o que a árvore diz; não se mostra).

Só precisa do Python 3 (biblioteca padrão).
"""
import argparse
import json
import random
import re
from pathlib import Path

from arvore import carregar

FRACOS = ("provavel", "hipotese")


def ano(texto):
    """O ano de uma data escrita à mão. Devolve (ano, é_aproximado) ou None."""
    m = re.search(r"\b(1[0-9]{3}|20[0-9]{2})\b", texto or "")
    if not m:
        return None
    return int(m.group()), bool(re.search(r"cerca|c\.|antes|depois|entre|\?", texto, re.I))


def datas(pessoas):
    avisos = []
    for p in pessoas.values():
        n, f = ano(p.get("n")), ano(p.get("f"))
        if n and f:
            folga = 5 if n[1] or f[1] else 0
            if f[0] + folga < n[0]:
                avisos.append(f"{p['nome']}: morre ({f[0]}) antes de nascer ({n[0]})")
            elif f[0] - n[0] > 105 + folga:
                avisos.append(f"{p['nome']}: viveu {f[0] - n[0]} anos? Podem ser duas pessoas")
        for lado, novo, velho in (("pai", 14, 75), ("mae", 13, 50)):
            q = pessoas.get(p.get(lado))
            if not (q and n):
                continue
            nq, fq = ano(q.get("n")), ano(q.get("f"))
            if nq:
                folga, idade = (5 if n[1] or nq[1] else 0), n[0] - nq[0]
                if idade < novo - folga or idade > velho + folga:
                    avisos.append(f"{q['nome']}: teria {idade} anos quando nasceu {p['nome']}")
            if fq:
                # um pai pode morrer durante a gravidez
                folga = (5 if n[1] or fq[1] else 0) + (1 if lado == "pai" else 0)
                if n[0] > fq[0] + folga:
                    avisos.append(f"{q['nome']}: já tinha morrido ({fq[0]}) quando nasceu {p['nome']} ({n[0]})")
    return avisos


def alcance(pessoas, raiz, sem=None):
    """Todos os antepassados a que se chega a partir da raiz, sem passar por `sem`."""
    vistos, fila = set(), [raiz]
    while fila:
        i = fila.pop()
        if i in vistos or i == sem:
            continue
        vistos.add(i)
        fila += [pessoas[i][lado] for lado in ("pai", "mae") if pessoas[i].get(lado)]
    return vistos


def elos(pessoas, raiz):
    """Quem tem outro caminho até à raiz (primos que casaram) não conta como perdido."""
    todos = alcance(pessoas, raiz)
    r = [(len(todos - alcance(pessoas, raiz, i)) - 1, i) for i in todos
         if i != raiz and pessoas[i]["nivel"] in FRACOS]
    return sorted(r, key=lambda x: (-x[0], pessoas[x[1]]["nome"]))


def amostra(d, n, pasta, semente):
    """O pedido não leva nomes: quem relê não pode saber o que se espera."""
    candidatos = [r for r in d.get("registos", [])
                  if r.get("url") or d["livros"][r["livro"]].get("url")]
    escolha = random.Random(semente).sample(candidatos, min(n, len(candidatos)))
    pedido, chave = [], []
    for k, r in enumerate(escolha, 1):
        livro = d["livros"][r["livro"]]
        pedido.append({"n": k, "livro": livro["titulo"], "ref": r["ref"],
                       "url": r.get("url") or livro["url"]})
        chave.append({"n": k, "titulo": r["titulo"], "transcricao": r.get("transcricao"), "pessoas": [
            {"nome": p["nome"], **{c: p[c] for c in ("n", "f") if p.get(c)},
             **{l: d["pessoas"][p[l]]["nome"] for l in ("pai", "mae") if p.get(l)}}
            for p in (d["pessoas"][i] for i in r.get("pessoas", []))]})
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, x in (("pedido.json", pedido), ("chave.json", chave)):
        (pasta / nome).write_text(json.dumps(x, ensure_ascii=False, indent=2), encoding="utf-8")
    return len(escolha)


def main():
    a = argparse.ArgumentParser(description="Verifica a árvore e diz o que provar primeiro.")
    a.add_argument("familia")
    a.add_argument("--amostra", type=int, metavar="N", help="sorteia N documentos para reler às cegas")
    a.add_argument("--pasta", default="releitura", help="onde ficam pedido.json e chave.json")
    a.add_argument("--semente", type=int, help="para repetir o mesmo sorteio")
    o = a.parse_args()
    if o.amostra is not None and o.amostra < 1:
        a.error("--amostra tem de ser 1 ou mais")
    d = carregar(o.familia)
    P = d["pessoas"]

    avisos = datas(P)
    print(f"Datas a rever: {len(avisos)}")
    for x in avisos:
        print("  -", x)

    fracos = elos(P, d["raiz"])
    print(f"\nElos fracos, o que provar primeiro: {len(fracos)}")
    for n, i in fracos:
        atras = "ninguém atrás" if n == 0 else f"{n} antepassado{'s' if n > 1 else ''} atrás"
        print(f"  - {P[i]['nome']} ({'provável' if P[i]['nivel'] == 'provavel' else 'hipótese'}): {atras}")

    if o.amostra:
        n = amostra(d, o.amostra, Path(o.pasta), o.semente)
        print(f"\n{n} documento(s) para reler em {o.pasta}/pedido.json. Não mostre chave.json a quem relê.")


if __name__ == "__main__":
    main()
