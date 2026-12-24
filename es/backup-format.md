---
title: Formato del archivo de copia de seguridad de FriendButlr
permalink: /es/backup-format/
lang: es
description: "The FriendButlr backup file format: one JSON file holding the whole notebook, described so it can be read without the app."
---

[English](../../backup-format/) · [Deutsch](../../de/backup-format/) · **Español** · [Français](../../fr/backup-format/) · [Português](../../pt/backup-format/)

# Formato del archivo de copia de seguridad de FriendButlr

> Esta página es una traducción. La versión en inglés es la oficial y esta
> traducción puede quedar desactualizada respecto a ella.

Una copia de seguridad de FriendButlr es un único archivo JSON que contiene todo
lo que hay en el cuaderno. Esta página lo describe para que los datos se puedan
leer sin FriendButlr, ya sea una persona u otro programa. Describe la versión 1
del formato, que es la que escribe FriendButlr 0.1.0.

## El archivo

- **Nombre**: `friendbutlr-backup-YYYY-MM-DD.json` para una copia de seguridad
  que exportas. Las copias de seguridad automáticas que se guardan en una
  carpeta (Ajustes, Copias de seguridad) se llaman
  `friendbutlr-auto-backup-YYYY-MM-DDTHH-MM-SSZ.json`, con la hora en UTC. Al
  importar no se comprueba el nombre.
  El archivo que pasa entre un teléfono y una computadora (Ajustes, Teléfono y
  computadora) tiene el mismo formato con el nombre fijo `friendbutlr-sync.json`.
  También se combinan las copias cuyo nombre es `friendbutlr-sync` seguido de
  cualquier cosa y `.json`. El servidor MCP (`mcp/`) escribe sus cambios como
  copias de ese tipo, `friendbutlr-sync-ai-<time>-<random>.json`, que contienen
  solo los registros que cambió y sus marcas de eliminación.
- **Codificación**: JSON en UTF-8, con sangría de dos espacios.
- **Sin cifrar, salvo que pongas una contraseña de las copias** (Ajustes, Copias
  de seguridad): en ese caso el archivo es el sobre descrito en "Copias de
  seguridad protegidas con contraseña", y el contenido que se describe a
  continuación es lo que va dentro. Sin contraseña, cualquiera que pueda abrir
  el archivo puede leerlo. El archivo `friendbutlr-sync.json` (y sus copias)
  no sigue la contraseña de las copias: solo se cifra cuando Cifrar el archivo
  de sincronización está activado, con su propia contraseña, como se describe
  en "Archivos de sincronización cifrados".
- **Completo**: todas las personas, fechas, notas, recomendaciones, datos
  fijados, vínculos entre personas, fotos, etiquetas y tipos de contacto que
  cambiaste o añadiste están en el archivo.
  Los ajustes que guarda el dispositivo, como si se permiten las
  notificaciones, no lo están.

## Nivel superior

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

- `app`: siempre `"friendbutlr"`.
- `version`: la versión del formato, el número `1`. FriendButlr rechaza un
  archivo con cualquier otro valor.
- `exportedAt`: cuándo se escribió el archivo, como hora ISO 8601 en UTC.
- `people`, `dates`, `notes`, `recs`: listas de los registros que se describen
  más abajo. Las cuatro deben estar presentes. Cualquiera de ellas puede estar
  vacía.
- `facts`, `links`: listas de los datos fijados y los vínculos que se describen
  más abajo. Los archivos escritos antes de que existieran no las incluyen, y
  FriendButlr lee esos archivos como si no tuvieran ninguno.
- `photos`: una lista de las fotos que se describen más abajo. Los archivos
  escritos antes de que existieran las fotos no la incluyen, y FriendButlr lee
  esos archivos como si no tuvieran ninguna.
- `tags`, `personTags`: listas de las etiquetas, y de qué persona lleva qué
  etiqueta, que se describen más abajo. Los archivos escritos antes de que
  existieran las etiquetas no las incluyen, y se leen como si no tuvieran
  ninguna.
- `contactTypes`: los tipos de contacto que se describen más abajo. Los
  archivos escritos antes de que existieran no la incluyen, y FriendButlr lee
  esos archivos como si solo tuvieran los tipos integrados.
- `checkDismissals`: las comprobaciones de Revisar datos que el usuario indicó
  que no se aplican a alguien, descritas más abajo. Los archivos escritos antes
  de que existieran no la incluyen, y se leen como si no tuvieran ninguna.
- `plans`: los encuentros planeados que se describen más abajo. Los archivos
  escritos antes de que existieran no la incluyen, y se leen como si no
  tuvieran ninguno. Una versión que no conoce los planes ignora la clave: ni
  los importa ni los elimina.
- `arrangeReminders`: los recordatorios para organizar un encuentro que se
  describen más abajo. Los archivos escritos antes de que existieran no la
  incluyen, y se leen como si no tuvieran ninguno. Una versión que no los
  conoce ignora la clave, igual que con los planes.

- `tombstones`: registros de eliminaciones, descritos más abajo. Los archivos
  escritos antes de que existieran no la incluyen, y FriendButlr lee esos
  archivos como si no tuvieran ninguna.

