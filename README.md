# genealogia-pt

Um método para reconstruir a história da sua família portuguesa com a ajuda de um
assistente de IA — sem inventar nada.

Os registos paroquiais portugueses estão quase todos digitalizados e são gratuitos.
O que falta à maior parte das pessoas não é o acesso: é saber por onde começar, como
ler letra do século XVII, e como não encher a árvore de palpites que daqui a dez anos
já ninguém distingue dos factos.

Este repositório tem o que uso para isso: **as regras**, **os prompts** e **um modelo
de página** que funciona.

Não tem a minha árvore: essa é privada, e a sua também deve ser. Tem **documentos já
transcritos** de várias partes do país: [446 registos](transcricoes/) de 105 livros, em
36 freguesias de 17 distritos, para que a próxima pessoa que abrir aquelas páginas não
tenha de as decifrar outra vez. É a parte que mais vale a pena crescer, e os
[PRs](CONTRIBUTING.md) são bem-vindos.

> **Em português.** Os prompts estão em português de Portugal porque os documentos
> estão. Um modelo de IA lê melhor «assento», «jornaleiro» ou «filha natural» quando
> a conversa toda está na mesma língua dos livros.

![A árvore, as fichas e as transcrições](imagens/arvore.png)

---

> **As transcrições deste repositório foram feitas por IA e não estão conferidas por
> ninguém.** Use-as para encontrar e para poupar a primeira leitura; confirme sempre na
> imagem do arquivo antes de dar um facto por bom. Nada aqui é garantido —
> [veja porquê](transcricoes/README.md).

## O que está aqui

| Pasta | O que é |
|---|---|
| [`metodo/`](metodo/) | [As regras](metodo/regras.md) que impedem a árvore de se encher de invenções, [onde estão os documentos](metodo/fontes.md) e [como perguntar à família](metodo/perguntar-a-familia.md) |
| [`prompts/`](prompts/) | Os prompts que dou ao assistente, por fase do trabalho |
| [`assistente/`](assistente/AGENTS.md) | Um ficheiro de instruções pronto a copiar para o seu projeto |
| [`modelo/`](modelo/) | Um gerador de página em Python (só biblioteca padrão), uma família de exemplo, um verificador que diz o que provar primeiro e a exportação para GEDCOM |
| [`transcricoes/`](transcricoes/) | **Assentos paroquiais já transcritos, para ninguém ter de os ler duas vezes** — [feitos por IA, a conferir](transcricoes/README.md) |
| [`imagens/`](imagens/) | As capturas deste README, feitas com a família inventada |

## Começar

```bash
git clone https://github.com/andreconde21/genealogia-pt
cd genealogia-pt/modelo
python3 arvore.py familia-exemplo.json site/index.html
```

Abra `site/index.html` no navegador. É a família inventada dos exemplos. Depois copie
`familia-exemplo.json` para `familia.json`, apague as pessoas e ponha as suas.

Precisa de Python 3.8 ou mais recente, e de um navegador dos últimos anos (a página
usa `<dialog>`; no Safari anterior ao 15.4 os cartões não abrem).

Para o trabalho de procura, copie [`assistente/AGENTS.md`](assistente/AGENTS.md) para a
raiz do seu projeto — com o nome que o seu assistente lê, `AGENTS.md` ou `CLAUDE.md` —
e comece pelo [primeiro prompt](prompts/1-arrancar.md).

---

## A regra que faz toda a diferença

**Nenhum nome entra na árvore sem uma de duas coisas: um documento, ou alguém da
família que o conte.** E as duas ficam marcadas de maneira diferente.

Cada pessoa tem um nível, visível na página:

- **documentado** — está escrito num livro que se pode abrir e ler
- **contado** — uma pessoa viva contou, e não há papel
- **provável** — tudo encaixa, falta o documento que o prove
- **hipótese** — é um palpite com fundamento, pode estar errado

Um assistente de IA, se o deixarem, preenche buracos com o que é plausível: inventa a
mãe que falta, arredonda a data, transforma «deve ser» em «é». Metade deste método
existe para o impedir. A outra metade é mostrar o trabalho — o documento, a página, o
texto — para que outra pessoa possa verificar e discordar.

E a frase que mais vezes é preciso dizer ao assistente: **«não encontrei» não é o
mesmo que «não existe»**.

