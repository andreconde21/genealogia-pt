# 4. Auditar

A fase que se salta, e a que mais vale a pena.

Um assistente que passou três horas a construir uma ligação defende-a. Não por teimosia
— porque já tem na cabeça as razões todas para ela estar certa e nenhuma para estar
errada. A solução é simples: **outro assistente, que não saiba a que conclusão se
chegou**.

---

## Auditar uma ligação

Numa conversa nova, sem contexto:

```
Vou dar-te um conjunto de registos. Não te vou dizer a que conclusão cheguei.

Diz-me o que é que estes documentos provam, e o que é que não provam.

Em particular:
- as pessoas destes registos são a mesma, ou podem ser duas com o mesmo nome?
- que ligações aqui são seguras e quais são só plausíveis?
- o que é que falta para tornar isto seguro? Que documento, que livro?

Sê cético. Se eu tiver juntado duas pessoas diferentes, quero saber agora.
```

Depois compare com o que tinha. O que o auditor não conseguiu provar passa a
**provável** ou a **hipótese**, mesmo que doa.

## Auditar a árvore toda

De vez em quando:

```
Percorre a árvore e procura problemas:

- ligações marcadas como documentadas em que o documento não diz aquilo
- pessoas que podem ser duas com o mesmo nome
- datas impossíveis: mães com menos de 13 anos ou mais de 50 ao parto, filhos
  nascidos depois da morte do pai, casamentos antes dos 12
- lacunas de mais de 25 anos entre gerações seguidas
- a mesma pessoa com apelidos diferentes em registos diferentes
- afirmações sem referência nenhuma

Para cada problema: onde está, porque é problema, e o que o resolveria.
Não corrijas nada. Só lista.
```

Boa parte disto pode ser uma verificação automática que corre sempre que se gera a
página. Datas impossíveis e referências em falta são fáceis de apanhar por programa, e
assim não dependem de ninguém se lembrar.

## Medir os erros em vez de os adivinhar

Escolher à mão o que se relê é escolher o que já se acha certo. Sorteie:

```bash
python3 modelo/verificar.py familia.json --amostra 10
```

Ficam dois ficheiros: `pedido.json`, com o livro e a imagem, sem nomes; e `chave.json`,
com o que a árvore diz. Numa conversa nova, dê só o pedido:

```
Abre cada imagem e lê o assento indicado. Não te digo quem espero encontrar.
Para cada um: tipo de assento, data, nome, pais, avós se os houver, e o que não se lê.
Se a imagem não abrir, diz isso. Não escrevas nada de memória.
```

Compare com a chave. Se em dez falharem dois, não corrija só esses dois: é provável que
haja mais no resto da árvore. Releia o que for do mesmo livro ou da mesma mão.

## Tentar deitar abaixo

Para cada ligação que acabou de subir a «documentado»:

```
Antes de procurares, escreve o que faria cair esta ligação. Depois vai procurar isso:
outro casal com os mesmos nomes na freguesia ou na do lado, um filho com o mesmo nome
que morreu, um casamento anterior, anos do livro que ninguém viu.
Diz o que resistiu e o que ficou por ver.
```

## Auditar antes de publicar

Se for pôr a página online, vale uma passagem só sobre isso:

```
Esta página vai ficar acessível a [quem]. Verifica:
- que pessoas vivas aparecem, e com que dados sobre elas
- moradas, datas de nascimento completas, nomes de menores
- qualquer coisa que uma destas pessoas possa não querer ver publicada

Lista. Não apagues nada.
```

## Porque é que isto funciona

O auditor não tem orgulho nenhum no trabalho que está a rever. Encontra em dez minutos
o que o primeiro defendeu durante três horas.

A regra que o torna eficaz: **não lhe diga a conclusão**. Diga-lhe os documentos e
pergunte o que provam. Um assistente a quem se dá a hipótese encontra quase sempre
maneira de a confirmar.
