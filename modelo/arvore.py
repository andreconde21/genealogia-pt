#!/usr/bin/env python3
"""Gera uma página única com a árvore, as fichas das pessoas, os documentos e as histórias.

    python3 arvore.py familia-exemplo.json site/index.html

Só precisa do Python 3 (biblioteca padrão). A página final é um ficheiro HTML
sozinho: abre-se com duplo clique, põe-se num servidor, envia-se por email.
"""
import json
import re
import html
import sys
import unicodedata
from pathlib import Path

e = html.escape

NIVEIS = {
    "documentado": ("lido nos livros da paróquia", "solid"),
    "contado": ("contado pela família", "solid"),
    "provavel": ("provável, falta um documento", "dashed"),
    "hipotese": ("hipótese, pode estar errada", "dotted"),
}


def carregar(caminho):
    with open(caminho, encoding="utf-8") as f:
        d = json.load(f)
    for pid, p in d["pessoas"].items():
        p["id"] = pid
        p.setdefault("nivel", "documentado")
        if p["nivel"] not in NIVEIS:
            raise SystemExit(f"{pid}: nível desconhecido «{p['nivel']}»")
        for lado in ("pai", "mae"):
            if p.get(lado) and p[lado] not in d["pessoas"]:
                raise SystemExit(f"{pid}: {lado} «{p[lado]}» não existe")
    if d["raiz"] not in d["pessoas"]:
        raise SystemExit(f"raiz «{d['raiz']}» não existe")
    for i, r in enumerate(d.get("registos", [])):
        for campo in ("titulo", "livro", "ref"):
            if campo not in r:
                raise SystemExit(f"registo n.º {i + 1}: falta «{campo}»")
        if r["livro"] not in d.get("livros", {}):
            raise SystemExit(f"registo «{r['titulo']}»: livro «{r['livro']}» não existe")
        for pid in r.get("pessoas", []):
            if pid not in d["pessoas"]:
                raise SystemExit(f"registo «{r['titulo']}»: pessoa «{pid}» não existe")
    for k, livro in d.get("livros", {}).items():
        if "titulo" not in livro:
            raise SystemExit(f"livro «{k}»: falta «titulo»")
    for i, h in enumerate(d.get("historias", [])):
        for campo in ("titulo", "texto"):
            if campo not in h:
                raise SystemExit(f"história n.º {i + 1}: falta «{campo}»")
        for pid in h.get("pessoas", []):
            if pid not in d["pessoas"]:
                raise SystemExit(f"história «{h['titulo']}»: pessoa «{pid}» não existe")
    ciclo(d)
    return d


def ciclo(d):
    """Um erro de escrita pode pôr alguém como seu próprio antepassado."""
    for inicio in d["pessoas"]:
        visto, atual = set(), [inicio]
        while atual:
            seguinte = []
            for pid in atual:
                if pid in visto:
                    raise SystemExit(
                        f"«{pid}» é antepassado de si próprio: veja os campos pai/mae"
                    )
                visto.add(pid)
                p = d["pessoas"][pid]
                seguinte += [x for x in (p.get("pai"), p.get("mae")) if x]
            atual = seguinte


def geracoes(d):
    """Lista de gerações a partir da raiz: [[raiz], [pai, mãe], [4 avós], ...]."""
    filas, atual = [], [d["raiz"]]
    while atual:
        filas.append(atual)
        seguinte = []
        for pid in atual:
            p = d["pessoas"][pid]
            seguinte += [x for x in (p.get("pai"), p.get("mae")) if x]
        atual = seguinte
    return filas


def datas(p):
    partes = []
    if p.get("n"):
        partes.append("n. " + p["n"])
    if p.get("f"):
        partes.append("f. " + p["f"])
    return " · ".join(partes)


