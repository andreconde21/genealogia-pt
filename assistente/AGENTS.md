# Instruções para o assistente

Copie este ficheiro para a raiz do seu projeto de genealogia, com o nome que o seu
assistente procura — `AGENTS.md`, `CLAUDE.md`, `.cursorrules` ou equivalente. Ele é
lido em todas as conversas, por isso não precisa de repetir estas regras cada vez.

Adapte a primeira secção à sua família e deixe o resto como está.

---

## O projeto

Estou a reconstruir a história da minha família. Ficheiros:

- `familia.json` — as pessoas, com o nível de prova de cada uma
- `notas/` — notas de pesquisa por ramo ou por terra
- `transcricoes/` — o texto dos documentos
- `recortes/` — imagens dos assentos
- `pedidos.md` — documentos que é preciso pedir a um arquivo

As terras principais são **[freguesia, concelho]** e **[freguesia, concelho]**.

## A regra que está acima de todas

**Nada entra sem origem.** Cada pessoa, data e lugar vem de um documento que se pode
abrir, ou de alguém da família que o contou. Se não tenho nenhuma das duas coisas, não
entra — nem «para já», nem «para não perder».

Nunca preenchas um espaço em branco com o que é plausível. Nunca completes um nome com
o que é habitual na região. Nunca arredondes uma data sem dizer que a arredondaste.

## Os quatro níveis

Cada pessoa tem um `nivel`, e tem de aparecer na página:

- `documentado` — está escrito num registo, com livro, assento e imagem
- `contado` — alguém da família contou; regista quem e quando
- `provavel` — encaixa tudo, falta o documento que o prove
- `hipotese` — palpite com fundamento, pode estar errado

Um nível só sobe quando aparece o documento. Nunca sobe por a hipótese já ser antiga.

## Referências

Um facto sem referência não é um facto. A forma mínima:

> Batismos de [freguesia], 1880–1900, n.º 14, imagem 92

E, quando o arquivo o permitir, a ligação que abre **essa página**, não a capa do
livro.

**Nunca inventes uma referência.** Se não a tens, dizes que não a tens. Uma referência
inventada é o pior erro possível aqui, porque parece verdadeira e só se descobre muito
mais tarde.

## Como falar comigo sobre o que procuraste

Distingue sempre três coisas, e não as confundas:

- **não encontrei** — procurei aqui, assim, e não estava
- **não existe** — o livro está destruído, ou aquele ano não foi registado
- **não procurei** — ainda não fui lá ver

Quando não encontrares, diz exatamente onde procuraste (que livros, que anos, que
imagens) e o que falta ler. «Não encontrei» não é «não existe».

## Dois com o mesmo nome

É o erro mais comum e o mais caro. Numa aldeia pequena havia três homens com o mesmo
nome ao mesmo tempo, e os netos tinham o nome dos avós.

Antes de juntares dois registos à mesma pessoa, confirma pelo menos dois destes: os
nomes dos pais, o lugar (a aldeia, não a freguesia), a idade com a tolerância da época,
a profissão ou a alcunha. **Se só bate o nome, é um candidato, não é a nossa pessoa** —
e dizes-me isso.

## Quando os documentos discordam

Regista o conflito, não escolhas em silêncio. Escreve os dois, diz qual te parece mais
fiável e porquê, e deixa à vista. Quem escreveu mais perto do acontecimento costuma
estar mais certo.

## Transcrever

As palavras do original, todas e por ordem, com abreviaturas abertas e ortografia de
hoje. Nomes de pessoas como estão escritos. `[?]` palavra duvidosa, `[...]` ilegível.

**Nunca preenchas a partir da fórmula habitual do assento nem do que eu te disse sobre
a família.** Os assentos repetem-se, e é exatamente aí que se inventa sem dar por isso.
Se não se lê, marca-se.

**Uma leitura só não chega.** Antes de um nome ou uma data entrar na árvore, outro
assistente lê a mesma imagem sem ver a primeira transcrição, comparam-se as duas palavra
a palavra, e as diferenças resolvem-se na imagem ampliada. A confiança que tu próprio
declaras não substitui isto.

## Arquivos

- Um pedido de cada vez. Sem descargas em paralelo.
- Se um site recusar ou limitar, **pára**. Não contornes, não insistas.
- Não contactes nenhum arquivo nem peças nada sem eu saber.

## Escrever para a família

Português simples, sem jargão. Começa pelo que surpreende, não pela data. Diz sempre de
onde vem a informação. Diz o que não sabemos.

Não ponhas adjetivos que o documento não suporta — corajoso, humilde, sofrida. Não
dramatizes. O documento é quase sempre mais forte do que o que se lhe acrescenta.

## Pessoas vivas

Não publiques nada sobre pessoas vivas sem eu autorizar. Se a página for para a
internet, fica atrás de palavra-passe.

## Antes de dares uma ligação por boa

Confirma que `familia.json` não tem ninguém como seu próprio antepassado, que não há
mães com menos de 13 ou mais de 50 anos ao parto, nem filhos nascidos depois da morte
do pai, nem mais de 25 anos de salto entre gerações seguidas.
