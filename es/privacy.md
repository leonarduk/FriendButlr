---
title: Política de privacidad de FriendButlr
permalink: /es/privacy/
lang: es
description: "FriendButlr's privacy policy: no account, no FriendButlr server, no analytics or advertising. Your notebook stays on your device."
---

[English](../../privacy/) · [Deutsch](../../de/privacy/) · **Español** · [Français](../../fr/privacy/) · [Português](../../pt/privacy/)

# Política de privacidad de FriendButlr

> Esta es una traducción. Si hay alguna diferencia, lo que vale es la versión
> en inglés, y puede que esta traducción todavía no recoja sus últimos cambios.

Última actualización: 24 de diciembre de 2026. Describe FriendButlr 0.2.3.

## La privacidad de un vistazo

- Sin cuenta y sin servidor de FriendButlr.
- Sin estadísticas de uso, sin publicidad y sin informes de fallos.
- El propio código de la app no hace ninguna conexión a internet. Una copia de
  una tienda de apps pregunta a esa tienda si la has comprado, y el precio.
- Tu cuaderno se queda en tu dispositivo. Algo sale de él solo cuando tú lo
  envías: cuando exportas una copia de seguridad o un archivo de
  sincronización, o cuando pulsas un botón como Llamada o Abrir en mapas.
  La copia de seguridad del propio dispositivo también puede incluirlo.

Cómo comprobarlo tú mismo, en lugar de fiarte de nuestra palabra:

