---
title: Formato do arquivo de backup do FriendButlr
permalink: /pt/backup-format/
lang: pt
description: "The FriendButlr backup file format: one JSON file holding the whole notebook, described so it can be read without the app."
---

[English](../../backup-format/) · [Deutsch](../../de/backup-format/) · [Español](../../es/backup-format/) · [Français](../../fr/backup-format/) · **Português**

# Formato do arquivo de backup do FriendButlr

> Esta é uma tradução. A versão em inglês é a que vale; esta tradução pode
> estar desatualizada em relação a ela.

Um backup do FriendButlr é um único arquivo JSON com tudo o que está no caderno.
Esta página o descreve para que os dados possam ser lidos sem o FriendButlr, por
uma pessoa ou por outro programa. Ela descreve a versão 1 do formato, que é a
que o FriendButlr 0.1.0 grava.

## O arquivo

- **Nome**: `friendbutlr-backup-YYYY-MM-DD.json` para um backup que você
  exporta. Os backups automáticos salvos em uma pasta (Ajustes, Backups)
  se chamam `friendbutlr-auto-backup-YYYY-MM-DDTHH-MM-SSZ.json`, com o horário
  em UTC. O nome não é verificado na importação.
  O arquivo que passa entre um celular e um computador (Ajustes, Celular e
  computador) tem o mesmo formato, com o nome fixo `friendbutlr-sync.json`.
  Cópias com o nome `friendbutlr-sync` seguido de qualquer coisa e `.json`
  também são mescladas. O servidor MCP (`mcp/`) grava as alterações dele como
  essas cópias, `friendbutlr-sync-ai-<time>-<random>.json`, contendo apenas os
  registros que alterou e as lápides dele.
- **Codificação**: JSON em UTF-8, com recuo de dois espaços.
- **Não é criptografado, a menos que você defina uma senha do backup**
  (Ajustes, Backups): nesse caso o arquivo é o envelope descrito em
  "Backups protegidos por senha", e o conteúdo abaixo é o que vai dentro dele.
  Sem senha, qualquer pessoa que consiga abrir o arquivo pode lê-lo. O arquivo
  `friendbutlr-sync.json` (e as cópias dele) não segue a senha do backup: ele só
  é criptografado quando Criptografar o arquivo de sincronização está ativado,
  com uma senha própria, como descrito em "Arquivos de sincronização
  criptografados".
- **Completo**: toda pessoa, data, nota, recomendação, fato fixado, vínculo
  entre pessoas, foto, etiqueta e tipo de contato que você alterou ou adicionou
  está no arquivo.
  Configurações guardadas pelo dispositivo, como se as notificações estão
  permitidas, não estão.

## Nível superior

```
{
  "app": "friendbutlr",
  "version": 1,
  "exportedAt": "2026-12-18T09:30:00.000Z",
  "people": [],
  "dates": [],
  "notes": [],
  "recs": [],
  "facts": [],
  "links": [],
  "photos": [],
  "tags": [],
  "personTags": [],
  "contactTypes": [],
  "checkDismissals": [],
  "plans": [],
  "arrangeReminders": [],
  "tombstones": []
}
```

- `app`: sempre `"friendbutlr"`.
- `version`: a versão do formato, o número `1`. O FriendButlr recusa um arquivo
  com qualquer outro valor.
- `exportedAt`: quando o arquivo foi gravado, como um horário ISO 8601 em UTC.
- `people`, `dates`, `notes`, `recs`: listas dos registros descritos abaixo.
  As quatro precisam estar presentes. Qualquer uma pode estar vazia.
- `facts`, `links`: listas dos fatos fixados e dos vínculos descritos abaixo.
  Arquivos gravados antes de eles existirem não os incluem, e o FriendButlr lê
  esse arquivo como se não tivesse nenhum.
- `photos`: uma lista das fotos descritas abaixo. Arquivos gravados antes de
  as fotos existirem não a incluem, e o FriendButlr lê esse arquivo como se não
  tivesse nenhuma.
- `tags`, `personTags`: listas das etiquetas e de qual pessoa tem qual
  etiqueta, descritas abaixo. Arquivos gravados antes de as etiquetas
  existirem não as incluem, e são lidos como se não tivessem nenhuma.
- `contactTypes`: os tipos de contato descritos abaixo. Arquivos gravados
  antes de eles existirem não a incluem, e o FriendButlr lê esse arquivo como
  se tivesse apenas os tipos já incluídos no app.
- `checkDismissals`: as verificações de Verificar dados que o usuário disse não
  se aplicarem a alguém, descritas abaixo. Arquivos gravados antes de elas
  existirem não a incluem, e são lidos como se não tivessem nenhuma.
- `plans`: os encontros marcados descritos abaixo. Arquivos gravados antes de
  eles existirem não a incluem, e são lidos como se não tivessem nenhum. Uma
  versão que não conhece os encontros marcados ignora a chave: não os importa
  nem os exclui.
- `arrangeReminders`: os lembretes para combinar um encontro descritos abaixo.
  Arquivos gravados antes de eles existirem não a incluem, e são lidos como se
  não tivessem nenhum. Uma versão que não os conhece ignora a chave, como com
  os encontros marcados.

- `tombstones`: registros de exclusões ("lápides"), descritos abaixo. Arquivos
  gravados antes de elas existirem não a incluem, e o FriendButlr lê esse
  arquivo como se não tivesse nenhuma.

