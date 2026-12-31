# Transcrições

Um lugar comum para o texto de assentos paroquiais portugueses já transcritos, para
ninguém ter de voltar a decifrar a mesma página.

Um assento de 1607 leva uma hora a ler, e depois de lido fica numa gaveta. No ano
seguinte, outra pessoa que descende do mesmo casal abre a mesma imagem e começa do
zero. Esta pasta existe para quebrar esse ciclo.

**446 registos, de 105 livros, em 36 freguesias de 17 distritos, entre 1607 e 1910.** É um
começo pequeno. Cresce com quem contribuir.

## Como está organizado

```
transcricoes/
  <distrito>/
    <freguesia>/
      <tipo>-<8 primeiros caracteres do docId>.json
```

Um ficheiro por **livro do arquivo**, não por família. Um livro é sempre o mesmo livro,
seja quem for que lhe pegue, e é por isso que a chave é o identificador que o próprio
arquivo lhe dá.

O distrito e o concelho são os de hoje, pela referência do arquivo, mesmo que na altura
do assento a freguesia pertencesse a outra comarca.

Os tipos são `batismo`, `casamento`, `obito`, `testamento` e `memoria`. As **Memórias
Paroquiais** são as cartas que os padres escreveram em 1758, a pedido do rei, a contar
como era a sua terra: as casas, os rios, as feiras, o que o terramoto tinha feito.

```json
{
  "livro": {
    "titulo": "Casamentos de Borbela, 1606–1625",
    "freguesia": "Borbela",
    "concelho": "Vila Real",
    "distrito": "Vila Real",
    "tipo": "casamento",
    "anos": [1606, 1625],
    "arquivo": "DigitArq",
    "referencia": "PT/ADVRL/PRQ/...",
    "docId": "c1d37cedf92541c79b08ef3a7b9181e4",
    "url": "https://digitarq.arquivos.pt/fileViewer/c1d37ced...?isRepresentation=false"
  },
  "assentos": [
    {
      "ano": 1607,
      "tipo": "casamento",
      "numero": "",
      "imagens": [20],
      "pessoas": ["João Gonçalves", "Senhorinha Gaspar"],
      "resumo": "Uma ou duas frases, em linguagem simples.",
      "texto": "O que lá está escrito, com a ortografia de hoje.",
      "margem": "Notas acrescentadas à margem, se houver.",
      "seguro": "alta",
      "aviso": "O que não bate certo, está cortado ou ficou por ler.",
      "url": "https://digitarq.arquivos.pt/fileViewer/c1d37ced...&selectedFile=...",
      "por": "o-seu-utilizador-github",
      "ia": "sim",
      "conferido": "nenhum"
    }
  ]
}
```

`pessoas` leva os nomes **como estão no assento**, e só os que lá estão. O que sabe
da sua família por outro lado (com quem a criança veio a casar, por exemplo) não entra
aqui, nem no `resumo`, nem no `aviso`. O `url` do assento abre a página certa do livro.

`ia` diz se foi um modelo a ler a imagem (`sim`) ou uma pessoa (`nao`). `conferido` diz
o que **um humano** verificou contra o original: `nenhum`, `amostra` ou `completo`. Os
registos que aqui estão são todos `ia: sim` e `conferido: nenhum`.

Assim, quem usar isto em código pode filtrar pelo que lhe interessa — e quem vier a
conferir um assento à mão pode subir o campo e assinar com o seu nome.

## Procurar

Sem ferramenta nenhuma:

```bash
grep -ril "senhorinha gaspar" transcricoes/
```

Ou por freguesia e ano, se tiver `jq`:

```bash
jq -r '.assentos[] | select(.ano < 1700) | "\(.ano) \(.tipo): \(.pessoas|join(", "))"' \
  transcricoes/vila-real/borbela/*.json
```

## Contribuir

Aceitam-se PRs com muito gosto. Ver [CONTRIBUTING.md](../CONTRIBUTING.md) para as
regras todas; o essencial é curto:

1. **Só o que leu você.** Transcrições de uma imagem que teve à frente. Não se copia de
   outro site nem se gera a partir de um índice.
2. **A referência tem de abrir.** `docId`, número da imagem, e o `url` do arquivo.
   Quem revê o seu PR vai lá confirmar.
3. **Marque a dúvida.** `[?]` para palavra duvidosa, `[...]` para ilegível, e o campo
   `seguro` honesto. Uma transcrição com dúvidas assinaladas vale mais do que uma
   transcrição confiante e errada.
4. **Nunca complete com o que o assento costuma dizer.** É a regra que mais custa e a
   que mais importa, sobretudo se usar IA para ajudar: os assentos são fórmulas, e um
   modelo completa a fórmula sem avisar.
5. **O assento tem de ser de 1910 ou antes.** É a data do próprio assento que conta.
   Os registos paroquiais até 1910 são públicos e de acesso livre; depois disso entra o
   registo civil, com regras próprias.
   As **notas à margem** transcrevem-se como estão, mesmo quando foram acrescentadas já
   no século XX — fazem parte do assento, estão na mesma página pública, e são muitas
   vezes a informação mais útil do registo.
6. **Nada de processos judiciais com nomes.** Queixas, crimes e processos de polícia
   ficam de fora, mesmo que antigos: têm nomes de gente cujos netos estão vivos.

> ### ⚠️ Estas transcrições foram feitas por IA
>
> Todas elas. Um modelo leu a imagem e escreveu o texto, com as regras que estão neste
> repositório. Depois, outra passagem de IA leu cada um de novo pela imagem, e as diferenças
> foram decididas na imagem. Mesmo assim, **nenhum assento aqui está certificado por um
> humano**: o campo `conferido` diz `nenhum` em todos.
>
> Elas servem para o encontrar e para o poupar à primeira leitura. **Não servem como
> prova.** Antes de dar um facto por bom — uma data, um nome, uma filiação —, **abra a
> imagem no site do arquivo** (a ligação está em cada ficheiro) e confirme com os seus
> olhos. Um modelo que não consegue ler uma palavra tende a escrever a que *costuma* lá
> estar, e isso é indistinguível de uma leitura correta.
>
> Quem publica isto não garante que estejam certas e não se responsabiliza pelo que se
> construir em cima delas sem as conferir. Se encontrar um erro,
> [corrija-o](../CONTRIBUTING.md) — é para isso que isto é aberto.

## Porque é que isto é possível

Os registos paroquiais portugueses anteriores a 1911 são **documentos públicos**, já
digitalizados e disponíveis a toda a gente nos arquivos distritais. Transcrevê-los não
revela nada que não esteja à vista — apenas poupa a próxima pessoa de voltar a decifrar
letra de há quatrocentos anos.

As pessoas dos assentos morreram há muito. As notas à margem, essas, podem chegar ao
século XX, porque é isso que está escrito na página — um casamento averbado em 1924,
um óbito em 1965. Não acrescentam nada que não esteja à vista de quem abrir o livro no
site do arquivo.

**Se alguma destas pessoas for sua familiar e preferir que o registo não fique aqui**,
abra um *issue* ou escreva, e tira-se. Uma página de arquivo é pública mas está
enterrada; uma transcrição no GitHub aparece numa busca pelo nome, e essa diferença é
real. Não é preciso justificar o pedido.

## Atribuição

Cada assento tem o campo `por`, com quem o transcreveu. Quem usar, que dê crédito a
quem leu — é o único pagamento que isto tem.

Se encontrar um erro numa transcrição de outra pessoa, abra um PR a corrigir e diga
porquê. Era para isso que estávamos cá.