def ids(prefixo, titulos):
    """Um identificador legível e único por título, para as ligações de partilha."""
    vistos, saida = set(), []
    for t in titulos:
        limpo = unicodedata.normalize("NFD", t).encode("ascii", "ignore").decode().lower()
        base = prefixo + (re.sub(r"[^a-z0-9]+", "-", limpo).strip("-") or "item")
        i, n = base, 2
        while i in vistos:
            i, n = f"{base}-{n}", n + 1
        vistos.add(i)
        saida.append(i)
    return saida


def partilhar(alvo):
    return (
        f'<button type="button" class="lk" data-lk="{e(alvo)}" '
        'title="Copiar a ligação" aria-label="Copiar a ligação">'
        '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round">'
        '<path d="M10 13a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/>'
        '<path d="M14 11a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/></svg></button>'
    )


def quem(d, pids):
    """Os nomes das pessoas de um documento ou de uma história, para carregar neles."""
    if not pids:
        return ""
    return '<div class="quem">' + " · ".join(
        f'<a href="#p-{e(x)}" data-ir="{e(x)}">{e(d["pessoas"][x]["nome"])}</a>' for x in pids
    ) + "</div>"


def cartao(d, pid):
    p = d["pessoas"][pid]
    return (
        f'<button type="button" class="pessoa n-{p["nivel"]}" data-p="{e(pid)}">'
        f'<b>{e(p["nome"])}</b><small>{e(datas(p))}</small></button>'
    )


def ficha(d, pid, registos, historias):
    p = d["pessoas"][pid]
    linhas = []
    if datas(p):
        linhas.append(f"<p class=\"d\">{e(datas(p))}</p>")
    rotulo = NIVEIS[p["nivel"]][0]
    linhas.append(f'<p class="nivel n-{p["nivel"]}">{e(rotulo)}</p>')
    pai, mae = p.get("pai"), p.get("mae")
    if pai or mae:
        rotulo = "Pais" if (pai and mae) else ("Pai" if pai else "Mãe")
        ligacoes = " e ".join(
            f'<a href="#p-{e(x)}" data-ir="{e(x)}">{e(d["pessoas"][x]["nome"])}</a>'
            for x in (pai, mae) if x
        )
        linhas.append(f"<p><b>{rotulo}:</b> {ligacoes}</p>")
    if p.get("nota"):
        linhas.append(f"<p>{e(p['nota'])}</p>")

    meus = [(i, r) for i, r in enumerate(registos) if pid in r.get("pessoas", [])]
    if meus:
        linhas.append("<h4>Documentos</h4><ul class=\"docs\">")
        for i, r in meus:
            livro = d["livros"][r["livro"]]
            alvo = r.get("url") or livro.get("url", "")
            ligacao = (
                f'<a href="{e(alvo)}" target="_blank" rel="noopener">{e(livro["titulo"])}</a>'
                if alvo else e(livro["titulo"])
            )
            ler = ""
            if r.get("transcricao", {}).get("texto"):
                ler = f' <button type="button" class="ler" data-r="{i}">Ler o texto</button>'
            linhas.append(
                f'<li><b>{e(r["titulo"])}</b><br><small>{ligacao}, {e(r["ref"])}</small>{ler}</li>'
            )
        linhas.append("</ul>")

    minhas = [h for h in historias if pid in h.get("pessoas", [])]
    if minhas:
        linhas.append("<h4>Histórias</h4>")
        for h in minhas:
            linhas.append(f'<p><b>{e(h["titulo"])}</b><br>{e(h["texto"])}</p>')
    return f'<h3>{e(p["nome"])}{partilhar("p-" + pid)}</h3>' + "".join(linhas)