Todo registro tem um `id`, um texto único dentro da sua lista. O FriendButlr
gera um UUID aleatório. Datas, notas, recomendações e fatos fixados apontam
para a sua pessoa com `personId`.

Campos marcados como opcionais ficam fora do registro quando não têm valor.

Todo registro de qualquer lista também pode ter `updatedAt`: quando foi
alterado pela última vez em qualquer dispositivo, como um horário ISO 8601 em
UTC, por exemplo `"2026-12-18T09:30:00.000Z"`. O FriendButlr o define a cada
alteração. Ele foi deixado de fora dos exemplos abaixo. Um registro sem ele,
como nos arquivos gravados antes de ele existir, conta como mais antigo que
qualquer registro que o tenha.

## Pessoas

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "name": "Ada Example",
  "firstName": "Ada",
  "lastName": "Example",
  "group": "friends",
  "extraGroups": ["family"],
  "phone": "+44 20 7946 0000",
  "email": "ada@example.com",
  "address": {
    "line1": "1 High Street",
    "line2": "Flat 2",
    "city": "Leeds",
    "region": "West Yorkshire",
    "postcode": "LS1 1AA",
    "country": "United Kingdom"
  },
  "timeZone": "Europe/London",
  "about": "Met at university.",
  "cadenceDays": 30,
  "snoozedUntil": "2026-12-25",
  "closeness": "close",
  "pausedSince": "2026-11-01",
  "pauseSilencesDates": true,
  "resumedOn": "2026-10-01",
  "createdAt": "2026-01-01T10:00:00.000Z"
}
```

- `name`: texto, obrigatório, não vazio. O nome completo como é exibido.
  Continua sendo o nome que vale: versões anteriores a nome e sobrenome leem
  só este, e um leitor que não conhece os campos abaixo pode ignorá-los.
- `firstName`, `lastName`: texto opcional, o nome em duas partes. Gravados
  junto com `name`, que então é sempre as duas partes unidas por um espaço
  (`"Ada" + "Example"` é `"Ada Example"`; qualquer uma das partes pode faltar,
  como em `"Cher"`). Registros de versões mais antigas não têm nenhuma das
  duas. Uma versão mais antiga que renomeia alguém altera `name` e deixa as
  partes como estavam, então um leitor precisa verificar se as partes, sem
  espaços nas pontas e unidas, ainda são iguais a `name` (ignorando
  sequências de espaços); quando não são, vale `name` e as partes são
  ignoradas. Quem grava nunca pode gravar partes que não formem `name`. Um
  registro sem partes utilizáveis não é reescrito na leitura: o app sugere uma
  separação (Separar nomes) e só a salva quando o usuário salva.
- `group`: um de `"friends"`, `"family"`, `"colleagues"`, `"other"`. O grupo
  principal da pessoa: define a cor do círculo dela e é o único grupo que uma
  versão mais antiga lê.
- `extraGroups`: lista opcional dos outros grupos em que a pessoa também está,
  com os mesmos quatro valores, na ordem acima. Nunca contém o próprio `group`
  e não tem repetições; uma pessoa em um só grupo não tem a chave
  `extraGroups`. Uma pessoa está em um grupo quando ele é o `group` ou está
  nesta lista. A leitura é tolerante: um valor que não é uma lista conta como
  ausente, e um grupo desconhecido, uma repetição ou o próprio `group` são
  descartados em vez de recusar o arquivo. Arquivos gravados antes de as
  pessoas poderem estar em vários grupos não têm nenhum. Uma versão que não
  conhece a chave a mantém quando mescla ou edita o registro (os registros são
  mesclados inteiros e uma edição altera só os campos que define), mas não a
  mostra; essa versão pode definir `group` como um grupo já listado aqui, que
  um leitor descarta da lista como acima. Mesclar duas pessoas com o
  Encontrar duplicados de uma versão mais antiga mantém só o `extraGroups` da
  pessoa mantida.
- `phone`, `email`, `about`: texto opcional, guardado como foi digitado.
- `address`: endereço residencial opcional, um objeto cujas partes `line1`,
  `line2`, `city`, `region` (condado, estado ou província), `postcode` e
  `country` são, cada uma, texto opcional. Partes vazias ficam de fora, e uma
  pessoa sem endereço não tem a chave `address`. Um arquivo cujo `address` não
  é um objeto, ou tem uma dessas partes como algo que não seja texto, é
  recusado como danificado. Outras chaves dentro dele são mantidas e
  ignoradas. Arquivos gravados antes de os endereços existirem não têm nenhum,
  e uma versão que não conhece endereços mantém a chave quando mescla o
  registro, mas não a mostra.
- `timeZone`: texto opcional, o fuso horário de onde a pessoa mora, como um
  nome IANA, por exemplo `"Europe/London"` ou `"America/New_York"`. O app
  oferece os fusos que o dispositivo conhece e mostra a hora local da pessoa a
  partir dele; nunca procura um fuso na internet. Uma pessoa sem fuso não tem a
  chave `timeZone`. Um valor que não é texto, ou está vazio, é lido como
  ausente em vez de recusar o arquivo. Um nome que este dispositivo não
  conhece, como de um dispositivo mais novo, é mantido, mas nenhuma hora local
  é mostrada para ele. Arquivos gravados antes de os fusos horários existirem
  não têm nenhum, e uma versão que não conhece a chave a mantém quando mescla
  ou edita o registro, mas não a mostra.
- `cadenceDays`: número inteiro opcional, os dias que o usuário quer entre um
  contato e outro. Ausente significa sem lembrete de contato.
- `snoozedUntil`: data local opcional, `YYYY-MM-DD`. O lembrete de contato foi
  adiado e não chega antes desta data. Não tem efeito quando o lembrete já
  chegaria depois de qualquer jeito. Registrar um contato o apaga.
- `closeness`: opcional, o quanto o usuário é próximo da pessoa, um de
  `"inner"`, `"close"`, `"regular"`, `"wider"`, do mais próximo para o menos.
  Ausente significa não definido. É um rótulo que o usuário escolheu, não uma
  pontuação, e não altera `cadenceDays`. Um leitor que encontra um valor que
  não conhece deve tratá-lo como não definido.
- `pausedSince`: data local opcional, `YYYY-MM-DD`. Presente enquanto o
  usuário pausou os lembretes desta pessoa: nenhum lembrete de contato é
  mostrado ou notificado, digam o que disserem `cadenceDays` e `snoozedUntil`.
  Qualquer coisa que não seja uma data conta como não pausado.
- `pauseSilencesDates`: opcional, `true` ou ausente. Enquanto está pausado, as
  datas da pessoa (aniversários e afins) também não são mostradas nem
  notificadas. Ignorado quando a pessoa não está pausada.
- `resumedOn`: data local opcional, `YYYY-MM-DD`, o dia em que os lembretes
  foram retomados pela última vez depois de uma pausa. O intervalo de contato
  conta a partir deste dia quando ele é posterior ao último contato, para que
  retomar não faça a hora da pessoa já ter passado.
- `createdAt`: quando a pessoa foi adicionada, como um horário ISO 8601 em UTC.

## Datas

```
{
  "id": "5d7c0c58-3f0a-4e0e-8a53-0a1c8a5f3c02",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "label": "Birthday",
  "month": 12,
  "day": 10,
  "year": 1990
}
```

- `label`: texto, obrigatório, por exemplo "Aniversário".
- `month`: número inteiro, de 1 a 12.
- `day`: número inteiro, de 1 a 31.
- `year`: número inteiro opcional. Fica de fora quando o ano não é conhecido.
- `acknowledgedOn`: data local opcional, `YYYY-MM-DD`: o dia da ocorrência
  marcada como vista em Próximos. Enquanto for igual ao dia em que a data cai
  da próxima vez, essa ocorrência não aparece em Próximos; a do ano seguinte
  já não corresponde, então volta a aparecer. Os lembretes, o widget e
  Imprimir datas não a levam em conta. Um valor que não é um dia real no
  formato `YYYY-MM-DD` é descartado na importação, em vez de recusar o
  arquivo.

## Notas

```
{
  "id": "a3a1b2de-9c1f-4b62-b7a0-6d2f4f1f9e03",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "date": "2026-12-01",
  "kind": "call",
  "text": "Talked about the move."
}
```

- `date`: a data local da conversa, como `YYYY-MM-DD`.
- `kind`: um de `"call"`, `"met"`, `"message"`, `"caughtup"`, `"note"`.
  `"caughtup"` é um contato registrado com o botão de um toque "Papo em dia
  hoje". Todo tipo, exceto `"note"`, conta como contato para os lembretes de
  contato.
- `text`: texto. Pode estar vazio.
- `withIds`: lista opcional de ids de pessoas: as outras pessoas que estavam lá,
  quando o registro foi feito para várias pessoas de uma vez (Com outras pessoas,
  ou Registrar num encontro marcado). Cada uma delas tem a própria nota, com o
  próprio `id`; isto só permite que o app mostre "Com Ana e Bruno". Excluir uma
  pessoa a tira daqui, mas a lista ainda pode citar alguém excluído em outro
  dispositivo antes de uma sincronização, que então fica de fora do que é
  mostrado. Fica de fora quando o registro foi feito para uma só pessoa.

## Recomendações

```
{
  "id": "c1e2f3a4-5b6c-4d7e-8f90-1a2b3c4d5e04",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "title": "The Dispossessed",
  "category": "Book",
  "done": false,
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `title`: texto, obrigatório, não vazio.
- `category`: texto digitado pelo usuário, por exemplo "Livro". Pode estar
  vazio.
- `done`: `true` quando o usuário marcou como feito, senão `false`.
- `createdAt`: quando foi adicionada, como um horário ISO 8601 em UTC.

## Fatos fixados

```
{
  "id": "e7d6c5b4-a392-4817-9f6e-5d4c3b2a1f05",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "label": "Partner",
  "text": "Sam",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `label`: texto, obrigatório, não vazio, digitado pelo usuário, por exemplo
  "Parceiro(a)" ou "Ideias de presente". Um rótulo vem embutido no app: uma
  importação de amigos do Facebook grava `"Facebook friend since"`, sempre em
  inglês, e o app o mostra no idioma escolhido.
- `text`: texto. O FriendButlr não salva um fato fixado com `text` vazio. Para
  `"Facebook friend since"` é o mês como `YYYY-MM` (por exemplo `"2014-05"`),
  mostrado como mês e ano no idioma do app; qualquer outro texto com esse
  rótulo é mostrado como foi escrito.
- `createdAt`: quando foi fixado, como um horário ISO 8601 em UTC. Os fatos são
  mostrados nesta ordem.

## Vínculos

Um vínculo liga duas pessoas do caderno. Há um registro para o par, não um
para cada pessoa.

```
{
  "id": "f8e7d6c5-b4a3-4928-8a7f-6e5d4c3b2a06",
  "fromId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "toId": "1c0a7d2f-5a6f-4d69-8e1f-3a2a6e2d8b12",
  "kind": "friend",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `fromId`, `toId`: o `id` de cada pessoa. Precisam ser diferentes.
- `kind`: um de `"family"`, `"friend"`, `"colleague"`, `"knows"`, os mesmos
  quatro dos grupos. São identificadores fixos, nunca traduzidos. Todos são
  simétricos: a ordem de `fromId` e `toId` não tem significado. `"family"` é
  qualquer parente, `"friend"` um amigo, `"colleague"` alguém com quem a pessoa
  trabalha ou trabalhou, e `"knows"` diz apenas que as duas pessoas se
  conhecem.
- Versões mais antigas guardavam o parentesco com mais detalhe: `"partner"`,
  `"parent"`, `"sibling"`, `"grandparent"`, `"auntUncle"` e `"cousin"` (para
  `"parent"`, `"grandparent"` e `"auntUncle"`, `fromId` era a pessoa mais
  velha). Esta versão lê cada um deles como `"family"` onde quer que os
  vínculos cheguem (uma importação, uma restauração, uma mesclagem, uma pasta
  de sincronização e o servidor MCP), e reescreve os que já estão no
  dispositivo como `"family"` na primeira vez que é aberta, com um novo
  `updatedAt`. Assim o vínculo reescrito vence a mesclagem em um dispositivo
  que ainda está em uma versão mais antiga, que então o mostra como outro
  parente. Um arquivo não deveria conter esses tipos; eles nunca mais são
  gravados.
- Um vínculo de qualquer outro `kind` fica de fora na importação, na
  mesclagem e na sincronização, sem ser rejeitado: foi feito por uma versão
  mais nova, e o resto do arquivo é lido normalmente. O dispositivo que o criou
  o mantém, porque deixar um registro de fora não é excluí-lo: só uma lápide
  exclui. Uma versão que deixa um vínculo de fora também o deixa de fora do
  arquivo de sincronização que grava de volta, então o vínculo falta nesse
  arquivo até o dispositivo mais novo sincronizar de novo e gravá-lo outra vez,
  e o dispositivo mais novo, ao mesclar esse arquivo, mantém a própria cópia.
- `"friend"` é novo nesta versão. Versões anteriores deixam os vínculos de
  amizade de fora como acima, então um dispositivo mais antigo na mesma pasta
  de sincronização não os mostra nem os exclui. Dois casos alteram um deles
  ali: excluir uma pessoa no dispositivo mais antigo exclui todos os vínculos
  dela, inclusive os de amizade, como em qualquer dispositivo; e vincular de
  novo as mesmas duas pessoas no dispositivo mais antigo, que não vê o vínculo
  de amizade, cria um segundo vínculo para o par, então o mais recente dos
  dois é mantido (veja Como a importação mescla) e o vínculo de amizade pode
  ser o excluído. `"colleague"` e `"knows"` também são conhecidos por versões
  mais antigas, e `"family"` por toda versão que tem vínculos de Outro
  parente; uma versão mais antiga sem eles deixa os vínculos `"family"` de fora
  da mesma forma.
- A versão 0.1.0 não tem vínculos e ignora `links` por completo. Versões não
  lançadas feitas entre ela e `"knows"`, que conheciam apenas `"partner"`,
  `"parent"` e `"sibling"`, rejeitam como danificado um arquivo com qualquer
  outro tipo e não importam nada dele; ao sincronizar por uma pasta, essa
  versão deixa o arquivo da pasta como está em vez de gravar por cima.
- `createdAt`: quando o vínculo foi feito, como um horário ISO 8601 em UTC.

## Fotos

A foto de uma pessoa, no máximo uma por pessoa.

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "data": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD..."
}
```

- `id`: o `id` da pessoa. O `id` de uma foto é sempre o da sua pessoa, então
  dois dispositivos que adicionam, cada um, uma foto para a mesma pessoa ficam
  com uma, não duas.
- `personId`: o mesmo valor de `id`.
- `data`: a imagem como uma data URL (RFC 2397) em base64. O FriendButlr grava
  um JPEG quadrado de no máximo 256 por 256 pixels com qualidade 0.8,
  normalmente cerca de 14 KB de imagem e 19 KB de texto, sem EXIF nem outros
  metadados. Ele lê `image/jpeg`, `image/png`, `image/gif` e `image/webp`, até
  100 KB (102.400 bytes) de imagem.

As fotos têm uma lista própria em vez de um campo na pessoa para que uma foto
adicionada em um dispositivo e, por exemplo, um número de telefone alterado em
outro sobrevivam a uma mesclagem (os registros são mesclados inteiros, veja
abaixo). Um backup de 150 pessoas, todas com foto, tem cerca de 2,9 MB, contra
cerca de 45 KB sem fotos.

## Etiquetas

Uma etiqueta é um nome que o usuário inventa, como "Coral", colocado em
qualquer número de pessoas além do grupo delas. Há um registro por etiqueta em
`tags`, e um registro por pessoa com uma etiqueta em `personTags`.

```
{
  "id": "9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07",
  "name": "Choir",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `name`: texto, obrigatório, não vazio. Duas etiquetas exibidas nunca têm o
  mesmo nome, ignorando maiúsculas e espaços extras. Um nome nunca contém
  vírgula nem ponto e vírgula: a importação os transforma em espaços, e um nome
  que fica vazio faz o arquivo falhar.
- `createdAt`: quando a etiqueta foi criada, como um horário ISO 8601 em UTC.
- `mergedInto`: opcional, o `id` de outra etiqueta. A etiqueta foi unida a essa
  outra (renomeada para o nome dela, ou o mesmo nome criado em dois
  dispositivos) e não é mais exibida. Ela é mantida para que, em um
  dispositivo que ainda marca pessoas com ela, essas marcações passem para a
  outra etiqueta quando os dois forem mesclados.

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11|9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "tagId": "9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07"
}
```

- `personId`: o `id` da pessoa.
- `tagId`: o `id` da etiqueta.
- `id`: o `personId` e o `tagId` unidos por `|`, para que uma pessoa tenha uma
  etiqueta no máximo uma vez, em todos os dispositivos.

Renomear uma etiqueta altera só o registro dela em `tags`. Excluir uma
etiqueta a exclui, junto com os registros dela em `personTags` e as etiquetas
unidas a ela, e não exclui ninguém.

## Tipos de contato

Os tipos de registro que já vêm no app não precisam de registro aqui. Um
registro só aparece quando o usuário renomeia ou oculta um tipo do app, ou
adiciona um tipo próprio, então um caderno cujos tipos nunca foram alterados
tem `contactTypes` vazio.

```
{
  "id": "type:9a4c2e71-3b5d-4f08-a6e2-1d7b8c0f5e33",
  "name": "Video call",
  "counts": true,
  "hidden": true,
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `id`: para um tipo do app, o seu `kind` (por exemplo `"call"`). Para um tipo
  que o usuário adicionou, `"type:"` seguido de um UUID aleatório. O id nunca
  contém o nome, então o nome antigo de um tipo renomeado não fica guardado em
  lugar nenhum.
- `name`: o nome exibido, obrigatório, não vazio, com no máximo 40
  caracteres. Para um tipo do app que o usuário não renomeou (só ocultou, por
  exemplo) é o nome do tipo em inglês (`"Call"`, `"Met up"`, `"Message"`,
  `"Caught up"`, `"Note"`), seja qual for o idioma do app; o app o mostra no
  idioma escolhido.
- `counts`: `true` se um registro deste tipo conta como contato para os
  lembretes de contato. Para um tipo do app é ignorado: esses mantêm a
  resposta de sempre.
- `hidden`: opcional, `true` quando o tipo não é oferecido ao registrar.
  Tipos são ocultados em vez de excluídos, para que os registros que usam um
  deles mantenham o nome e o `counts` dele.
- `createdAt`: quando o registro foi criado, como um horário ISO 8601 em UTC.
  Os tipos adicionados são listados nesta ordem.

## Verificações dispensadas

Verificar dados lista as pessoas sem aniversário, sem e-mail, sem telefone, sem
endereço residencial ou sem vínculo com mais ninguém. Quando o usuário diz que
uma dessas não se aplica a alguém (uma avó que não usa e-mail), isso fica
guardado como um registro:

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11|email",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "check": "email"
}
```

- `personId`: o `id` da pessoa.
- `check`: qual verificação, uma de `"birthday"`, `"email"`, `"phone"`,
  `"address"` ou `"links"`. Uma verificação que esta versão não conhece é
  mantida e ignorada.
- `id`: o `personId` e o `check` unidos por `|`, para que a mesma escolha feita
  em dois dispositivos seja um único registro.

Desfazer a escolha exclui o registro, o que grava uma lápide. Mesclar duas
pessoas em Encontrar duplicados passa os registros da outra pessoa para a
pessoa mantida.

## Encontros marcados

Um encontro que o usuário pretende ter com uma ou mais pessoas:

```
{
  "id": "5c1d2e3f-4a5b-4c6d-8e7f-901a2b3c4d5e",
  "date": "2027-01-15",
  "time": "19:30",
  "personIds": ["0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11"],
  "place": "The Crown",
  "note": "Bring the book back",
  "invites": { "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11": "coming" },
  "createdAt": "2026-12-19T10:00:00.000Z",
  "loggedAt": "2027-01-16T08:00:00.000Z",
  "updatedAt": "2027-01-16T08:00:00.000Z"
}
```

- `date`: o dia, como `YYYY-MM-DD`.
- `time`: opcional, a hora local como `HH:MM`.
- `personIds`: o `id` de cada pessoa do encontro, pelo menos uma.
- `place`, `note`: texto opcional.
- `invites`: opcional, a lista de convidados, mantida à mão: o status de
  cada pessoa sob o seu `id`, um de `"invited"` (convite enviado, ainda sem
  resposta), `"coming"` (vem), `"maybe"` (talvez) ou `"declined"` (não
  pode). Quem não tem entrada ainda está a convidar. Só aparecem pessoas de
  `personIds`. Um encontro sem ele, ou em que ninguém tem status, é um
  encontro simples. Um status que esta versão não conhece (de uma posterior)
  é mantido e lido como nenhum. Versões de antes das listas de convidados
  ignoram o campo. Com lista de convidados, Registrar registra a nota `"met"`
  só para quem está com `"coming"`, e para quem está com `"maybe"` se o
  usuário disser que também foi.
- `createdAt`: quando foi adicionado, como um horário ISO 8601 em UTC.
- `loggedAt`: opcional. Definido quando o usuário disse que o encontro
  aconteceu, o que registrou uma nota de Encontro (kind `"met"`) em `date` para
  cada pessoa. Um encontro sem ele ainda vai acontecer, ou ainda não foi
  perguntado.

Excluir uma pessoa a tira de todos os encontros, e exclui um encontro que fica
sem ninguém. Um encontro que o usuário disse que não aconteceu é excluído.
Mesclar duas pessoas em Encontrar duplicados coloca a pessoa mantida nos
encontros da outra. Uma pessoa excluída sai também de `invites`; ao mesclar,
a pessoa mantida fica com o status da outra se não tiver um próprio naquele
encontro.

## Lembretes para combinar um encontro, e lembretes gerais

Um lembrete, do Lembrar de combinar, para entrar em contato com uma ou mais
pessoas em um dia para marcar um encontro cuja data ainda não se sabe, ou, com
`purpose` `"general"`, um lembrete único do Lembre-me para fazer algo a
respeito delas em um dia (Desejar feliz Natal a ela):

```
{
  "id": "7e2f3a4b-5c6d-4e7f-8a9b-0c1d2e3f4a5b",
  "personIds": ["0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11"],
  "remindOn": "2027-01-08",
  "note": "Dinner when she is back from Spain",
  "createdAt": "2026-12-19T10:00:00.000Z",
  "updatedAt": "2026-12-19T10:00:00.000Z"
}
```

- `personIds`: o `id` de cada pessoa do lembrete, pelo menos uma.
- `remindOn`: o dia do lembrete, como `YYYY-MM-DD`. Adiar uma semana o muda.
- `note`: texto opcional em um lembrete para combinar; em um geral, o que
  fazer (obrigatório, e é o título dele).
- `purpose`: `"general"` para um lembrete geral. Ausente significa um lembrete
  para combinar, como nos arquivos gravados antes de os lembretes gerais
  existirem; o app só o grava para um lembrete geral. Qualquer outro texto é
  mantido e lido como lembrete para combinar, então uma versão que não conhece
  lembretes gerais mostra um deles como lembrete para combinar (com a nota) em
  vez de perdê-lo.
- `createdAt`: quando foi adicionado, como um horário ISO 8601 em UTC.

Um lembrete para combinar segura os lembretes de contato das pessoas dele até o
dia seguinte a ele; um lembrete geral não. Feito, e Marcar o encontro (que
salva um encontro marcado no lugar dele), o excluem.
Excluir uma pessoa a tira de todos eles, e exclui um que fica sem ninguém;
mesclar duas pessoas em Encontrar duplicados coloca a pessoa mantida nos da
outra.

## Lápides

Uma lápide registra que um registro foi excluído, para que mesclar o arquivo em
outro dispositivo o exclua lá também.

```
{
  "table": "people",
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "deletedAt": "2026-12-18T09:30:00.000Z"
}
```

- `table`: a lista em que o registro estava: `"people"`, `"dates"`,
  `"notes"`, `"recs"`, `"facts"`, `"links"`, `"photos"`, `"tags"`,
  `"personTags"`, `"contactTypes"`, `"checkDismissals"`, `"plans"` ou
  `"arrangeReminders"`.
- `id`: o `id` que o registro tinha.
- `deletedAt`: quando foi excluído, como um horário ISO 8601 em UTC.

Excluir uma pessoa grava uma lápide para a pessoa e uma para cada uma das datas,
notas, recomendações, fatos fixados, vínculos, foto e registros `personTags` e
`checkDismissals` dela, e a tira dos encontros marcados e dos lembretes para
combinar (um que fica sem ninguém é excluído, com uma lápide). Remover uma foto
grava uma lápide para ela. Lápides com mais de 365 dias ficam fora do arquivo e
são esquecidas pelo dispositivo.

## O que a importação verifica

O FriendButlr verifica o arquivo inteiro antes de gravar qualquer coisa, e um
arquivo que falha é rejeitado por inteiro.

- `app` é `"friendbutlr"`, e `version` é `1`.
- `people`, `dates`, `notes` e `recs` são listas de objetos.
- Toda pessoa tem `id`, `name` e `createdAt` não vazios, e um `group`
  conhecido.
- Toda data tem `id`, `personId` e `label` não vazios, e `month` e `day`
  inteiros.
- Toda nota tem `id` e `personId` não vazios, um `kind` conhecido, um `text`
  que é um texto, um `withIds` que, se existir, é uma lista de textos não
  vazios, e uma `date` que é um dia real do calendário como
  `YYYY-MM-DD`. Um horário ISO 8601 completo é aceito e lido como o dia com que
  começa (`2024-05-01T09:00:00Z` é `2024-05-01`); qualquer outra coisa, como um
  texto vazio ou 30 de fevereiro, faz o arquivo falhar.
- Toda recomendação tem `id`, `personId` e `title` não vazios, e um `done` que
  é `true` ou `false`.
- `facts` e `links`, quando presentes, são listas de objetos.
- Todo fato fixado tem `id`, `personId`, `label` e `createdAt` não vazios, e um
  `text` que é um texto.
- Todo vínculo tem `id`, `fromId`, `toId`, `kind` e `createdAt` não vazios, e
  um `fromId` diferente do seu `toId`. Um vínculo cujo `kind` não está listado
  em Vínculos é pulado, e o resto do arquivo é importado.
- `photos`, quando presente, é uma lista de objetos. Toda foto tem um `id` não
  vazio, um `personId` igual a ele, e um `data` que é uma data URL em base64 de
  um dos tipos de imagem acima, com no máximo 100 KB de imagem. Um endereço da
  web é recusado: o FriendButlr nunca baixa uma imagem.
- `tags` e `personTags`, quando presentes, são listas de objetos. Toda etiqueta
  tem `id` e `name` não vazios (depois que vírgulas e pontos e vírgulas viram
  espaços) e, se tiver um `mergedInto`, ele não é vazio; todo registro
  `personTags` tem `id`, `personId` e `tagId` não vazios.
- `contactTypes`, quando presente, é uma lista de objetos, cada um com `id` e
  `name` não vazios e um `counts` que é `true` ou `false`.
- `checkDismissals`, quando presente, é uma lista de objetos, cada um com `id`,
  `personId` e `check` não vazios.
- `plans`, quando presente, é uma lista de objetos, cada um com `id` e
  `createdAt` não vazios, uma `date` que é um dia real do calendário como
  `YYYY-MM-DD`, um `personIds` que é uma lista não vazia de textos não vazios,
  um `time` que, se presente, é `HH:MM`, um `place` e uma `note` que, se
  presentes, são textos, um `loggedAt` não vazio, se presente, e um `invites`
  que, se presente, é um objeto cujos valores são textos.
- `arrangeReminders`, quando presente, é uma lista de objetos, cada um com `id`
  e `createdAt` não vazios, um `remindOn` que é um dia real do calendário como
  `YYYY-MM-DD`, um `personIds` que é uma lista não vazia de textos não vazios,
  uma `note` que, se presente, é um texto, e um `purpose` que, se presente, é
  um texto; quando é `"general"`, `note` precisa estar lá e não pode estar em
  branco.

- `tombstones`, quando presente, é uma lista de objetos, cada um com `table` e
  `id` não vazios.

Um `updatedAt` ou `deletedAt` que não é um horário ISO 8601 não faz o arquivo
falhar: o registro conta como o mais antigo, e a lápide é ignorada. Um que é
posterior ao relógio do dispositivo que importa é lido como o momento atual.

A importação não verifica se `month` e `day` estão dentro do intervalo, se um
`personId`, `fromId` ou `toId` corresponde a uma pessoa do arquivo, nem se os
campos opcionais têm o tipo certo. Campos extras são mantidos como estão.

## Como a importação mescla

Importar backup, e Celular e computador, mesclam o arquivo no dispositivo para
que os dois possam ter sido editados desde a última vez que se encontraram. Para
cada registro:

- A cópia com o `updatedAt` mais recente é mantida, inteira. Os campos não são
  mesclados um a um. Em caso de empate exato, a cópia do arquivo é mantida.
- Um registro que só um dos lados tem é mantido.
- Uma lápide exclui o registro, a menos que o `updatedAt` do registro seja
  posterior ao `deletedAt` da lápide. Nesse caso o registro fica e a lápide é
  descartada. As lápides são mantidas depois de uma mesclagem, para que um
  arquivo mais antigo que ainda tenha o registro não o traga de volta.
- Uma pessoa que fica dessa forma também mantém as datas, notas,
  recomendações, fatos fixados, vínculos e foto excluídos ao mesmo tempo.
- Um registro que aponta para uma pessoa que foi excluída (por `personId`,
  `fromId` ou `toId`) é excluído junto com ela. Um encontro marcado ou um
  lembrete para combinar é a exceção: uma pessoa excluída é tirada do
  `personIds` dele, e ele só é excluído quando não sobra ninguém.
- Duas pessoas têm no máximo um vínculo. Se cada lado tem um vínculo para as
  mesmas duas pessoas com um `id` diferente, o que tem o `updatedAt` mais
  recente é mantido, ou, em caso de empate, aquele cujo `id` vem primeiro na
  ordenação, e o outro é excluído.
- Duas etiquetas exibidas com o mesmo nome (ignorando maiúsculas e espaços
  extras) são uma só etiqueta. Cada lado pode criar a mesma etiqueta antes da
  primeira mesclagem, e uma renomeação pode cair em um nome que o outro lado
  usa. A etiqueta cujo `id` vem primeiro na ordenação é mantida, e a outra
  recebe um `mergedInto` apontando para ela, com data de um milissegundo
  depois do seu próprio `updatedAt`.
- Um registro `personTags` em uma etiqueta com `mergedInto` passa para a
  etiqueta no fim dessa cadeia: é excluído e substituído por um para a mesma
  pessoa e essa etiqueta. Se duas etiquetas apontam uma para a outra, aquela
  cujo `id` vem primeiro na ordenação perde o seu `mergedInto`.
- Um registro `personTags` cuja etiqueta foi excluída é excluído junto com
  ela, assim como uma nota vai junto com a sua pessoa.
- Os tipos de contato seguem as mesmas regras, e depois os tipos com o mesmo
  `name` (ignorando maiúsculas e espaços) viram um só. Um tipo que o usuário
  adicionou com o nome de um tipo do app se junta ao do app; senão, o tipo
  adicionado cujo `id` vem primeiro na ordenação é mantido e os outros são
  excluídos. As notas de um tipo excluído recebem o `id` do tipo mantido como
  `kind`. O tipo mantido é exibido se algum dos que se juntaram a ele era.

"Mais recente" é pelo relógio de cada dispositivo, então um dispositivo com o
relógio errado pode ganhar ou perder um conflito que não deveria.

## Como a restauração é diferente

Restaurar backup serve para recuperar algo excluído por engano, ou para um
dispositivo novo ou redefinido. Ele ignora as `tombstones` do arquivo, e um
registro do arquivo que foi excluído no dispositivo desde então volta com o seu
`updatedAt` definido para o momento da restauração, para que a próxima
mesclagem o leve ao outro dispositivo. Os registros que ainda estão no
dispositivo são mesclados como acima, e nada que foi adicionado depois do
backup é removido.

## Backups protegidos por senha

Com uma senha do backup definida, tanto os backups que você exporta quanto os
automáticos são gravados como um envelope: um arquivo JSON que contém o backup
comum acima, criptografado.

```
{
  "app": "friendbutlr",
  "format": "friendbutlr-encrypted-backup",
  "version": 1,
  "kdf": { "name": "PBKDF2", "hash": "SHA-256", "iterations": 600000, "salt": "<base64>" },
  "cipher": { "name": "AES-GCM", "iv": "<base64>" },
  "data": "<base64>"
}
```

- `format`: sempre `"friendbutlr-encrypted-backup"`. Um arquivo com este valor
  é um envelope, não um backup, e `version` é a versão do próprio envelope, o
  número `1`, separada da do backup.
- `kdf`: como a chave é gerada a partir da senha. `name` é `"PBKDF2"`, `hash` é
  `"SHA-256"`, `iterations` é o número de rodadas (600000 como gravado, e um
  leitor deve usar o valor do arquivo) e `salt` são 16 bytes aleatórios em
  base64. A senha é usada como UTF-8 depois da normalização Unicode NFKC, e a
  chave tem 256 bits.
- `cipher`: `name` é `"AES-GCM"` e `iv` são 12 bytes aleatórios em base64,
  novos para cada arquivo.
- `data`: o backup criptografado em base64. É o texto cifrado AES-256-GCM com
  a etiqueta de autenticação de 16 bytes no final, que é o que o WebCrypto
  retorna. Não há dados autenticados adicionais. Descriptografado, é o texto
  UTF-8 de um backup comum, exatamente como descrito nesta página.
- O base64 é o alfabeto padrão com preenchimento (RFC 4648, seção 4).

O salt é gerado quando a senha é definida e reutilizado em todo arquivo gravado
com essa senha. A senha em si nunca é guardada; o dispositivo guarda a chave
derivada para que os backups automáticos possam ser criptografados sem
perguntar.

Como a etiqueta de autenticação autentica os dados, uma senha errada e um
arquivo que foi alterado falham da mesma forma, e nada é importado. O
FriendButlr recusa um envelope com outro `version`, `kdf.name`, `kdf.hash` ou
`cipher.name`, um `iv` que não tem 12 bytes, ou `iterations` acima de
10.000.000.

Qualquer implementação de PBKDF2 e AES-GCM consegue abri-lo.

## Arquivos de sincronização criptografados

Com Criptografar o arquivo de sincronização ativado (Ajustes, Celular e
computador), o arquivo de sincronização `friendbutlr-sync.json`, e qualquer
cópia dele que um dispositivo grava ou envia, é o mesmo envelope de um backup
protegido por senha, feito com a senha própria do arquivo de sincronização em
vez da senha do backup. Ele abre com Importar backup e essa senha, como
qualquer backup protegido, e, descriptografado, é um arquivo de sincronização
comum.

O que muda é o salt. Todos os dispositivos que sincronizam guardam a mesma
chave: o primeiro dispositivo a criptografar gera o salt, e um dispositivo que
encontra um arquivo cujos `kdf.salt` e `kdf.iterations` não correspondem a
nenhuma chave que ele tenha pede a senha uma vez, gera a chave com o salt
desse arquivo e a guarda, gravando todos os arquivos seguintes com ela. Assim
os dispositivos acabam compartilhando um só salt, e cada um abre o arquivo do
outro sem perguntar. Trocar a senha gera um salt novo; cada um dos outros
dispositivos pede então a nova senha uma vez.

Um leitor não deve gravar por cima de `friendbutlr-sync.json` sem antes tê-lo
aberto e mesclado. O FriendButlr não grava nada enquanto o arquivo estiver
criptografado com uma senha que ele não tem ou que recebeu errada, então um
dispositivo sem a senha deixa o arquivo exatamente como está.

Um dispositivo que criptografa não mescla por conta própria um arquivo de
sincronização sem criptografia, nem uma cópia `friendbutlr-sync-*.json` sem
criptografia: qualquer pessoa que consiga gravar na pasta pode tê-lo colocado
lá, sem precisar da senha. Ele pergunta antes (Juntar, ou Deixar como está).
Juntar mescla o arquivo e grava o arquivo de sincronização criptografado de
novo; Deixar como está não mescla nada desses arquivos, não os remove e não
grava por cima de um `friendbutlr-sync.json` sem criptografia. Por isso,
desativar a criptografia significa desativá-la em cada dispositivo.

O servidor MCP (`mcp/`), quando recebe a senha, grava os seus arquivos
`friendbutlr-sync-ai-*.json` como envelopes com o salt do arquivo de
sincronização, para que o app os abra com a chave que guarda.

## Mudanças planejadas

Um trabalho em andamento vai ampliar este formato. Ele vai acrescentar a sua
própria seção a esta página quando for concluído.

- Uma senha opcional no arquivo de backup (issue 3).