Cada registro tiene un `id`, un texto único dentro de su lista. FriendButlr
genera un UUID aleatorio. Las fechas, notas, recomendaciones y datos fijados
apuntan a su persona con `personId`.

Los campos marcados como opcionales se omiten del registro cuando no tienen
valor.

Cada registro de cada lista también puede llevar `updatedAt`: cuándo se cambió
por última vez en cualquier dispositivo, como hora ISO 8601 en UTC, por ejemplo
`"2026-12-18T09:30:00.000Z"`. FriendButlr lo pone en cada cambio. Se omite en
los ejemplos de abajo. Un registro que no lo tiene, como en los archivos
escritos antes de que existiera, cuenta como más antiguo que cualquier registro
que sí lo tenga.

## Personas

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

- `name`: texto, obligatorio, no vacío. El nombre completo tal como se muestra.
  Sigue siendo el nombre de referencia: las versiones anteriores al nombre y
  apellido separados solo leen este, y un lector que no conozca los campos de
  abajo puede ignorarlos.
- `firstName`, `lastName`: texto opcional, el nombre en dos partes. Se escriben
  junto con `name`, que entonces es siempre las dos partes unidas con un
  espacio (`"Ada" + "Example"` es `"Ada Example"`; cualquiera de las partes
  puede faltar, como en `"Cher"`). Los registros de versiones anteriores no
  tienen ninguna de las dos. Una versión anterior que cambia el nombre de
  alguien cambia `name` y deja las partes como estaban, así que un lector debe
  comprobar que las partes, recortadas y unidas, siguen siendo iguales a
  `name` (sin tener en cuenta los espacios repetidos); cuando no lo son, manda
  `name` y las partes se ignoran. Quien escribe nunca debe escribir partes que
  no formen `name`. Un registro sin partes utilizables no se reescribe al
  leerlo: la app ofrece una separación sugerida (Separar nombres) y solo la
  guarda cuando el usuario lo hace.
- `group`: uno de `"friends"`, `"family"`, `"colleagues"`, `"other"`. El grupo
  principal de la persona: define el color de su círculo y es el único grupo
  que lee una versión anterior.
- `extraGroups`: lista opcional de los otros grupos en los que también está la
  persona, con los mismos cuatro valores, en el orden de arriba. Nunca contiene
  el propio `group` ni tiene repeticiones; una persona que está en un solo
  grupo no tiene la clave `extraGroups`. Una persona está en un grupo cuando
  es su `group` o aparece en esta lista. La lectura es tolerante: un valor que
  no es una lista cuenta como ausente, y un grupo desconocido, una repetición
  o el propio `group` se descartan en lugar de rechazar el archivo. Los
  archivos escritos antes de que una persona pudiera estar en varios grupos no
  tienen ninguno. Una versión que no conoce la clave la conserva cuando
  combina o edita el registro (los registros se combinan enteros y una edición
  cambia solo los campos que establece), pero no la muestra; esa versión puede
  poner en `group` un grupo que ya aparece aquí, y un lector lo descarta de la
  lista como se indicó arriba. Combinar dos personas con Buscar duplicados de
  una versión anterior conserva solo los `extraGroups` de la persona que se
  mantiene.
- `phone`, `email`, `about`: texto opcional, guardado tal como se escribió.
- `address`: domicilio opcional, un objeto cuyas partes `line1`, `line2`,
  `city`, `region` (condado, estado o provincia), `postcode` y `country` son
  cada una texto opcional. Las partes vacías se omiten, y una persona sin
  dirección no tiene la clave `address`. Un archivo cuyo `address` no es un
  objeto, o tiene alguna de estas partes con algo que no es texto, se rechaza
  por estar dañado. Otras claves dentro de él se conservan y se ignoran. Los
  archivos escritos antes de que existieran las direcciones no tienen ninguna,
  y una versión que no conoce las direcciones conserva la clave cuando combina
  el registro, pero no la muestra.
- `timeZone`: texto opcional, la zona horaria donde vive la persona, como
  nombre IANA, por ejemplo `"Europe/London"` o `"America/New_York"`. La app
  ofrece las zonas que conoce el dispositivo y, a partir de ella, muestra la
  hora local de la persona; nunca busca una zona en internet. Una persona sin
  zona no tiene la clave `timeZone`. Un valor que no es texto, o que está
  vacío, se lee como ausente en lugar de rechazar el archivo. Un nombre que
  este dispositivo no conoce, por ejemplo de un dispositivo más nuevo, se
  conserva, pero no se muestra la hora local para él. Los archivos escritos
  antes de que existieran las zonas horarias no tienen ninguna, y una versión
  que no conoce la clave la conserva cuando combina o edita el registro, pero
  no la muestra.
- `cadenceDays`: número entero opcional, los días que el usuario quiere que
  pasen entre una conversación para ponerse al día y la siguiente. Si falta,
  no hay recordatorio para ponerte al día.
- `snoozedUntil`: fecha de calendario local opcional, `YYYY-MM-DD`. El
  recordatorio para ponerte al día se pospuso y no vence antes de esta fecha.
  No tiene efecto si el recordatorio de todos modos vencería más tarde.
  Anotar un contacto lo borra.