def transcricao(r):
    t = r.get("transcricao") or {}
    if not t.get("texto"):
        return ""
    def paragrafos(s):
        return "".join(
            f"<p>{e(x.strip())}</p>".replace("[?]", "<i>[?]</i>").replace("[...]", "<i>[...]</i>")
            for x in s.split("\n") if x.strip()
        )
    partes = [f'<h3>{e(r["titulo"])}</h3>']
    if t.get("resumo"):
        partes.append(f"<h4>Em poucas palavras</h4><p>{e(t['resumo'])}</p>")
    partes.append("<h4>O que está escrito</h4>" + paragrafos(t["texto"]))
    if t.get("margem"):
        partes.append("<h4>À margem</h4>" + paragrafos(t["margem"]))
    if t.get("aviso"):
        partes.append(f"<h4>O que não bate certo</h4><p>{e(t['aviso'])}</p>")
    duvida = {
        "baixa": "A letra é difícil e esta leitura tem muitas dúvidas. ",
        "média": "Há partes desta leitura com dúvidas. ",
    }.get(t.get("seguro"), "")
    partes.append(
        f'<p class="nt">{duvida}Palavras do livro, com a ortografia de hoje. '
        "[?] é uma palavra duvidosa e [...] uma que não se consegue ler.</p>"
    )
    return "".join(partes)


CSS = """
:root{--ink:#23201c;--mut:#6d665d;--linha:#ddd6cc;--fundo:#faf7f2;--azul:#2f5d8a;--papel:#fff}
*{box-sizing:border-box}
body{margin:0;background:var(--fundo);color:var(--ink);font:16px/1.55 Georgia,'Iowan Old Style',serif}
header{padding:28px 20px 10px;max-width:1330px;margin:0 auto}
h1{margin:0 0 4px;font-size:1.7rem;letter-spacing:-.01em}
header p{margin:0;color:var(--mut);font-size:.95rem}
main{max-width:1330px;margin:0 auto;padding:16px 20px 60px}
h2{font-size:1.15rem;margin:34px 0 12px;padding-bottom:6px;border-bottom:1px solid var(--linha)}
.arvore{display:flex;gap:26px;overflow-x:auto;padding-bottom:10px}
.ger{display:flex;flex-direction:column;justify-content:center;gap:10px;min-width:190px}
.ger h3{margin:0 0 2px;font:600 .72rem/1.5 system-ui,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--mut)}
.pessoa{display:block;width:100%;text-align:left;cursor:pointer;background:var(--papel);
  border:1px solid var(--linha);border-left-width:4px;border-radius:7px;padding:9px 11px;font:inherit;color:inherit}
.pessoa:hover{border-color:var(--azul)}
.pessoa b{display:block;font-size:.93rem}
.pessoa small{color:var(--mut);font-size:.78rem}
.n-documentado{border-left-color:#4a7c59}
.n-contado{border-left-color:#8a7a2f}
.n-provavel{border-left-color:#b07d3a;border-left-style:dashed}
.n-hipotese{border-left-color:#9a5b5b;border-left-style:dotted}
.legenda{display:flex;flex-wrap:wrap;gap:14px;margin:14px 0 0;font-size:.82rem;color:var(--mut);list-style:none;padding:0}
.legenda li::before{content:'';display:inline-block;width:16px;border-top:3px solid;margin-right:7px;vertical-align:middle}
.legenda .l-documentado::before{border-color:#4a7c59}
.legenda .l-contado::before{border-color:#8a7a2f}
.legenda .l-provavel::before{border-color:#b07d3a;border-top-style:dashed}
.legenda .l-hipotese::before{border-color:#9a5b5b;border-top-style:dotted}
.lista{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.lista>li{background:var(--papel);border:1px solid var(--linha);border-radius:7px;padding:12px 14px}
.lista small{color:var(--mut)}
dialog{border:0;border-radius:11px;padding:0;max-width:620px;width:calc(100% - 32px);box-shadow:0 18px 50px rgba(0,0,0,.22)}
dialog::backdrop{background:rgba(35,32,28,.45)}
.corpo{padding:22px 24px 26px;max-height:78vh;overflow:auto}
dialog h3{margin:0 0 10px;font-size:1.25rem}
dialog h4{margin:18px 0 6px;font-size:.95rem;color:var(--mut)}
dialog p{margin:0 0 10px}
dialog .d{color:var(--mut)}
.nivel{font-size:.85rem;color:var(--mut);border-left:3px solid;padding-left:9px}
.docs{list-style:none;padding:0;margin:0;display:grid;gap:9px}
.docs li{border-top:1px solid var(--linha);padding-top:9px}
.ler,.fechar{border:0;background:none;color:var(--azul);font:inherit;font-size:.86rem;
  text-decoration:underline;text-underline-offset:3px;cursor:pointer;padding:0}
.fechar{position:absolute;top:14px;right:18px;text-decoration:none;font-size:1.5rem;line-height:1;color:var(--mut)}
dialog a{color:var(--azul)}
.nt{margin-top:16px;padding-top:11px;border-top:1px solid var(--linha);font-size:.84rem;color:var(--mut)}
.nt i,dialog i{color:var(--mut);font-style:normal}
footer{max-width:1330px;margin:0 auto;padding:0 20px 50px;color:var(--mut);font-size:.84rem}
.lk{border:0;background:none;color:var(--mut);cursor:pointer;padding:3px 6px;margin-left:5px;border-radius:6px;vertical-align:-3px}
.lk:hover,.lk:focus-visible{color:var(--azul);background:#edf1f5}
.quem{margin-top:7px;font-size:.86rem}.quem a{color:var(--azul)}
.alvo{animation:alvo 2.6s ease-out}@keyframes alvo{0%,55%{box-shadow:0 0 0 4px #c9d8e6}100%{box-shadow:none}}
.aviso{position:fixed;left:50%;bottom:26px;transform:translateX(-50%);background:var(--ink);color:#fff;
  padding:8px 16px;border-radius:99px;font-size:.88rem;opacity:0;pointer-events:none;transition:opacity .18s}
.aviso.on{opacity:1}
@media(max-width:700px){.ger{min-width:165px}}
@media print{.lk,.ler,.aviso{display:none}}
"""