## O que o assistente faz bem e mal

Vale a pena saber antes de começar.

**Bem:** ler centenas de páginas à procura de um nome; transcrever letra antiga para
português legível; reparar que a avó aparece com três apelidos diferentes em três
registos; escrever a história de forma que a família leia.

**Mal, se o deixarem:** afirmar que encontrou o que não encontrou; dar por adquirida
uma ligação só porque os nomes batem certo; misturar duas pessoas com o mesmo nome na
mesma aldeia — o erro mais comum de todos; inventar uma referência de arquivo com ar
verdadeiro.

E **ler mal com ar de certeza**. Ao fazer este repositório, uma segunda leitura encontrou
erros de facto em 90 de 102 registos antigos lidos por IA numa só passagem. Por isso o
método pede [sempre duas leituras](prompts/3-transcrever.md).

A defesa prática contra as referências inventadas é pedir sempre **livro, número do assento e imagem**. Uma
referência inventada não resiste a ser aberta.

---

![A ficha de uma pessoa, com os documentos e as histórias](imagens/ficha.png)

## As fases

1. **[Arrancar](prompts/1-arrancar.md)** — o que já sabe, de cor, sem pesquisar nada
2. **[Procurar](prompts/2-procurar.md)** — encontrar os assentos nos arquivos
3. **[Transcrever](prompts/3-transcrever.md)** — pôr em português legível o que lá está escrito
4. **[Auditar](prompts/4-auditar.md)** — pôr outro assistente a tentar derrubar as conclusões
5. **[Contar](prompts/5-historias.md)** — escrever as histórias para a família ler

![A transcrição de um assento](imagens/transcricao.png)

A fase 4 é a que as pessoas saltam e a que mais vale a pena. Um segundo assistente, a
quem não se diz a conclusão a que se chegou, encontra coisas que o primeiro defendeu
sem reparar.

## Onde estão os documentos

Resumo em [`metodo/fontes.md`](metodo/fontes.md). Quase tudo é gratuito:

- **DigitArq** — os arquivos distritais, com os registos paroquiais digitalizados
- **FamilySearch** — índices e imagens, registo gratuito
- **Tombo** — chancelarias, Inquisição, passaportes
- **Arquivo Histórico Militar** — fichas de soldados
- **Jornais antigos** — a Hemeroteca e as bibliotecas municipais

## Uma coisa que não está aqui

Uma página com nomes, datas e moradas de pessoas vivas **não se põe na internet
aberta**. A minha está atrás de uma palavra-passe, com uma conta por pessoa da família.
O modelo deste repositório gera um ficheiro HTML simples de propósito: onde o põe, e
quem o pode ver, é decisão sua — mas pense nisso antes e não depois.

Se partilhar a sua árvore, partilhe os antepassados, não os vivos.

## As transcrições são o melhor disto

Um assento de 1607 leva uma hora a decifrar, e depois fica numa gaveta. No ano
seguinte, outra pessoa que descende do mesmo casal abre a mesma imagem e começa do
zero.

A pasta [`transcricoes/`](transcricoes/) existe para quebrar isso: **446 registos, de
105 livros, em 36 freguesias, entre 1607 e 1910**, cada um com a ligação para a página do
arquivo. Há batismos, casamentos, óbitos, testamentos e as cartas em que os padres
contaram, em 1758, como era a sua terra. São documentos públicos, já em linha.

É pouco, e é de propósito um começo. **PRs são muito bem-vindos** — transcrições novas,
correções às minhas, freguesias que eu nunca vou visitar. As regras estão em
[CONTRIBUTING.md](CONTRIBUTING.md), e resumem-se a: deixe a referência que abre, assinale
o que não se conseguiu ler, e diga se alguém conferiu com a imagem.

Se encontrar um erro numa transcrição minha, abra um PR a corrigir. Era para isso.

## Outros projetos

- [genealogia-portuguesa](https://github.com/sipearba-byte/genealogia-portuguesa), uma
  skill para o Claude, com guias muito completos por distrito e para a Madeira. Vieram de lá
  as ideias dos elos fracos, da releitura às cegas por sorteio e da pesquisa de texto
  completo. O código daqui foi escrito de novo.

## Licença

[MIT](LICENSE). Use, copie e mude à vontade. Se der jeito, diga-me — gosto de saber que
famílias apareceram.
