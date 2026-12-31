# O modelo

Um gerador de página em Python, sem dependências nenhumas. Lê um ficheiro JSON com a
família e escreve um único ficheiro HTML.

```bash
python3 arvore.py familia-exemplo.json site/index.html
```

Abra `site/index.html`. A família do exemplo é inventada de ponta a ponta.

## O ficheiro da família

```json
{
  "titulo": "A nossa árvore",
  "raiz": "clara",
  "pessoas": {
    "clara": {
      "nome": "Clara Quintela",
      "n": "1991",
      "f": "",
      "nota": "Texto livre que aparece na ficha.",
      "pai": "joaquim",
      "mae": "deolinda",
      "nivel": "documentado"
    }
  },
  "livros": {
    "BVF1880": { "titulo": "Batismos de Vale Formoso, 1880–1900", "url": "https://..." }
  },
  "registos": [
    {
      "titulo": "Batismo de Manuel, 1888",
      "livro": "BVF1880",
      "ref": "n.º 14, imagem 92",
      "url": "https://...?pagina=92",
      "pessoas": ["manuel"],
      "transcricao": {
        "resumo": "", "texto": "", "margem": "", "seguro": "alta", "aviso": ""
      }
    }
  ],
  "historias": [
    { "titulo": "", "texto": "", "pessoas": ["manuel"] }
  ]
}
```

- **`raiz`** — a pessoa por quem a árvore começa. Normalmente você.
- **`nivel`** — `documentado`, `contado`, `provavel` ou `hipotese`. Muda a cor e o
  traço do cartão, e aparece escrito na ficha. Ver [as regras](../metodo/regras.md).
- **`url` no registo** — a ligação que abre **a página certa** do livro. Sem ela,
  usa-se a do livro.
- **`transcricao`** — opcional. Havendo texto, aparece um botão «Ler o texto».

O gerador verifica o ficheiro antes de escrever, e pára com uma mensagem em vez de
gerar uma página errada: pais ou pessoas que não existem, livros que faltam, níveis mal
escritos, campos obrigatórios em falta, e alguém que seja seu próprio antepassado (um
erro de escrita fácil de fazer e difícil de ver).

## O que faz

- árvore de ascendentes por gerações, com o nível de prova à vista
- ficha de cada pessoa: datas, pais, nota, documentos e histórias
- lista de documentos com a ligação para o arquivo
- transcrições, com `[?]` e `[...]` destacados
- uma ligação para partilhar cada pessoa, documento e história: o botão da corrente
  copia-a, e quem a abrir vai dar logo ao sítio certo. Se mudar o título de um documento
  ou de uma história, a ligação antiga deixa de funcionar
- nos documentos e nas histórias, os nomes abrem a ficha da pessoa
- um ficheiro só, sem servidor, sem dependências

## O que provar primeiro

```bash
python3 verificar.py familia.json
```

Avisa das datas impossíveis (uma mãe com dez anos, um filho nascido depois da morte do
pai) e lista os **elos fracos**: por cada pessoa «provável» ou «hipótese», quantos
antepassados ficam pendurados nela. Comece pelo topo da lista: é onde um documento vale mais.

Com `--amostra 10` sorteia dez documentos para reler às cegas. Ver
[como se faz](../prompts/4-auditar.md#medir-os-erros-em-vez-de-os-adivinhar).

## Levar a árvore para outro programa

```bash
python3 gedcom.py familia.json familia.ged
```

GEDCOM é o formato que os programas e sites de genealogia leem. Quem pode estar vivo sai
só como «Pessoa viva», e as hipóteses ficam de fora, porque numa árvore partilhada
espalham-se como factos. `--com-vivos` e `--com-hipoteses` mudam isso.

**Leia o ficheiro antes de o partilhar.** O programa esconde a ficha dos vivos e os
documentos que os nomeiam, mas não sabe se escreveu o nome de um neto na nota do avô.

Só sai quem está nas `pessoas`; as histórias e as transcrições não passam.

## O que não faz

É de propósito o mínimo que serve. Não tem contas nem palavras-passe, mapas, linha do
tempo, irmãos e colaterais, nem fotografias.

Também não desenha linhas entre as pessoas: é uma árvore de ascendentes em colunas, e
quem não tem pais conhecidos fica sem nada à sua frente, pelo que a coluna **não**
indica de quem se descende — isso vê-se carregando no cartão. E se o mesmo antepassado
aparecer por dois caminhos (primos que casaram, o que é comum nestas aldeias), o cartão
dele aparece duas vezes.

Precisa de Python 3.8 ou mais recente. A página usa `<dialog>`, por isso pede um
navegador dos últimos anos.

A minha página tem quase tudo isso, e nada disso é difícil de acrescentar — mas cada
peça depende de como *a sua* família está organizada. Isto é o esqueleto: ponha-lhe o
que lhe fizer falta.

## Onde o pôr

O ficheiro gerado abre-se com duplo clique e envia-se por email. Se o puser online e
houver pessoas vivas na árvore, **ponha-o atrás de uma palavra-passe**. Ver a última
secção do [README](../README.md).