JS = """
const D=document,$=s=>D.querySelector(s),cx=$('#caixa'),corpo=$('#corpo');
const FICHAS=JSON.parse($('#fichas').textContent),TRS=JSON.parse($('#trs').textContent);
function abrir(h){corpo.innerHTML=h;corpo.scrollTop=0;if(!cx.open)cx.showModal()}
const av=$('.aviso');let tempo;
function dizer(m){(cx.open?cx:D.body).append(av);av.textContent=m;av.classList.add('on');
  clearTimeout(tempo);tempo=setTimeout(()=>av.classList.remove('on'),2200)}
async function copiar(id){
  try{await navigator.clipboard.writeText(location.href.split('#')[0]+'#'+id);dizer('Ligação copiada')}
  catch(x){history.replaceState(null,'','#'+id);dizer('A ligação está na barra de endereço')}
}
function seguir(){
  let h;try{h=decodeURIComponent(location.hash.slice(1))}catch(x){return}
  if(h.startsWith('p-')&&Object.hasOwn(FICHAS,h.slice(2))){abrir(FICHAS[h.slice(2)]);return}
  const el=/^[dh]-/.test(h)&&D.getElementById(h);if(!el)return;
  if(cx.open)cx.close();el.scrollIntoView({block:'center'});
  el.classList.add('alvo');setTimeout(()=>el.classList.remove('alvo'),2600)
}
addEventListener('hashchange',seguir);seguir();
D.addEventListener('click',ev=>{
  const lk=ev.target.closest('.lk');if(lk){copiar(lk.dataset.lk);return}
  const p=ev.target.closest('[data-p]'),ir=ev.target.closest('[data-ir]'),
        ler=ev.target.closest('.ler'),fe=ev.target.closest('.fechar');
  if(fe){cx.close();return}
  if(ler){abrir(TRS[ler.dataset.r]);return}
  if(ir){ev.preventDefault();abrir(FICHAS[ir.dataset.ir]);return}
  if(p){abrir(FICHAS[p.dataset.p])}
});
"""


