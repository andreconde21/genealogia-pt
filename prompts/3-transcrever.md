# 3. Transcrever

Uma imagem de um assento de 1750 é ilegível para quase toda a gente da família. A
transcrição é o que transforma o documento em coisa que a sua mãe lê ao domingo.

É também onde um assistente mais facilmente inventa, porque os assentos são fórmulas
repetidas: tendo lido cem, ele sabe como o próximo continua — e completa o que não
consegue ler com o que *costuma* lá estar. O prompt abaixo existe sobretudo para
impedir isso.

---

```
Transcreve este registo para a minha família poder ler.

O texto:
- as palavras do original, todas e pela mesma ordem, com as abreviaturas abertas
  e a ortografia e pontuação de hoje, para se ler bem. Não resumas nem embelezes
- nomes de pessoas como estão escritos (Manoel, Thereza, Anna). Nomes de terras
  com a grafia de hoje, se não houver dúvida
- palavra duvidosa: palavra [?]. Ilegível: [...]
- cortado pela imagem: [continua noutra página]
- notas à margem (casamento, óbito) à parte, num campo próprio

A regra mais importante:
NUNCA preenchas a partir do que esperas, da fórmula habitual do assento, ou do
que eu te disse sobre esta família. Só o que vês na imagem. Se o que lês
contradiz o que eu te disse, escreve o que vês e assinala.

Se a letra não for clara, amplia antes de decidir. Corta a imagem em tiras de
poucas linhas se for preciso.

Dá-me também:
- um resumo de uma ou duas frases, em linguagem simples, só com o que o registo
  diz
- o teu nível de confiança: alta, média ou baixa
- um aviso com tudo o que não bate certo, está cortado, ou ficou por ler
```

---

## Em lote

Para muitos registos de uma vez, divida-os por vários assistentes em paralelo, cada um
com a sua lista e o seu ficheiro de saída. Peça JSON, para entrar direto no gerador:

```json
{
  "Batismo de [nome], [ano]": {
    "texto": "...",
    "margem": "",
    "resumo": "...",
    "seguro": "alta",
    "aviso": ""
  }
}
```

Peça que escrevam o ficheiro aos poucos, de oito em oito registos, para não se perder
trabalho a meio.

Este formato é o de trabalho, uma entrada por título. O gerador do
[`modelo/`](../modelo/) lê outra forma — um array `registos`, com `livro`, `ref` e
`url`, e a transcrição debaixo de `transcricao`. A passagem de um para o outro é
mecânica: peça ao assistente que a faça, indicando-lhe o esquema em
[`modelo/README.md`](../modelo/README.md).

Para contribuir com as transcrições para a pasta comum deste repositório, o esquema é
outra vez diferente (é por livro do arquivo, não por família): ver
[`transcricoes/README.md`](../transcricoes/README.md).

## A segunda leitura não é opcional

Medimos isto ao fazer este repositório. Em oito freguesias, com livros dos séculos XVII e
XVIII, um segundo leitor voltou à imagem de cada registo:

**em 102 registos, 90 tinham pelo menos um erro de facto na primeira leitura.** Um nome
trocado, um avô errado, outubro em vez de julho, uma filha que era filho. Um homem ficou
«cativo de guerra» porque o livro falava de guerras. Vários destes registos vinham com
confiança «alta».

Nada disto se nota a ler a transcrição. Fica bem escrita, com ar de verdadeira. Só se vê
contra a imagem. Por isso:

1. **Leitura cega.** Noutra conversa, outro assistente lê a imagem **sem receber a
   primeira transcrição**. Se a vir, tende a concordar com ela.
2. **Comparar palavra a palavra.** Onde as duas batem certo em nomes, datas e
   parentescos, fica.
3. **Desempatar na imagem.** Cada diferença volta ao original, ampliado. Se não se
   resolver, fica `[?]`.

```
Lê este registo diretamente da imagem. Já existe outra transcrição, mas não ta dou:
o que interessa é a tua leitura ser independente.

O título diz-te só que registo procurar na página, e pode estar errado. Se a página
o contradisser, escreve o que a página diz.

Corta o registo em faixas de poucas linhas, amplia, e lê linha a linha. Escreve todas
as palavras, sem resumir fórmulas. [?] para palavra duvidosa, [...] para ilegível.
Não completes com o que seria normal estar ali.
```

Duas leituras de IA que concordam ainda podem errar as duas. Os registos de que depende
uma ligação importante, **veja-os você**, na imagem. Uma palavra mal lida num casamento
pode inventar-lhe um ramo inteiro.

## O que os avisos valem

Os `aviso` são a melhor parte do resultado e a que se é tentado a ignorar. É ali que
aparece:

- «a avó aparece aqui com outro apelido»
- «o pároco escreveu o nome e corrigiu por cima»
- «este assento começa na página anterior, que não temos»

Leia-os todos. Muitas das correções mais importantes à árvore saem daqui, e não da
procura.