- `closeness`: opcional, qué tan cercano es el usuario a la persona, uno de
  `"inner"`, `"close"`, `"regular"`, `"wider"`, del más cercano al menos
  cercano. Si falta, significa que no se ha indicado. Es una etiqueta que eligió
  el usuario, no una puntuación, y no cambia `cadenceDays`. Un lector que
  encuentre un valor que no conoce debe tratarlo como no indicado.
- `pausedSince`: fecha de calendario local opcional, `YYYY-MM-DD`. Está
  presente mientras el usuario tiene pausados los recordatorios de esta
  persona: no se muestra ni se notifica ningún recordatorio para ponerte al
  día, digan lo que digan `cadenceDays` y `snoozedUntil`. Cualquier valor que
  no sea una fecha cuenta como no pausado.
- `pauseSilencesDates`: opcional, `true` o ausente. Mientras está en pausa,
  tampoco se muestran ni se notifican las fechas de la persona (cumpleaños y
  similares). Se ignora cuando la persona no está en pausa.
- `resumedOn`: fecha de calendario local opcional, `YYYY-MM-DD`, el día en que
  se reanudaron por última vez los recordatorios tras una pausa. El intervalo
  para ponerse al día cuenta desde este día cuando es posterior al último
  contacto, así que reanudar no hace que la persona quede con un contacto
  atrasado.
- `createdAt`: cuándo se añadió la persona, como hora ISO 8601 en UTC.

## Fechas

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

- `label`: texto, obligatorio, por ejemplo "Cumpleaños".
- `month`: número entero, de 1 a 12.
- `day`: número entero, de 1 a 31.
- `year`: número entero opcional. Se omite cuando no se conoce el año.
- `acknowledgedOn`: fecha local opcional, `YYYY-MM-DD`: el día de la vez que
  se marcó como vista en Próximos. Mientras coincida con el día en que la
  fecha cae la próxima vez, esa vez no aparece en Próximos; la del año
  siguiente ya no coincide, así que vuelve a aparecer. Los recordatorios, el
  widget e Imprimir fechas no la tienen en cuenta. Un valor que no es un día
  real como `YYYY-MM-DD` se descarta al importar, en lugar de rechazar el
  archivo.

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

- `date`: la fecha de calendario local de la conversación, como `YYYY-MM-DD`.
- `kind`: uno de `"call"`, `"met"`, `"message"`, `"caughtup"`, `"note"`.
  `"caughtup"` es un contacto anotado con el botón de un toque "Ya hablamos
  hoy". Todos los tipos excepto `"note"` cuentan como contacto para los
  recordatorios para ponerte al día.
- `text`: texto. Puede estar vacío.
- `withIds`: lista opcional de ids de personas: las demás personas que
  estaban, cuando la entrada se anotó para varias personas a la vez (Con otras
  personas, o Anotarlo en un encuentro planeado). Cada una tiene su propia
  nota con su propio `id`; esto solo permite que la app muestre "Con Anna y
  Ben". Eliminar a una persona la quita de aquí, pero puede seguir nombrando a
  alguien eliminado en otro dispositivo antes de sincronizar, que entonces no
  se muestra. Se omite cuando la entrada se anotó para una sola persona.

## Recomendaciones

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

- `title`: texto, obligatorio, no vacío.
- `category`: texto escrito por el usuario, por ejemplo "Libro". Puede estar
  vacío.
- `done`: `true` cuando el usuario la marcó como hecha; si no, `false`.
- `createdAt`: cuándo se añadió, como hora ISO 8601 en UTC.

## Datos fijados