def gerar(d):
    registos = d.get("registos", [])
    historias = d.get("historias", [])
    filas = geracoes(d)
    nomes = ["Você", "Pais", "Avós", "Bisavós", "Trisavós", "Tetravós"]

    colunas = []
    for i, fila in enumerate(filas):
        titulo = nomes[i] if i < len(nomes) else f"{i + 1}.ª geração"
        cartoes = "".join(cartao(d, pid) for pid in fila)
        colunas.append(f"<div class=\"ger\"><h3>{e(titulo)}</h3>{cartoes}</div>")

    usados = sorted({p["nivel"] for p in d["pessoas"].values()}, key=list(NIVEIS).index)
    legenda = "".join(f'<li class="l-{n}">{e(NIVEIS[n][0])}</li>' for n in usados)

    ids_docs = ids("d-", [r["titulo"] for r in registos])
    ids_hist = ids("h-", [h["titulo"] for h in historias])

    docs = "".join(
        f'<li id="{ids_docs[i]}"><b>{e(r["titulo"])}</b>{partilhar(ids_docs[i])}<br><small>'
        + (
            f'<a href="{e(r.get("url") or d["livros"][r["livro"]].get("url",""))}" target="_blank" rel="noopener">'
            f'{e(d["livros"][r["livro"]]["titulo"])}</a>'
            if (r.get("url") or d["livros"][r["livro"]].get("url"))
            else e(d["livros"][r["livro"]]["titulo"])
        )
        + f', {e(r["ref"])}</small>'
        + (f' <button type="button" class="ler" data-r="{i}">Ler o texto</button>'
           if (r.get("transcricao") or {}).get("texto") else "")
        + quem(d, r.get("pessoas", []))
        + "</li>"
        for i, r in enumerate(registos)
    )

    hist = "".join(
        f'<li id="{ids_hist[i]}"><b>{e(h["titulo"])}</b>{partilhar(ids_hist[i])}<br>'
        f'{e(h["texto"])}{quem(d, h.get("pessoas", []))}</li>'
        for i, h in enumerate(historias)
    )

    fichas = {pid: ficha(d, pid, registos, historias) for pid in d["pessoas"]}
    trs = {str(i): transcricao(r) for i, r in enumerate(registos) if transcricao(r)}
    dump = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="pt-PT">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(d['titulo'])}</title>
<style>{CSS}</style>
<header>
<h1>{e(d['titulo'])}</h1>
{f"<p>{e(d['subtitulo'])}</p>" if d.get('subtitulo') else ''}
</header>
<main>
<h2>A árvore</h2>
<div class="arvore">{''.join(colunas)}</div>
<ul class="legenda">{legenda}</ul>
{'<h2>Documentos</h2><ul class="lista">' + docs + '</ul>' if docs else ''}
{'<h2>Histórias</h2><ul class="lista">' + hist + '</ul>' if hist else ''}
</main>
<footer>Feito com o modelo de <b>genealogia-pt</b>. O traço à esquerda de cada nome
diz se vem de um documento, de quem o contou, ou se ainda é um palpite.</footer>
<div class="aviso" role="status"></div>
<dialog id="caixa"><button class="fechar" aria-label="Fechar">&times;</button>
<div class="corpo" id="corpo"></div></dialog>
<script type="application/json" id="fichas">{dump(fichas)}</script>
<script type="application/json" id="trs">{dump(trs)}</script>
<script>{JS}</script>
</html>
"""


def main():
    if len(sys.argv) != 3:
        raise SystemExit("uso: python3 arvore.py familia.json site/index.html")
    d = carregar(sys.argv[1])
    destino = Path(sys.argv[2])
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(gerar(d), encoding="utf-8")
    print(
        f"{destino}: {len(d['pessoas'])} pessoas, "
        f"{len(d.get('registos', []))} documentos, {len(d.get('historias', []))} histórias"
    )


if __name__ == "__main__":
    main()
