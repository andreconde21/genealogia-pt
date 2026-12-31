# Contribuir

PRs são bem-vindos — é para isso que isto está aberto. Há três maneiras de ajudar, por
ordem de utilidade.

## 1. Transcrições

A mais valiosa. Cada assento que transcrever é um assento que mais ninguém tem de
voltar a decifrar.

### Regras

- **Só o que leu.** Tem de ter tido a imagem à frente. Não se copia de outro site, não
  se transcreve a partir de um índice, não se reconstrói de memória.
- **A referência tem de abrir.** `docId` do arquivo, número da imagem, `url`. Quem
  revir o PR vai lá verificar — é assim que isto se mantém de confiança.
- **Assinale a dúvida.** `[?]` palavra duvidosa, `[...]` ilegível,
  `[continua noutra página]` quando o assento é cortado. O campo `seguro` é
  `alta`, `média` ou `baixa`, e deve ser honesto.
- **Não complete a fórmula.** Os assentos repetem-se, e é tentador — para si e muito
  mais para um modelo de IA — escrever o que *costuma* lá estar. Se não se lê, não se
  escreve.
- **O assento tem de ser de 1910 ou antes.** É a data do assento que conta. As notas à
  margem transcrevem-se como estão, mesmo que sejam do século XX: fazem parte da
  mesma página pública.
- **Nada de processos judiciais nominais.** Queixas, crimes e processos de polícia
  ficam de fora, mesmo antigos: nomeiam gente cujos netos estão vivos, e um processo
  não é um registo de vida.
- **Nada do registo civil.** Certidões e livros das conservatórias não entram.

### Com ajuda de IA

É perfeitamente aceitável, e tudo o que aqui está já foi feito assim — mas seja honesto
sobre isso nos campos do assento:

- `ia`: `"sim"` se um modelo leu a imagem, `"nao"` se leu tudo com os seus olhos;
- `conferido`: `"nenhum"`, `"amostra"` ou `"completo"`, conforme o que **um humano**
  verificou contra o original. Comece por `"nenhum"`: é o valor honesto, e é o que está
  em todos os assentos deste repositório.

Mais:

- **faça duas leituras independentes**, a segunda sem ver a primeira, e resolva as
  diferenças na imagem. Numa só passagem, a IA errou em 90 de 102 registos antigos
  ([como fazer](prompts/3-transcrever.md));
- **confira uma amostra à mão** antes de submeter, sobretudo os assentos marcados como
  `baixa`;
- **se não conferiu, diga-o no PR.** Mais vale uma transcrição assumidamente não
  conferida do que uma que finge estar.

O prompt que uso está em [`prompts/3-transcrever.md`](prompts/3-transcrever.md).

### Formato

Um ficheiro por livro do arquivo, em
`transcricoes/<distrito>/<freguesia>/<tipo>-<docId curto>.json`.
Esquema e exemplo em [`transcricoes/README.md`](transcricoes/README.md).

Se o livro já existir, acrescente ao array `assentos` em vez de criar ficheiro novo.

### Verificar antes de submeter

```bash
python3 - <<'EOF'
import json, glob, re
anos = re.compile(r"\b(19(1[1-9]|[2-9]\d)|20\d\d)\b")
for f in sorted(glob.glob("transcricoes/*/*/*.json")):
    d = json.load(open(f))
    assert d["livro"]["docId"] and d["livro"]["docId"] in d["livro"]["url"], f
    for a in d["assentos"]:
        assert a["texto"] and a["por"], (f, a.get("ano"))
        assert a["seguro"] in ("alta", "média", "baixa"), (f, a.get("ano"))
        assert all(p in a["texto"] for p in a["pessoas"]), ("nome que não está no texto", f, a["ano"], a["pessoas"])
        assert a["ia"] in ("sim", "nao"), (f, a.get("ano"))
        assert a["conferido"] in ("nenhum", "amostra", "completo"), (f, a.get("ano"))
        assert a["ano"] and a["ano"] <= 1910, ("assento posterior a 1910", f, a["ano"])
        # as notas à margem podem ser do século XX; o texto do assento não
        m = anos.search(a["texto"])
        assert not m, ("ano do século XX no texto do assento", f, a["ano"], m.group())
print("ok")
EOF
```

## 2. Correções

Se encontrar um erro numa transcrição — minha ou de outra pessoa — abra um PR a
corrigir **e diga porquê**: que palavra, o que lê em vez disso, e porque acha que é
isso. Não é preciso ser delicado. Era para isto que a coisa estava aberta.

Mantenha o `por` de quem transcreveu primeiro e acrescente-se a si.

## 3. Método, prompts e modelo

Melhorias aos textos e ao gerador também são bem-vindas:

- um prompt que lhe deu melhor resultado do que o que está aqui — diga em que é que
  mudou e o que melhorou;
- uma fonte que falta em [`metodo/fontes.md`](metodo/fontes.md), sobretudo arquivos
  distritais e municipais que eu não conheça;
- uma correção factual sobre arquivos, prazos ou acessos — com a ligação que o
  comprove;
- funcionalidades no `modelo/arvore.py`, desde que continue **sem dependências** e a
  gerar um único ficheiro HTML. Esse é o ponto dele.

Se quiser acrescentar uma peça grande ao gerador, abra primeiro um *issue* a dizer o
que pensou, para não gastar trabalho à toa.

## O que não entra

- **Dados de pessoas vivas** que não venham do próprio documento. Não se acrescenta o
  que se sabe de família; transcreve-se o que está na página.
- **Árvores de família.** Isto não é um sítio para publicar a sua genealogia; é para
  partilhar o texto dos documentos públicos. A sua árvore é sua.
- **Imagens dos arquivos.** As condições de uso são de cada arquivo. Partilhe a
  ligação, não o ficheiro.
- **Transcrições feitas sem a imagem.** Quem lê, pessoa ou modelo, tem de ler a página,
  não adivinhar pelo índice ou por outro assento parecido.

## Língua

Em português de Portugal, porque os documentos estão. Se não for a sua língua, escreva
como souber — ajuda-se depois.