- Lee [los permisos de Android](#permisos-en-android): aparecen
  todos los que declara la app, con el motivo de cada uno.
- Abre un archivo de copia de seguridad. Salvo que hayas puesto una
  contraseña de las copias, es JSON sin cifrar, en
  [un formato documentado](../backup-format/).
- Desconecta la red (modo avión) y usa la app de Android o la de Windows.
  Sigue funcionando, porque no necesita ningún servidor.
- Por ahora el código fuente no es público, así que todavía no puedes
  leerlo tú mismo.

La política completa que sigue es la que vale; cada punto de arriba se
explica en ella.

## Resumen

FriendButlr guarda tu cuaderno en el dispositivo en el que lo usas. No hay cuenta
ni servidor de FriendButlr. FriendButlr no incluye estadísticas de uso, publicidad ni
informes de fallos, y nada de su código envía tus datos a ningún sitio. Tus datos
salen del dispositivo solo cuando exportas un archivo de copia de seguridad y tú
mismo lo envías a algún lugar, o cuando la copia de seguridad del propio
dispositivo los incluye (consulta "Copia de seguridad del sistema Android").

## Qué guarda FriendButlr

Solo lo que tú escribes o importas:

- Personas: el nombre (con nombre de pila y apellido), el grupo (y cualquier otro grupo en el que también estén) y, si los añades, un número de teléfono, una dirección de correo,
  una dirección de casa, la zona horaria donde viven,
  notas libres sobre la persona, lo cercana que es para ti (un nivel que eliges tú)
  y cada cuánto quieres ponerte al día con ella.
  También se guarda con ella si has pausado o pospuesto sus recordatorios, y
  desde cuándo.
- Fechas para recordar de cada persona, como los cumpleaños. Cuando marcas una
  como vista en Próximos, se guarda el día con ella.
- Tu registro de llamadas, encuentros, mensajes y notas de cada persona,
  incluido el texto que hayas dictado (consulta "Dictar una nota"). Las
  grabaciones no se guardan.
- Las recomendaciones que te hizo cada persona.
- Los datos que fijas a una persona, como el nombre de su pareja o una idea
  de regalo.
- Los vínculos que creas entre dos personas: que son familia, amigos o (ex)compañeros, o
  que se conocen.
- Una foto de una persona, si la añades o si viene en un archivo de contactos
  que importas.
- Las etiquetas que inventas y pones a las personas, como un coro o una calle.
  Se guardan con el resto del cuaderno, van en las copias de seguridad y se
  escriben en los archivos de contactos que exportas (vCard y CSV) junto con
  el grupo.
- Los tipos de contacto que añades o a los que cambias el nombre para ese
  registro, como "Videollamada", y si cada uno cuenta como estar en contacto.
  Se guardan y se incluyen en las copias igual que el resto del cuaderno.
- Qué datos marcaste como no necesarios para alguien en Revisar datos, como
  no tener correo para una persona que no lo usa. Se guardan y se incluyen en
  las copias igual que el resto del cuaderno.
- Los encuentros que planeas: la fecha y, si los añades, la hora, el lugar y
  una nota, y quién va a ir, con, si llevas una lista de invitados, si has
  invitado a cada persona y qué respondió (lo escribes tú: no se les envía
  nada). Se guardan y se incluyen en las copias igual que el resto del
  cuaderno. Ese día, el recordatorio muestra los nombres y el
  lugar, salvo que el bloqueo de la app esté activado.
  Añadir al calendario pone un plan en un archivo de calendario (consulta
  Copias de seguridad y exportación).
- Recordatorios para organizar un encuentro (Recordarme organizar) y
  recordatorios generales sobre alguien (Recuérdame, como Desearle feliz
  Navidad): de quién se trata, el día en que quieres que te lo recuerde y una
  nota (opcional en un recordatorio para organizar; en uno general, lo que
  tienes que hacer). Se guardan y se incluyen en las copias igual que el resto
  del cuaderno. Ese día, el recordatorio muestra los nombres y la nota, salvo
  que el bloqueo de la app esté activado. Añadir al calendario en Próximos
  pone uno en un archivo de calendario (consulta Copias de seguridad y
  exportación); la exportación de Fechas no los incluye.

En un navegador y en la app de Windows, FriendButlr también guarda la fecha en que
te mostró recordatorios por última vez, para mostrártelos una vez al día.
También recuerda cómo ordenaste la lista de Personas la última vez, y si dejaste
abierto su panel de Filtros, solo en ese dispositivo.
En todos los dispositivos guarda el día en que se abrió la app por última vez (y
el anterior), solo en ese dispositivo, para que, después de un tiempo sin
usarla, Próximos empiece con unas pocas personas en lugar de con todas; esto no
va en las copias de seguridad y no se sincroniza.
También guarda el día en que se restauró o importó una copia por última vez en
ese dispositivo, para que lo que trae no se tome como una vuelta después de un
tiempo fuera, y cuándo se usó la app por primera vez en ese dispositivo, para
que el aviso de hacer una copia cuente desde entonces; ambos se quedan solo en
ese dispositivo, no van en las copias de seguridad y no se sincronizan.
Si eliges un idioma en Ajustes, recuerda esa elección, solo en ese dispositivo;
si no, usa el idioma que tenga configurado el dispositivo. Todas las
traducciones de la app forman parte de la app: no se descarga ninguna.
Si eliges un tamaño del texto en Ajustes, recuerda esa elección de la misma
forma, solo en ese dispositivo; no va en las copias de seguridad y no se
sincroniza.
La búsqueda se hace en el dispositivo, sobre el cuaderno que ya está ahí; lo que
buscas no se guarda ni se envía a ningún sitio.

Si activas el bloqueo de la app, FriendButlr guarda su configuración en el mismo
almacenamiento local que el resto de la app: un hash unidireccional con sal de tu
PIN (nunca el PIN en sí), cuánto tiempo pasa antes de que se bloquee, si el
desbloqueo biométrico está activado, un identificador de la credencial de
Windows Hello o del navegador si usas una, y el número de PIN incorrectos
recientes. Nada de esto forma parte de los archivos de copia de seguridad.
FriendButlr nunca ve ni guarda tu huella ni tu cara; el dispositivo las comprueba y
le dice a FriendButlr sí o no.

## Dónde se guarda

- **En un navegador, o instalada desde un navegador**: en el almacenamiento de ese
  navegador para el sitio desde el que se sirve FriendButlr.
- **App de Android**: en el almacenamiento privado de la app en el teléfono.
- **App de Windows**: en tu perfil de usuario de Windows, en `%APPDATA%\FriendButlr`.

FriendButlr no cifra estos datos por su cuenta. Los protege lo mismo que protege
el dispositivo: su bloqueo de pantalla, el cifrado de su disco y tu cuenta de
usuario.

Un navegador puede borrar el almacenamiento de un sitio cuando borras tus datos
de navegación, y algunos navegadores lo hacen con los sitios que llevan un
tiempo sin abrirse. Exporta una copia de seguridad si tu cuaderno te importa.

## Cuentas, servidores y estadísticas

No hay. FriendButlr no tiene inicio de sesión, ni un servidor que reciba datos, ni
código de estadísticas, publicidad, informes de fallos o seguimiento. Las
personas que hacen FriendButlr no pueden ver tu cuaderno y no podrían dárselo a
nadie.

FriendButlr es de pago tras una prueba gratuita. Una copia de Google Play o de
Microsoft Store pregunta a esa tienda si has comprado la versión completa, y
su precio: al abrirse, cuando abres Ajustes, y cuando pulsas Comprar o
Restaurar compra. La tienda responde desde
tu propia cuenta de la tienda, según su propia política de privacidad.
FriendButlr no envía nada más con la pregunta, ni nada de tu cuaderno. Una
copia que no viene de una tienda no pregunta nada. El día en que empezó la
prueba, y si se encontró una compra, se guardan solo en el dispositivo, y no
están en las copias de seguridad ni en el archivo de sincronización.

En la copia de Microsoft Store, FriendButlr pregunta a Windows, y Windows
pregunta a Microsoft por internet, con la cuenta de Microsoft que usas en la
tienda. Pagas en la ventana de la propia tienda. FriendButlr solo sabe si la
compra se completó: nunca ve tu nombre, tu cuenta ni cómo has pagado.

## Conexiones de red

El propio código de FriendButlr no hace ninguna conexión a internet. El software
dentro del que funciona sí hace algunas:

- **En un navegador**: el navegador descarga los archivos de la app desde el
  sitio que la aloja, y comprueba en ese sitio si hay una versión más nueva
  cuando abres la app. El sitio ve lo mismo que ve cualquier página web, como
  tu dirección IP y el tipo de navegador. Nada de tu cuaderno va en esas
  conexiones. FriendButlr todavía no está alojada en ningún sitio público.
- **App de Android**: los archivos de la app están dentro de la app, así que
  no se descarga nada mientras funciona.
- **App de Windows**: los archivos de la app están dentro de la app, y no se
  actualiza sola. En la copia de Microsoft Store, Windows pregunta a la tienda
  por tu compra y el precio, como se explica arriba. Está hecha con Electron, que incluye el motor de navegador
  Chromium. El corrector ortográfico de Chromium puede descargar un archivo de
  diccionario para tu idioma desde los servidores de Google. Esa conexión no
  contiene lo que escribes. Esto todavía no se ha medido en una PC con
  Windows.

Los botones Llamada, Mensaje y Correo pasan ese único número de teléfono o
dirección de correo a la app de teléfono, mensajes o correo de tu dispositivo
cuando los pulsas. Lo que digas o escribas después ocurre en esa app: esta app
no envía, no lee y no ve tus llamadas, mensajes ni correos, y no pide permiso
para hacerlo. Después te ofrece anotar el contacto; no se guarda nada salvo que
elijas "Anotarlo". Mensaje solo aparece en Android, iPhone y iPad.

Una dirección de casa se guarda en el dispositivo, y en las copias de seguridad
y el archivo de sincronización, igual que los demás datos de una persona; se
escribe en los archivos de contactos que exportas (vCard y CSV). Abrir en mapas,
debajo de la dirección, pasa esa dirección a una app de mapas cuando lo pulsas:
en Android, la app de mapas que tengas; en un iPhone o iPad, Apple Maps; en
otros casos, la página web de OpenStreetMap en tu navegador, que entonces recibe
la dirección como una búsqueda. No se pasa nada salvo que lo pulses.

La zona horaria de una persona, si eliges una, se guarda igual que sus demás
datos. La lista de zonas viene de tu dispositivo, la sugerencia a partir de un
país está incluida en la app, y la hora que es donde está esa persona se
calcula en el dispositivo: no se consulta nada en internet. No se escribe en
los archivos de contactos que exportas.

## Permisos en Android

La app de Android declara estos permisos y ningún otro. No pide tu ubicación,
tu cámara, tus archivos ni tu registro de llamadas, y no puede cambiar tus
contactos. Solo pide el micrófono si usas el dictado.

- `INTERNET`: lo declara el framework con el que está hecha la app (Capacitor),
  que muestra la app dentro de una vista web. El código de FriendButlr no lo usa
  para enviar ni descargar nada.
- `READ_CONTACTS`: opcional, y solo para importar personas desde los contactos
  del teléfono. Android te lo pide cuando tocas "Importar desde este teléfono",
  y no antes. Consulta "Importar desde los contactos de tu teléfono". El permiso
  para cambiar contactos (`WRITE_CONTACTS`) no se declara.
- `RECORD_AUDIO`: opcional, y solo para dictar una nota. Android te lo pide la
  primera vez que tocas Dictar, y no antes. La voz se convierte en texto en el
  teléfono y no se guarda ninguna grabación. Consulta "Dictar una nota".
- `POST_NOTIFICATIONS`: para mostrar recordatorios. Android te lo pide cuando
  activas los recordatorios en Ajustes, y no antes.
- `SCHEDULE_EXACT_ALARM`: para que un recordatorio llegue a la hora que elegiste y no un rato
  después. En Android 14 y posteriores está desactivado hasta que lo permites;
  FriendButlr ofrece un botón para eso en Ajustes y no abre la pantalla del sistema
  sin que se lo pidas. Sin él, el recordatorio llega igual, pero puede llegar
  tarde.
- `RECEIVE_BOOT_COMPLETED`: para volver a poner tus recordatorios programados
  cuando el teléfono se reinicia, y para que el widget de la pantalla de inicio
  pase al día correcto. Los mismos pasos se hacen después de que se actualiza
  la app.
- `WAKE_LOCK`: para que un recordatorio pueda llegar mientras el teléfono está
  en reposo.
- `USE_BIOMETRIC`: para pedirle a Android que compruebe tu huella o tu cara
  cuando eliges el desbloqueo biométrico para el bloqueo de la app. Android
  hace la comprobación y a FriendButlr solo le dice sí o no.

`WAKE_LOCK`, `SCHEDULE_EXACT_ALARM`, `RECEIVE_BOOT_COMPLETED` y
`POST_NOTIFICATIONS` vienen del componente de notificaciones que usa FriendButlr
(`@capacitor/local-notifications`). Los componentes que se usan para pasar un
archivo al menú de compartir (`@capacitor/filesystem`, `@capacitor/share`) no
declaran ningún permiso.

FriendButlr también consulta si la optimización de batería de Android se le aplica,
para avisarte en Ajustes cuando eso puede retrasar los recordatorios, y puede
abrir su propia página en los ajustes de Android para que lo cambies. Ninguna de
las dos cosas necesita permiso, y FriendButlr no pide quedar exenta.

## Permisos en un navegador y en Windows

FriendButlr pide permiso para mostrar notificaciones cuando activas los
recordatorios. En un navegador que ofrece dictado (consulta "Dictar una nota"),
el navegador pide el micrófono la primera vez que tocas Dictar. FriendButlr no
pide nada más.

La app de Windows puede iniciarse cuando inicias sesión en Windows y esperar
junto al reloj, sin ninguna ventana, para que los recordatorios lleguen sin
tener que abrirla. Esto está desactivado salvo que lo actives en Ajustes. Al
activarlo, FriendButlr se añade a tus propias aplicaciones de inicio de Windows
(una entrada llamada FriendButlr, visible en Configuración de Windows,
Aplicaciones, Inicio); al desactivarlo, o al desinstalar la app, se quita.
Mientras espera, FriendButlr hace lo mismo que cuando está abierta y nada más: lee
tu cuaderno en la PC para calcular los recordatorios del día, y no hace ninguna
conexión a internet.

## Widget de la pantalla de inicio (Android)

Si añades el widget de FriendButlr a tu pantalla de inicio, muestra las próximas
personas con las que ponerte al día y las fechas que se acercan. El widget no
puede leer tu cuaderno, así que cada vez que cambian tus datos y cuando se abre
la app, FriendButlr le escribe una lista corta en el almacenamiento privado de la
app en el teléfono: para cada una de las próximas seis semanas, los nombres (o
iniciales) y las ocasiones que hay que mostrar ese día, y un identificador de
cada persona para que al tocarla se abra su ficha. No se sube nada. La lista se
sustituye cada vez, se borra junto con la app y se deja fuera de la copia de
seguridad que hace Android de los datos de la app.

Cualquiera que pueda ver el teléfono puede ver la pantalla de inicio. En Ajustes,
Widget de la pantalla de inicio, puedes mostrar iniciales en lugar de nombres;
entonces la lista no contiene ningún nombre, y la etiqueta de una fecha solo se
muestra si es una palabra sencilla como Cumpleaños o Aniversario; si no, dice
"Una fecha", porque una etiqueta que escribiste tú podría nombrar a alguien.
Mientras el bloqueo de la app está activado, la lista no contiene nada sobre nadie y el
widget solo dice que FriendButlr está bloqueada. El botón "Ya hablamos" del widget
abre la app para anotar que se pusieron al día, así que el bloqueo de la app sigue
aplicándose. El ajuste del widget se guarda en este dispositivo y no forma parte
de una copia de seguridad.

## Recordatorios

Los recordatorios se crean en el dispositivo a partir de tus propios datos.
Ningún servidor los envía. En un teléfono se entregan al servicio de alarmas del
sistema con hasta un año de antelación, así que el sistema guarda el nombre y la
ocasión de cada uno hasta ese momento. Un recordatorio muestra el nombre de la
persona y la ocasión, así que cualquiera que pueda ver el dispositivo puede
leerlo en la pantalla de bloqueo. Si activas el bloqueo de la app, los
recordatorios solo dicen que tienes un recordatorio, sin nombre ni ocasión, y se
quitan los que ya estaban en la pantalla. Los recordatorios que guarda el
servicio de alarmas del teléfono se reescriben con el texto genérico cuando
activas el bloqueo. El bloqueo de la app no cifra tu cuaderno: impide el paso a
alguien que use la app, no a alguien que pueda leer los archivos del
dispositivo.

## Dictar una nota

Opcional. Donde se ofrece, un botón Dictar debajo de "Anotar una conversación"
convierte lo que dices en texto en el campo de la nota, para que lo corrijas
antes de guardar. FriendButlr solo usa el reconocimiento de voz cuando funciona en
tu dispositivo, así que tu voz no se envía a ningún sitio. Nunca recurre a un
servicio de reconocimiento de voz en internet. No se guarda ninguna grabación:
el reconocedor le pasa texto a FriendButlr, y solo se guarda el texto que tú
guardas.

- **Android 12 y posteriores**: FriendButlr usa el reconocedor de voz de Android
  que funciona en el dispositivo. Si el paquete de voz de tu idioma no está en
  el teléfono, FriendButlr te lo dice y te ofrece un botón para descargarlo a
  través de Android; esa descarga viene del servicio de voz de tu teléfono (en
  la mayoría de los teléfonos, el de Google), no contiene nada de lo que dices
  y solo se hace si pulsas el botón. A las versiones anteriores de Android solo
  se les puede pedir que prefieran el reconocimiento sin conexión, y pueden no
  hacer caso, así que FriendButlr no ofrece el dictado en ellas.
- **En un navegador**: solo se ofrece si el navegador admite un reconocimiento
  de voz que, según el estándar web, tiene que funcionar en el dispositivo, y
  tiene el paquete de idioma para tu idioma. Si no, el reconocimiento de voz
  del navegador podría enviar tu voz a los servidores de quien lo fabrica, así
  que FriendButlr no lo ofrece. Chrome en una computadora puede ofrecer descargar
  el paquete de idioma desde Google una vez; esa descarga no contiene nada de lo
  que dices.
- **App de Windows y iPhone**: no se ofrece. La app de Windows no tiene un
  reconocedor de voz que esté garantizado que funcione en la computadora, y
  rechaza el acceso al micrófono.

El dictado se detiene cuando sales de la app o cuando se bloquea, así que el
micrófono no queda abierto en segundo plano. Donde no se ofrece el dictado,
"¿Por qué no puedo dictar?", debajo del campo de la nota, explica el motivo. Puedes retirar el permiso del micrófono cuando quieras en
los ajustes de tu dispositivo o de tu navegador. Esto todavía no se ha probado
en un teléfono ni con el reconocimiento en el dispositivo de un navegador.

## Importar contactos desde un archivo

Puedes importar personas desde un archivo vCard o CSV exportado de Google
Contacts, Outlook o iCloud. FriendButlr lee el archivo en el dispositivo. No inicia
sesión en esos servicios, no sube el archivo y no cambia ni el archivo ni tu
libreta de direcciones. Importar desde un archivo nunca
lee los contactos del propio teléfono.

## Importar tus amigos de Facebook

Puedes importar tu lista de amigos desde el archivo que te da la opción
"Descargar tu información" de Facebook (el .zip, o el archivo JSON de amigos que
hay dentro). FriendButlr lee el archivo en el dispositivo. No inicia sesión en
Facebook, no se conecta con Facebook ni con ningún otro servicio, y no sube el
archivo. Dentro de un .zip solo abre la lista de amigos; las fotos, los mensajes
y todo lo demás que haya en el archivo no se leen.

De esa lista, FriendButlr solo conserva lo que eliges importar: el nombre de cada
amigo y el mes en que se hicieron amigos en Facebook, guardado como un dato
fijado ("Amigo en Facebook desde"). No se guarda nada hasta que lo confirmas, y
el archivo en sí no se conserva.

## Importar desde los contactos de tu teléfono

Solo en la app de Android, y es opcional. FriendButlr funciona por completo sin esto.

FriendButlr pide el permiso de Contactos solo cuando tocas "Importar desde este
teléfono". Si lo permites, FriendButlr lee tus contactos una vez, en tu teléfono,
para mostrarte una lista. Solo se copian en FriendButlr las personas que marcas: su
nombre, un número de teléfono, una dirección de correo, una dirección postal (la
de casa, si está marcada como tal), su cumpleaños, y su empresa y sus notas.

FriendButlr no vuelve a leer tus contactos salvo que vuelvas a tocar la importación.
Nunca los lee en segundo plano, y nunca cambia, añade ni borra nada en tu
libreta de direcciones. Nada de lo que lee se sube ni se envía a ningún sitio.

Si rechazas el permiso, no se lee nada y la importación desde un archivo sigue
funcionando. Puedes retirar el permiso cuando quieras en los Ajustes de Android,
en Aplicaciones, FriendButlr, Permisos. Las personas que ya hayas importado se
quedan en FriendButlr hasta que las borres.

Esto todavía no se ha probado en un teléfono.

## Fotos

Puedes ponerle una foto a una persona en su página de edición, eligiendo una
imagen o, en un teléfono o tableta, tomando una. FriendButlr no pide ningún permiso
para esto. Usa el selector y la cámara del propio sistema, que solo se abren
cuando tocas Elegir foto o Tomar foto. La app de Android no declara los permisos
de cámara ni de almacenamiento; la app de iPhone describe para qué usa la cámara,
e iOS te pregunta la primera vez que tomas una foto.

FriendButlr reduce la imagen en el dispositivo a un cuadrado de como máximo 256 por
256 píxeles y la vuelve a guardar como un JPEG nuevo. Esa copia conserva solo la
imagen: la ubicación, la hora en que se tomó, los datos de la cámara y cualquier
otro metadato del original se quedan fuera. El original no se conserva.
Cuando tomas una foto en la app de Android, la app de cámara primero guarda la
imagen a tamaño completo, con la ubicación que registre la cámara, en la carpeta
propia de FriendButlr en el almacenamiento del teléfono (dentro de `Android/data`,
no en tu galería) para que FriendButlr pueda leerla. FriendButlr borra ese archivo en
cuanto ha hecho su copia pequeña, y borra cualquier archivo de ese tipo que haya
quedado (por ejemplo, de una foto cancelada, o si la app se cerró entre medias)
cada vez que se abre la app o se muestran los botones de foto. Hasta entonces,
podría incluirse en la copia de seguridad del propio Android (consulta "Copia de
seguridad del sistema Android"). Esto todavía no se ha comprobado en un
teléfono.

Al importar un vCard se conserva la foto que venga dentro del archivo (se
ignora una de más de 1,5 MB, aproximadamente). Cuando un archivo trae más de 200
fotos, puedes elegir no importarlas. Un archivo de contactos también puede
dar una foto como una dirección web (Google Contacts lo hace); FriendButlr
las ignora y nunca las descarga, porque hacerlo le diría a ese servidor a quién
estás importando. Las fotos van en las copias de seguridad, en el archivo de
sincronización y en la exportación vCard, y en ningún otro sitio. Si quitas una
foto, vuelven a mostrarse las iniciales de la persona.

## Copias de seguridad y exportación

Exportar copia de seguridad escribe todo tu cuaderno, fotos incluidas, en un solo archivo y lo pasa al
menú de compartir de tu dispositivo o lo guarda como una descarga. El archivo no
está cifrado salvo que pongas una contraseña de las copias (consulta "Copias de
seguridad automáticas"). Adónde va a partir de ahí lo decides tú, y quien tenga
el archivo puede leerlo si no está cifrado. El formato se describe en
[el formato del archivo de copia de seguridad](../backup-format/).

Exportar a otras apps (en Ajustes) escribe archivos de contactos y de calendario
de la misma forma. El archivo de calendario de Fechas también contiene cada
encuentro que hayas planeado y que todavía no haya pasado: quién va a ir, el
lugar y la nota.

Añadir al calendario escribe un archivo de calendario (`.ics`) para una sola cosa:

- un encuentro planeado: los nombres de las personas que van, la fecha y la
  hora, el lugar y la nota;
- un cumpleaños u otra fecha, desde Próximos: el nombre de la persona, qué fecha
  es y su día, repitiéndose cada año (igual que esa fecha en el archivo de
  calendario de Fechas);
- un recordatorio para ponerte al día, desde Próximos: el nombre de la persona y
  el día en que toca;
- un recordatorio para organizar un encuentro, desde Próximos: los nombres de
  las personas que incluye, su día y su nota;
- un recordatorio general, desde Próximos: su nota (lo que tienes que hacer), los
  nombres de las personas a las que se refiere y su día.

No va ningún número de teléfono, correo, dirección ni otro dato. Cada archivo
también lleva un aviso a tu hora de los recordatorios ese día. Solo se crea
cuando tocas Añadir al calendario, nunca por sí solo. Después pasa por el menú
de compartir de tu dispositivo o se guarda como una descarga, así que solo sale
de FriendButlr cuando lo compartes o lo abres, y entonces llega a la app o el
calendario que elijas, que lo guarda según sus propias condiciones. El nombre
del archivo solo indica qué tipo de cosa es y la fecha, no ningún nombre.

Importar copia de seguridad lee un archivo en el dispositivo y lo combina con el
cuaderno. Restaurar desde una copia hace lo mismo y además recupera lo que
hayas borrado desde que se hizo la copia.

## Copias de seguridad automáticas

En las apps de Windows y Android puedes elegir una carpeta en Ajustes, Copias de
seguridad. Entonces FriendButlr guarda ahí un archivo de copia de seguridad por su
cuenta, como mucho una vez al día y solo mientras la app está abierta, y
conserva los cinco archivos automáticos más recientes, borrando los más antiguos
que haya guardado ella. Nunca toca otros archivos de la carpeta, ni siquiera las
copias que hayas exportado tú. La carpeta la eliges con el selector de carpetas
de tu propio dispositivo; FriendButlr solo puede escribir en esa carpeta y no recibe
ningún otro acceso a tu almacenamiento. FriendButlr no sube los archivos. Si la
carpeta es una que sincroniza tu propio servicio de almacenamiento en la nube,
ese servicio los copia, según sus condiciones y no según esta política.

Ajustes muestra cuándo se hizo la última copia de seguridad y te avisa cuando es
antigua. En un navegador, que no puede escribir en una carpeta por sí solo, se
te recuerda que exportes.

Puedes poner una contraseña de las copias. Entonces las copias de seguridad,
tanto las exportadas como las automáticas, se cifran con ella en el dispositivo
(PBKDF2-HMAC-SHA-256 y AES-256-GCM). La contraseña no se guarda y no se puede
recuperar: si la olvidas, esos archivos no se pueden abrir. El dispositivo
conserva la clave generada a partir de la contraseña para poder cifrar las
copias automáticas, lo que protege los archivos una vez que salen del
dispositivo, pero no el cuaderno que está en el propio dispositivo. El archivo
`friendbutlr-sync.json` que se describe más abajo no se cifra con esta
contraseña; tiene la suya propia (Cifrar el archivo de sincronización, más
abajo). Al poner una contraseña, las copias automáticas sin proteger que
FriendButlr guardó antes se sustituyen por una protegida; las copias que exportaste
antes se quedan como están.

## Teléfono y computadora

Para tener el mismo cuaderno en dos dispositivos, FriendButlr escribe un archivo
llamado `friendbutlr-sync.json`, en el formato de copia de seguridad, y lo
combina con la copia que escribió tu otro dispositivo. No está cifrado salvo que
actives Cifrar el archivo de sincronización (más abajo). FriendButlr no envía
este archivo a ningún sitio y no inicia sesión en nada. Solo llega al otro
dispositivo si lo guardas en una carpeta que sincroniza tu propio servicio de
almacenamiento en la nube (OneDrive, Google Drive, Dropbox), y entonces ese
servicio guarda una copia según sus condiciones, no las de FriendButlr.

- **App de Windows, y Chrome o Edge en una computadora**: eliges una carpeta.
  FriendButlr lee y escribe solo archivos cuyo nombre es `friendbutlr-sync` seguido de `.json`
  en esa carpeta, y solo cuando pulsas Sincronizar con la carpeta. Recuerda
  qué carpeta elegiste, en ese dispositivo.
- **App de Android**: FriendButlr escribe el archivo en el almacenamiento privado de
  la app y lo pasa al menú de compartir de Android. Tú eliges la app que lo
  recibe. Para leer un archivo, lo eliges en el selector de archivos de Android.

El archivo también registra lo que borraste (qué registro y cuándo, no su
contenido) durante 365 días, para que el otro dispositivo también pueda
borrarlo.

**Cifrar el archivo de sincronización** (opcional, desactivado por defecto):
con una contraseña que eliges tú, el archivo de sincronización se cifra en el
dispositivo antes de escribirse o enviarse (PBKDF2-HMAC-SHA-256 y AES-256-GCM,
como las copias protegidas), así que tu nube, y cualquiera que pueda abrir la
carpeta, solo tiene el archivo cifrado. Todos los dispositivos que sincronizan
necesitan la misma contraseña. La contraseña no se guarda y no se puede
recuperar; cada dispositivo conserva la clave generada a partir de ella (en el
almacenamiento propio de la app en ese dispositivo, no en las copias de
seguridad ni en el archivo de sincronización) para poder sincronizar sin
preguntar cada vez. Un dispositivo sin la contraseña, o con una incorrecta, no
lee, no combina y no escribe encima del archivo. Un dispositivo que cifra
pregunta antes de combinar un archivo de sincronización que no está cifrado,
ya que cualquiera que pueda escribir en la carpeta podría haber puesto uno
ahí; si eliges Dejarlo, no se combina nada de ese archivo. Igual que la
contraseña de las copias, esto protege el archivo una vez que sale del
dispositivo, pero no el cuaderno que está en el propio dispositivo.

### Asistentes de IA

El código fuente incluye un programa opcional, el servidor MCP de FriendButlr
(`mcp/`), que puedes ejecutar en tu propia computadora para que un asistente de
IA (Claude Desktop, Claude Code u otro que use el Model Context Protocol) lea
la carpeta de sincronización y, salvo que lo inicies en modo de solo lectura,
añada archivos en ella. No forma parte de la app y nada lo ejecuta salvo que lo
configures tú. Si lo haces, todo lo que el asistente lea a través de él, que
puede ser cualquier cosa de tu cuaderno, se envía a la empresa que gestiona el
asistente, según las condiciones de esa empresa, no las de FriendButlr. Los cambios
que hace se guardan como archivos adicionales cuyo nombre es
`friendbutlr-sync-ai-` seguido de una hora y `.json`, que la app combina y
borra en su siguiente sincronización. Se cifran cuando el archivo de
sincronización está cifrado, con la contraseña que le das al servidor. Nunca
escribe `friendbutlr-sync.json` y nunca cambia ni borra un archivo que no haya creado él.

## Copia de seguridad del sistema Android

Android puede hacer una copia de seguridad de los datos de las apps en tu cuenta
de Google y copiarlos a un teléfono nuevo, si lo has activado en los ajustes del
teléfono. La app de Android de FriendButlr no se excluye de esto, así que tu
cuaderno puede incluirse. Esa copia la hace Android según las condiciones de
Google, no FriendButlr. Todavía no se ha probado en un teléfono si, en la práctica,
Android incluye el cuaderno.

## Borrar tus datos

Al borrar a una persona en FriendButlr se borran con ella sus fechas, notas,
recomendaciones, datos fijados, etiquetas y vínculos con otras personas, y se la
quita de los encuentros planeados y de los recordatorios para organizar uno (si
uno se queda sin nadie, se borra). Al borrar una etiqueta
se le quita a todo el mundo y no se borra a nadie.

Para eliminarlo todo, usa **Ajustes, Borrar todo en este dispositivo** (escribe
BORRAR para confirmar). ¿Olvidaste el PIN?, en la pantalla de bloqueo, hace lo
mismo. Borra, en este dispositivo:

- las dos bases de datos de FriendButlr (el cuaderno, y el estado de las copias de
  seguridad con la clave de la contraseña de las copias y la clave del
  archivo de sincronización, si las hay), que se
  borran en lugar de solo vaciarse;
- todos los ajustes que FriendButlr guarda en el almacenamiento local de la app,
  incluidos el bloqueo de la app y el PIN, los ajustes de los recordatorios y del
  widget, el orden de la lista, si los filtros de Personas están abiertos, el
  idioma y el tamaño del texto;
- los recordatorios programados en Android, y los recordatorios que ya se están
  mostrando;
- las filas guardadas del widget de Android, para que muestre "abre la app";
- la carpeta de copias automáticas y la carpeta de sincronización que recuerda:
  en Android se renuncia al permiso sobre la carpeta de copias, y la app de
  Windows olvida las dos rutas; en un navegador, la carpeta de sincronización
  se borra junto con la base de datos;
- los archivos que hayan quedado en la caché de la app de Android al compartir
  una exportación o una copia de seguridad;
- el "Abrir al iniciar sesión" de la app de Windows, que vuelve a quedar
  desactivado.

Después, la app vuelve a empezar como si se acabara de instalar. No puede borrar:

- los archivos de copia de seguridad que exportaste o guardaste, ni los archivos
  de una carpeta de copias automáticas ni el archivo de sincronización de tu
  almacenamiento en la nube: bórralos donde estén;
- una copia en la copia de seguridad del propio Android en tu cuenta de Google
  (consulta más arriba);
- lo que guarda el sistema y no FriendButlr: el permiso para mostrar
  notificaciones, un paquete de idioma de reconocimiento de voz que Android haya
  descargado para el dictado, y una credencial de Windows Hello o una llave de
  acceso creada para el bloqueo de la app.

Desinstalar la app también borra los datos de FriendButlr en Android, y borrar los
datos del sitio lo hace en un navegador. Desinstalar la app de Windows conserva
tus datos para que una actualización no los pierda; están en la carpeta
`%APPDATA%\FriendButlr`.

## Si el desarrollo se detiene

Tu cuaderno seguiría funcionando. Las apps de Android y Windows funcionan sin
ningún servidor. Una copia instalada desde un navegador sigue abriéndose sin
conexión mientras el navegador conserve sus archivos, así que exporta una copia
de seguridad si dependes de ella.

Puedes exportarlo todo en cualquier momento, sin cuenta y sin ningún servidor de
por medio. La copia de seguridad es un archivo JSON sin cifrar cuyo formato está
descrito en
[el formato del archivo de copia de seguridad](../backup-format/), así que se puede leer sin FriendButlr.

## Cambios en esta política

Esta política se actualiza en el mismo cambio que cualquier modificación de lo
que guarda FriendButlr, de los permisos que pide o de lo que sale del dispositivo.
Esos cambios aparecen en el registro de cambios.

## Contacto

Si tienes preguntas sobre esta política o sobre tus datos, abre una incidencia en
[github.com/leonarduk/FriendButlr/issues](https://github.com/leonarduk/FriendButlr/issues).
Las incidencias son públicas, así que, por favor, no incluyas datos personales.
FriendButlr no tiene ningún dato tuyo que consultar, corregir o borrar: todo está en
tu propio dispositivo, bajo tu control.