```
{
  "id": "e7d6c5b4-a392-4817-9f6e-5d4c3b2a1f05",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "label": "Partner",
  "text": "Sam",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `label`: texto, obligatorio, no vacío, escrito por el usuario, por ejemplo
  "Pareja" o "Ideas de regalo". Hay una etiqueta integrada: Importar amigos de
  Facebook escribe `"Facebook friend since"`, siempre en inglés, y la app la
  muestra en su propio idioma.
- `text`: texto. FriendButlr no guarda un dato fijado con `text` vacío. Para
  `"Facebook friend since"` es el mes como `YYYY-MM` (por ejemplo `"2014-05"`),
  que se muestra como mes y año en el idioma de la app; cualquier otro texto
  bajo esa etiqueta se muestra tal como está escrito.
- `createdAt`: cuándo se fijó, como hora ISO 8601 en UTC. Los datos se muestran
  en este orden.

## Vínculos

Un vínculo une a dos personas del cuaderno. Hay un registro para la pareja, no
uno para cada persona.

```
{
  "id": "f8e7d6c5-b4a3-4928-8a7f-6e5d4c3b2a06",
  "fromId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "toId": "1c0a7d2f-5a6f-4d69-8e1f-3a2a6e2d8b12",
  "kind": "friend",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `fromId`, `toId`: el `id` de cada persona. Deben ser distintos.
- `kind`: uno de `"family"`, `"friend"`, `"colleague"`, `"knows"`, los mismos
  cuatro que los grupos. Son identificadores fijos, nunca se traducen. Todos
  los tipos son simétricos: el orden de `fromId` y `toId` no tiene ningún
  significado. `"family"` es cualquier familiar, `"friend"` un amigo,
  `"colleague"` alguien con quien trabaja o trabajó, y `"knows"` solo indica
  que las dos personas se conocen.
- Las versiones anteriores guardaban la relación familiar con más detalle:
  `"partner"`, `"parent"`, `"sibling"`, `"grandparent"`, `"auntUncle"` y
  `"cousin"` (para `"parent"`, `"grandparent"` y `"auntUncle"`, `fromId` era la
  persona mayor). Esta versión lee cada uno de ellos como `"family"` en
  cualquier lugar por donde lleguen vínculos (una importación, una
  restauración, una combinación, una carpeta de sincronización y el servidor
  MCP), y reescribe como `"family"` los que ya están en el dispositivo la
  primera vez que se abre, con un `updatedAt` nuevo. Así, el vínculo
  reescrito gana la combinación en un dispositivo que todavía tiene una
  versión anterior, que entonces lo muestra como otro familiar. Un archivo no
  debería contener estos tipos; nunca se vuelven a escribir.
- Un vínculo de cualquier otro `kind` se omite al importar, combinar y
  sincronizar, sin rechazarlo: lo creó una versión más nueva, y el resto del
  archivo se lee como siempre. El dispositivo que lo creó lo conserva, porque
  omitir un registro no es eliminarlo: solo una marca de eliminación elimina.
  Una versión que omite un vínculo también lo omite del archivo de
  sincronización que vuelve a escribir, así que el vínculo falta en ese
  archivo hasta que el dispositivo más nuevo vuelve a sincronizar y lo escribe
  de nuevo, y el dispositivo más nuevo, al combinar ese archivo, conserva su
  propia copia.
- `"friend"` es nuevo en esta versión. Las versiones anteriores omiten los
  vínculos de amistad como se indicó arriba, así que un dispositivo más
  antiguo en la misma carpeta de sincronización ni los muestra ni los elimina.
  Hay dos casos en los que sí cambia uno: eliminar a una persona en el
  dispositivo más antiguo elimina todos sus vínculos, incluidos los de
  amistad, como en cualquier dispositivo; y volver a vincular a las mismas dos
  personas en el dispositivo más antiguo, que no ve el vínculo de amistad,
  crea un segundo vínculo para la pareja, así que se conserva el más reciente
  de los dos (consulta la combinación) y el vínculo de amistad puede ser el
  que se elimine. `"colleague"` y `"knows"` también los conocen las versiones
  anteriores, y `"family"` todas las versiones que tienen vínculos de Otros
  familiares; una versión anterior sin ellos omite los vínculos `"family"` de
  la misma manera.
- La versión 0.1.0 no tiene vínculos e ignora `links` por completo. Las
  versiones sin publicar creadas entre ella y `"knows"`, que solo conocían
  `"partner"`, `"parent"` y `"sibling"`, rechazan como dañado un archivo que
  contenga cualquier otro tipo y no importan nada de él; al sincronizar a
  través de una carpeta, esas versiones dejan el archivo de la carpeta como
  está en lugar de sobrescribirlo.
- `createdAt`: cuándo se creó el vínculo, como hora ISO 8601 en UTC.

## Fotos

La foto de una persona, como máximo una por persona.

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "data": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD..."
}
```

- `id`: el `id` de la persona. El `id` de una foto es siempre el de su
  persona, así que si dos dispositivos añaden cada uno una foto de la misma
  persona, se conserva una, no dos.
- `personId`: el mismo valor que `id`.
- `data`: la imagen como URL de datos (RFC 2397) en base64. FriendButlr
  escribe un JPEG cuadrado de 256 por 256 píxeles como máximo, con calidad
  0.8, normalmente de unos 14 KB de imagen y 19 KB de texto, sin EXIF ni otros
  metadatos. Lee `image/jpeg`, `image/png`, `image/gif` e `image/webp`, de
  hasta 100 KB (102,400 bytes) de imagen.

Las fotos tienen su propia lista en lugar de un campo en la persona para que
una foto añadida en un dispositivo y, por ejemplo, un número de teléfono
cambiado en otro sobrevivan ambos a una combinación (los registros se combinan
enteros, consulta más abajo). Una copia de seguridad de 150 personas que tienen
todas foto ocupa unos 2.9 MB, frente a unos 45 KB sin fotos.

## Etiquetas

Una etiqueta es un nombre que inventa el usuario, como "Coro", y que se pone a
cualquier cantidad de personas además de su grupo. Hay un registro por
etiqueta en `tags`, y un registro por cada persona que lleva una etiqueta en
`personTags`.

```
{
  "id": "9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07",
  "name": "Choir",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `name`: texto, obligatorio, no vacío. Dos etiquetas visibles nunca tienen el
  mismo nombre, sin tener en cuenta mayúsculas ni espacios de más. Un nombre
  nunca contiene una coma ni un punto y coma: la importación los convierte en
  espacios, y un nombre que queda vacío hace que el archivo falle.
- `createdAt`: cuándo se creó la etiqueta, como hora ISO 8601 en UTC.
- `mergedInto`: opcional, el `id` de otra etiqueta. La etiqueta se unió a esa
  otra (se le cambió el nombre por el suyo, o se creó el mismo nombre en dos
  dispositivos) y ya no se muestra. Se conserva para que, si un dispositivo
  todavía etiqueta personas con ella, esas etiquetas pasen a la otra cuando
  los dos se combinen.

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11|9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "tagId": "9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07"
}
```

- `personId`: el `id` de la persona.
- `tagId`: el `id` de la etiqueta.
- `id`: el `personId` y el `tagId` unidos por `|`, así que una persona lleva
  una etiqueta como máximo una vez, en todos los dispositivos.

Cambiar el nombre de una etiqueta cambia solo su registro en `tags`. Eliminar
una etiqueta la elimina a ella, sus registros en `personTags` y las etiquetas
unidas a ella, y no elimina a nadie.

## Tipos de contacto

Los tipos de entrada integrados no necesitan registro. Solo aparece un
registro cuando el usuario cambia el nombre de un tipo integrado o lo oculta,
o añade un tipo propio, así que un cuaderno cuyos tipos nunca se cambiaron
tiene `contactTypes` vacío.

```
{
  "id": "type:9a4c2e71-3b5d-4f08-a6e2-1d7b8c0f5e33",
  "name": "Video call",
  "counts": true,
  "hidden": true,
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `id`: para un tipo integrado, su `kind` (por ejemplo `"call"`). Para un tipo
  que añadió el usuario, `"type:"` seguido de un UUID aleatorio. El id nunca
  contiene el nombre, así que el nombre anterior de un tipo renombrado no se
  guarda en ningún lugar.
- `name`: el nombre que se muestra, obligatorio, no vacío, de 40 caracteres
  como máximo. Para un tipo integrado al que el usuario no le cambió el nombre
  (por ejemplo, solo lo ocultó) es el nombre en inglés del tipo (`"Call"`,
  `"Met up"`, `"Message"`, `"Caught up"`, `"Note"`), sea cual sea el idioma de
  la app; la app lo muestra en su propio idioma (Llamada, Nos vimos, Mensaje,
  Ya hablamos, Nota).
- `counts`: `true` si una entrada de este tipo cuenta como contacto para los
  recordatorios para ponerte al día. Para un tipo integrado se ignora: esos
  mantienen su respuesta habitual.
- `hidden`: opcional, `true` cuando el tipo no se ofrece al anotar. Los tipos
  se ocultan en lugar de eliminarse, así que las entradas que usan uno
  conservan su nombre y su `counts`.
- `createdAt`: cuándo se creó el registro, como hora ISO 8601 en UTC. Los
  tipos añadidos aparecen en este orden.

## Comprobaciones descartadas

Revisar datos muestra a las personas sin cumpleaños, sin correo electrónico,
sin número de teléfono, sin domicilio o sin vínculo con nadie más. Cuando el
usuario indica que una de esas comprobaciones no se aplica a alguien (un
abuelo que no usa correo electrónico), se guarda como un registro:

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11|email",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "check": "email"
}
```

- `personId`: el `id` de la persona.
- `check`: qué comprobación, una de `"birthday"`, `"email"`, `"phone"`,
  `"address"` o `"links"`. Una comprobación que esta versión no conoce se
  conserva y se ignora.
- `id`: el `personId` y el `check` unidos por `|`, así que la misma elección
  hecha en dos dispositivos es un solo registro.

Deshacer la elección elimina el registro, lo que escribe una marca de
eliminación. Combinar dos personas en Buscar duplicados pasa los registros de
la otra persona a la persona que se mantiene.

## Encuentros planeados

Un encuentro que el usuario planea tener con una o más personas:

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

- `date`: el día, como `YYYY-MM-DD`.
- `time`: opcional, la hora local como `HH:MM`.
- `personIds`: el `id` de cada persona del plan, al menos una.
- `place`, `note`: texto opcional.
- `invites`: opcional, la lista de invitados, llevada a mano: el estado de
  cada persona bajo su `id`, uno de `"invited"` (invitación enviada, sin
  respuesta aún), `"coming"` (viene), `"maybe"` (quizá) o `"declined"` (no
  puede). Quien no tiene entrada está sin invitar aún. Solo aparecen personas
  de `personIds`. Un plan sin este campo, o en el que nadie tiene estado, es
  un plan sencillo. Un estado que esta versión no conoce (de una posterior) se
  conserva y se lee como ninguno. Las versiones de antes de las listas de
  invitados ignoran el campo. Con lista de invitados, Anotarlo anota la nota
  `"met"` solo para quienes tienen `"coming"`, y para quienes tienen
  `"maybe"` si el usuario indica que también fueron.
- `createdAt`: cuándo se añadió, como hora ISO 8601 en UTC.
- `loggedAt`: opcional. Se pone cuando el usuario indicó que el encuentro se
  hizo, lo que anotó una nota Nos vimos (tipo `"met"`) en `date` para cada
  persona. Un plan sin este campo todavía está por llegar, o aún no se ha
  preguntado por él.

Eliminar a una persona la quita de todos los planes, y elimina un plan que se
queda sin nadie. Un plan que el usuario indicó que no se hizo se elimina.
Combinar dos personas en Buscar duplicados pone a la persona que se mantiene
en los planes de la otra persona. Una persona eliminada sale también de
`invites`; al combinar, la persona que se mantiene toma el estado de la otra
si no tiene uno propio en ese plan.

## Recordatorios para organizar un encuentro y recordatorios generales

Un recordatorio, creado con Recordarme organizar, para ponerse en contacto con
una o más personas en un día determinado y fijar un encuentro cuya fecha
todavía no se conoce, o, con `purpose` `"general"`, un recordatorio único
creado con Recuérdame para hacer algo relacionado con ellas en un día
determinado (Felicitarla por Navidad):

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

- `personIds`: el `id` de cada persona incluida, al menos una.
- `remindOn`: el día del recordatorio, como `YYYY-MM-DD`. Posponer una semana
  lo cambia.
- `note`: texto opcional en un recordatorio para organizar; en uno general, lo
  que hay que hacer (obligatorio, y es lo que se usa como título).
- `purpose`: `"general"` para un recordatorio general. Si falta, es un
  recordatorio para organizar, como en los archivos escritos antes de que
  existieran los recordatorios generales; la app solo lo escribe para uno
  general. Cualquier otro texto se conserva y se lee como recordatorio para
  organizar, así que una versión que no conoce los recordatorios generales
  muestra uno como recordatorio para organizar (con su nota) en lugar de
  perderlo.
- `createdAt`: cuándo se añadió, como hora ISO 8601 en UTC.

Un recordatorio para organizar retiene los recordatorios para ponerte al día
de sus personas hasta el día siguiente; un recordatorio general no. Hecho, y
Planear el encuentro (que guarda un plan en su lugar), lo eliminan.
Eliminar a una persona la quita de todos ellos, y elimina el que se queda sin
nadie; combinar dos personas en Buscar duplicados pone a la persona que se
mantiene en los de la otra persona.

## Marcas de eliminación

Una marca de eliminación (en inglés, *tombstone*) registra que se eliminó un
registro, para que al combinar el archivo en otro dispositivo también se
elimine allí.

```
{
  "table": "people",
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "deletedAt": "2026-12-18T09:30:00.000Z"
}
```

- `table`: la lista en la que estaba el registro: `"people"`, `"dates"`,
  `"notes"`, `"recs"`, `"facts"`, `"links"`, `"photos"`, `"tags"`,
  `"personTags"`, `"contactTypes"`, `"checkDismissals"`, `"plans"` o
  `"arrangeReminders"`.
- `id`: el `id` que tenía el registro.
- `deletedAt`: cuándo se eliminó, como hora ISO 8601 en UTC.

Eliminar a una persona escribe una marca de eliminación para la persona y una
para cada una de sus fechas, notas, recomendaciones, datos fijados, vínculos,
foto y registros de `personTags` y `checkDismissals`, y la quita de sus planes
y recordatorios para organizar (el que se queda sin nadie se elimina, con una
marca de eliminación). Quitar una foto escribe una marca de eliminación para
ella. Las marcas de eliminación de más de 365 días se omiten del archivo y el
dispositivo las olvida.

## Qué comprueba la importación

FriendButlr comprueba todo el archivo antes de escribir nada, y un archivo que
no pasa la comprobación se rechaza entero.

- `app` es `"friendbutlr"`, y `version` es `1`.
- `people`, `dates`, `notes` y `recs` son listas de objetos.
- Cada persona tiene `id`, `name` y `createdAt` no vacíos, y un `group`
  conocido.
- Cada fecha tiene `id`, `personId` y `label` no vacíos, y `month` y `day`
  que son números enteros.
- Cada nota tiene `id` y `personId` no vacíos, un `kind` conocido, un `text`
  que es un texto, un `withIds` que, si está presente, es una lista de textos
  no vacíos, y una `date` que es un día real del calendario como
  `YYYY-MM-DD`. Se acepta una hora ISO 8601 completa, que se lee como el día
  con el que empieza (`2024-05-01T09:00:00Z` es `2024-05-01`); cualquier otra
  cosa, como un texto vacío o el 30 de febrero, hace que el archivo falle.
- Cada recomendación tiene `id`, `personId` y `title` no vacíos, y un `done`
  que es `true` o `false`.
- `facts` y `links`, cuando están presentes, son listas de objetos.
- Cada dato fijado tiene `id`, `personId`, `label` y `createdAt` no vacíos, y
  un `text` que es un texto.
- Cada vínculo tiene `id`, `fromId`, `toId`, `kind` y `createdAt` no vacíos, y
  un `fromId` distinto de su `toId`. Un vínculo cuyo `kind` no es uno de los
  que aparecen en Vínculos se omite, y se importa el resto del archivo.
- `photos`, cuando está presente, es una lista de objetos. Cada foto tiene un
  `id` no vacío, un `personId` igual a él y un `data` que es una URL de datos
  en base64 de uno de los tipos de imagen de arriba, con 100 KB de imagen como
  máximo. Se rechaza una dirección web: FriendButlr nunca descarga una imagen.
- `tags` y `personTags`, cuando están presentes, son listas de objetos. Cada
  etiqueta tiene `id` y `name` no vacíos (después de convertir las comas y los
  puntos y coma en espacios) y, si tiene `mergedInto`, uno no vacío; cada
  registro de `personTags` tiene `id`, `personId` y `tagId` no vacíos.
- `contactTypes`, cuando está presente, es una lista de objetos, cada uno con
  `id` y `name` no vacíos y un `counts` que es `true` o `false`.
- `checkDismissals`, cuando está presente, es una lista de objetos, cada uno
  con `id`, `personId` y `check` no vacíos.
- `plans`, cuando está presente, es una lista de objetos, cada uno con `id` y
  `createdAt` no vacíos, una `date` que es un día real del calendario como
  `YYYY-MM-DD`, un `personIds` que es una lista no vacía de textos no vacíos,
  un `time` que, si está presente, es `HH:MM`, un `place` y una `note` que, si
  están presentes, son textos, un `loggedAt` no vacío si está presente, y un
  `invites` que, si está presente, es un objeto cuyos valores son textos.
- `arrangeReminders`, cuando está presente, es una lista de objetos, cada uno
  con `id` y `createdAt` no vacíos, un `remindOn` que es un día real del
  calendario como `YYYY-MM-DD`, un `personIds` que es una lista no vacía de
  textos no vacíos, una `note` que, si está presente, es un texto, y un
  `purpose` que, si está presente, es un texto; cuando es `"general"`, `note`
  debe estar presente y no estar en blanco.

- `tombstones`, cuando está presente, es una lista de objetos, cada uno con
  `table` e `id` no vacíos.

Un `updatedAt` o `deletedAt` que no es una hora ISO 8601 no hace que el
archivo falle: el registro cuenta como el más antiguo, y la marca de
eliminación se ignora. Uno que es posterior a la hora del reloj del
dispositivo que importa se lee como la hora actual.

La importación no comprueba que `month` y `day` estén dentro del rango, que un
`personId`, `fromId` o `toId` corresponda a una persona del archivo, ni que
los campos opcionales tengan el tipo correcto.
Los campos adicionales se conservan tal como están.

## Cómo combina la importación

Importar copia de seguridad, y Teléfono y computadora, combinan el archivo con
el dispositivo, de modo que ambos pueden haberse editado desde la última vez
que coincidieron. Para cada registro:

- Se conserva, entera, la copia con el `updatedAt` más reciente. Los campos no
  se combinan uno por uno. En caso de empate exacto se conserva la copia del
  archivo.
- Se conserva un registro que solo tiene uno de los dos lados.
- Una marca de eliminación elimina el registro, a menos que el `updatedAt` del
  registro sea posterior al `deletedAt` de la marca. En ese caso el registro
  se queda y la marca se descarta. Las marcas de eliminación se conservan
  después de una combinación, para que un archivo más antiguo que todavía
  contiene el registro no lo haga volver.
- Una persona que se queda de esa manera también conserva las fechas, notas,
  recomendaciones, datos fijados, vínculos y foto que se eliminaron al mismo
  tiempo.
- Un registro que apunta a una persona que se eliminó (mediante `personId`,
  `fromId` o `toId`) se elimina con ella. Un plan o un recordatorio para
  organizar es la excepción: la persona eliminada se quita de su `personIds`,
  y solo se elimina cuando no queda nadie en él.
- Dos personas tienen como máximo un vínculo. Si cada lado tiene un vínculo
  para las mismas dos personas con un `id` distinto, se conserva el que tiene
  el `updatedAt` más reciente, o, en caso de empate, aquel cuyo `id` va
  primero al ordenarlos, y el otro se elimina.
- Dos etiquetas visibles con el mismo nombre (sin tener en cuenta mayúsculas
  ni espacios de más) son una sola etiqueta. Cada lado puede crear la misma
  etiqueta antes de la primera combinación, y un cambio de nombre puede
  coincidir con un nombre que usa el otro lado. Se conserva la etiqueta cuyo
  `id` va primero al ordenarlos, y la otra recibe un `mergedInto` que la
  nombra, con fecha un milisegundo posterior a su propio `updatedAt`.
- Un registro de `personTags` sobre una etiqueta con `mergedInto` se pasa a la
  etiqueta del final de esa cadena: se elimina y se sustituye por uno para la
  misma persona y esa etiqueta. Si dos etiquetas se nombran la una a la otra,
  la que tiene el `id` que va primero al ordenarlos pierde su `mergedInto`.
- Un registro de `personTags` cuya etiqueta se eliminó se elimina con ella,
  igual que una nota se va con su persona.
- Los tipos de contacto siguen las mismas reglas, y después los tipos con el
  mismo `name` (sin tener en cuenta mayúsculas ni espacios) pasan a ser uno.
  Un tipo que el usuario añadió con el nombre de un tipo integrado se une al
  integrado; si no, se conserva el tipo añadido cuyo `id` va primero al
  ordenarlos y los demás se eliminan. Las notas de un tipo eliminado reciben
  el `id` del tipo conservado como su `kind`. El tipo conservado se muestra si
  se mostraba alguno de los que se unieron a él.

"Más reciente" se mide con el reloj de cada dispositivo, así que un
dispositivo con la hora equivocada puede ganar o perder un conflicto que no
debería.

## En qué se diferencia la restauración

Restaurar desde una copia sirve para recuperar algo que se eliminó por error,
o para un dispositivo nuevo o restablecido. Ignora las `tombstones` del
archivo, y un registro del archivo que se eliminó después en el dispositivo
vuelve con su `updatedAt` puesto en la hora de la restauración, para que la
siguiente combinación lo lleve al otro dispositivo. Los registros que siguen
en el dispositivo se combinan como se indicó arriba, y no se quita nada de lo
que se añadió después de la copia de seguridad.

## Copias de seguridad protegidas con contraseña

Con una contraseña de las copias configurada, tanto las copias de seguridad
que exportas como las automáticas se escriben como un sobre: un archivo JSON
que contiene la copia de seguridad normal descrita arriba, cifrada.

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

- `format`: siempre `"friendbutlr-encrypted-backup"`. Un archivo con este
  valor es un sobre, no una copia de seguridad, y `version` es la versión
  propia del sobre, el número `1`, independiente de la de la copia de
  seguridad.
- `kdf`: cómo se obtiene la clave a partir de la contraseña. `name` es
  `"PBKDF2"`, `hash` es `"SHA-256"`, `iterations` es el número de rondas
  (600000 tal como se escribe, y un lector debe usar el valor del archivo) y
  `salt` son 16 bytes aleatorios en base64. La contraseña se toma como UTF-8
  después de la normalización Unicode NFKC, y la clave es de 256 bits.
- `cipher`: `name` es `"AES-GCM"` e `iv` son 12 bytes aleatorios en base64,
  nuevos para cada archivo.
- `data`: la copia de seguridad cifrada en base64. Es el texto cifrado
  AES-256-GCM con la etiqueta de autenticación de 16 bytes añadida al final,
  que es lo que devuelve WebCrypto. No hay datos autenticados adicionales. Una
  vez descifrado, es el texto UTF-8 de una copia de seguridad normal,
  exactamente como se describe en esta página.
- Base64 es el alfabeto estándar con relleno (RFC 4648, sección 4).

La sal se crea cuando se configura la contraseña y se reutiliza para cada
archivo escrito con esa contraseña. La contraseña en sí nunca se guarda; el
dispositivo conserva la clave derivada para poder cifrar las copias de
seguridad automáticas sin preguntar.

Como la etiqueta autentica los datos, una contraseña incorrecta y un archivo
que se modificó fallan de la misma manera, y no se importa nada. FriendButlr
rechaza un sobre con otro `version`, `kdf.name`, `kdf.hash` o `cipher.name`,
un `iv` que no tenga 12 bytes, o `iterations` por encima de 10,000,000.

Cualquier implementación de PBKDF2 y AES-GCM puede abrirlo.

## Archivos de sincronización cifrados

Con Cifrar el archivo de sincronización activado (Ajustes, Teléfono y
computadora), el archivo de sincronización `friendbutlr-sync.json`, y cualquier
copia de él que un dispositivo escriba o envíe, es el mismo sobre que una copia
de seguridad protegida con contraseña, hecho con la contraseña propia del
archivo de sincronización en lugar de la contraseña de las copias. Se abre con
Importar copia de seguridad y esa contraseña como cualquier copia protegida, y
una vez descifrado es un archivo de sincronización normal.

Lo que cambia es la sal. Todos los dispositivos que sincronizan conservan la
misma clave: el primer dispositivo que cifra crea la sal, y un dispositivo que
encuentra un archivo cuyos `kdf.salt` y `kdf.iterations` no corresponden a
ninguna clave que tenga pide la contraseña una vez, crea la clave con la sal de
ese archivo y la conserva, y escribe con ella todos los archivos siguientes.
Así los dispositivos acaban compartiendo una sola sal, y cada uno abre el
archivo del otro sin preguntar. Cambiar la contraseña crea una sal nueva;
entonces cada uno de los otros dispositivos pide la nueva contraseña una vez.

Un lector no debe escribir encima de `friendbutlr-sync.json` salvo que antes lo
haya abierto y combinado. FriendButlr no escribe nada mientras el archivo esté
cifrado con una contraseña que no tiene o que se le dio mal, así que un
dispositivo sin la contraseña deja el archivo exactamente como está.

Un dispositivo que cifra no combina por su cuenta un archivo de sincronización
sin cifrar, ni una copia `friendbutlr-sync-*.json` sin cifrar: cualquiera que
pueda escribir en la carpeta podría haberlo puesto ahí, sin necesitar la
contraseña. Primero pregunta (Combinarlo o Dejarlo). Combinarlo combina el
archivo y vuelve a escribir cifrado el archivo de sincronización; Dejarlo no
combina nada de esos archivos, no los quita y no escribe encima de un
`friendbutlr-sync.json` sin cifrar. Por eso, desactivar el cifrado significa
desactivarlo en cada dispositivo.

El servidor MCP (`mcp/`), si se le da la contraseña, escribe sus archivos
`friendbutlr-sync-ai-*.json` como sobres con la sal del archivo de
sincronización, así que la app los abre con la clave que conserva.

## Cambios previstos

Hay un trabajo en curso que ampliará este formato. Añadirá su propia sección a
esta página cuando esté listo.

- Una contraseña opcional en el archivo de copia de seguridad (issue 3).
