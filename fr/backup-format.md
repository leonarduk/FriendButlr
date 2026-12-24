---
title: Format des fichiers de sauvegarde de FriendButlr
permalink: /fr/backup-format/
lang: fr
description: "The FriendButlr backup file format: one JSON file holding the whole notebook, described so it can be read without the app."
---

[English](../../backup-format/) · [Deutsch](../../de/backup-format/) · [Español](../../es/backup-format/) · **Français** · [Português](../../pt/backup-format/)

# Format des fichiers de sauvegarde de FriendButlr

> Cette traduction est fournie pour vous aider. Seule la version anglaise fait foi, et cette traduction peut ne pas refléter ses dernières modifications.

Une sauvegarde de FriendButlr est un seul fichier JSON qui contient tout le
carnet. Cette page le décrit pour que les données puissent être lues sans
FriendButlr, par une personne ou par un autre programme. Elle décrit la version 1
du format, celle qu’écrit FriendButlr 0.1.0.

## Le fichier

- **Nom** : `friendbutlr-backup-YYYY-MM-DD.json` pour une sauvegarde que vous
  exportez. Les sauvegardes automatiques enregistrées dans un dossier
  (Paramètres, Sauvegardes) s’appellent
  `friendbutlr-auto-backup-YYYY-MM-DDTHH-MM-SSZ.json`, avec l’heure en UTC. Le
  nom n’est pas vérifié à l’import.
  Le fichier échangé entre un téléphone et un ordinateur (Paramètres,
  Téléphone et ordinateur) a le même format, sous le nom fixe
  `friendbutlr-sync.json`. Les copies dont le nom commence par
  `friendbutlr-sync` et se termine par `.json` sont aussi fusionnées. Le
  serveur MCP (`mcp/`) écrit ses modifications sous forme de telles copies,
  `friendbutlr-sync-ai-<time>-<random>.json`, qui ne contiennent que les
  enregistrements qu’il a modifiés et ses marques de suppression.
- **Encodage** : JSON en UTF-8, indenté de deux espaces.
- **Non chiffré, sauf si vous définissez un mot de passe de sauvegarde**
  (Paramètres, Sauvegardes) : le fichier est alors l’enveloppe décrite sous
  « Sauvegardes protégées par mot de passe », et le contenu décrit ci-dessous
  est ce qu’elle renferme. Sans mot de passe, toute personne qui peut ouvrir
  le fichier peut le lire. Le fichier `friendbutlr-sync.json` (et ses
  copies) ne suit pas le mot de passe de sauvegarde : il n’est chiffré que
  quand Chiffrer le fichier de synchronisation est activé, avec son propre
  mot de passe, comme décrit sous « Fichiers de synchronisation chiffrés ».
- **Complet** : chaque personne, date, note, recommandation, info épinglée,
  lien entre personnes, photo, étiquette et type de contact que vous avez
  modifié ou ajouté figure dans le fichier.
  Les réglages propres à l’appareil, comme l’autorisation des notifications,
  n’y figurent pas.

## Niveau supérieur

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

- `app` : toujours `"friendbutlr"`.
- `version` : la version du format, le nombre `1`. FriendButlr refuse un
  fichier qui porte toute autre valeur.
- `exportedAt` : le moment où le fichier a été écrit, sous forme d’heure
  ISO 8601 en UTC.
- `people`, `dates`, `notes`, `recs` : des tableaux contenant les
  enregistrements décrits ci-dessous. Les quatre doivent être présents.
  Chacun peut être vide.
- `facts`, `links` : des tableaux contenant les infos épinglées et les liens
  décrits ci-dessous. Les fichiers écrits avant leur existence les omettent,
  et FriendButlr lit un tel fichier comme n’en contenant aucun.
- `photos` : un tableau contenant les photos décrites ci-dessous. Les fichiers
  écrits avant l’existence des photos l’omettent, et FriendButlr lit un tel
  fichier comme n’en contenant aucune.
- `tags`, `personTags` : des tableaux contenant les étiquettes, et quelle
  personne porte quelle étiquette, décrits ci-dessous. Les fichiers écrits
  avant l’existence des étiquettes les omettent, et sont lus comme n’en
  contenant aucune.
- `contactTypes` : les types de contact décrits ci-dessous. Les fichiers écrits
  avant leur existence l’omettent, et FriendButlr lit un tel fichier comme ne
  contenant que les types intégrés.
- `checkDismissals` : les vérifications de Vérifier les fiches dont
  l’utilisateur a dit qu’elles ne s’appliquent pas à quelqu’un, décrites
  ci-dessous. Les fichiers écrits avant leur existence l’omettent, et sont lus
  comme n’en contenant aucune.
- `plans` : les rendez-vous prévus décrits ci-dessous. Les fichiers écrits
  avant leur existence l’omettent, et sont lus comme n’en contenant aucun. Une
  version qui ne connaît pas les rendez-vous prévus ignore la clé : elle ne
  les importe pas et ne les supprime pas.
- `arrangeReminders` : les rappels pour organiser un rendez-vous décrits
  ci-dessous. Les fichiers écrits avant leur existence l’omettent, et sont lus
  comme n’en contenant aucun. Une version qui ne les connaît pas ignore la
  clé, comme pour les rendez-vous prévus.

- `tombstones` : les traces des suppressions, décrites ci-dessous. Les fichiers
  écrits avant leur existence l’omettent, et FriendButlr lit un tel fichier
  comme n’en contenant aucune.

Chaque enregistrement a un `id`, une chaîne unique au sein de son tableau.
FriendButlr génère un UUID aléatoire. Les dates, les notes, les
recommandations et les infos épinglées désignent leur personne par
`personId`.

Les champs indiqués comme facultatifs sont omis de l’enregistrement quand ils
n’ont pas de valeur.

Chaque enregistrement de chaque tableau peut aussi porter `updatedAt` : le
moment de sa dernière modification, sur n’importe quel appareil, sous forme
d’heure ISO 8601 en UTC, par exemple `"2026-12-18T09:30:00.000Z"`. FriendButlr
le définit à chaque modification. Il est omis des exemples ci-dessous. Un
enregistrement qui n’en a pas, comme dans les fichiers écrits avant son
existence, compte comme plus ancien que tout enregistrement qui en a un.

## Personnes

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

- `name` : texte, obligatoire, non vide. Le nom complet tel qu’il est affiché.
  Il reste le nom de référence : les versions antérieures aux prénoms et noms
  de famille ne lisent que lui, et un lecteur qui ne connaît pas les champs
  ci-dessous peut les ignorer.
- `firstName`, `lastName` : texte facultatif, le nom en deux parties. Ils sont
  écrits avec `name`, qui est alors toujours les deux réunis par une espace
  (`"Ada" + "Example"` donne `"Ada Example"` ; l’une des parties peut manquer,
  comme pour `"Cher"`). Les enregistrements des anciennes versions n’ont ni
  l’un ni l’autre. Une ancienne version qui renomme quelqu’un modifie `name` et
  laisse les parties telles quelles ; un lecteur doit donc vérifier que les
  parties, sans espaces superflues au début et à la fin et réunies, sont
  toujours égales à `name` (sans tenir compte des suites d’espaces) ; si ce
  n’est pas le cas, `name` l’emporte et les parties sont ignorées. Les
  programmes qui écrivent ne doivent jamais écrire des parties qui ne forment
  pas `name`. Un enregistrement sans parties utilisables n’est pas réécrit à
  la lecture : l’app propose une séparation (Séparer les noms) et ne
  l’enregistre que si l’utilisateur le fait.
- `group` : l’une des valeurs `"friends"`, `"family"`, `"colleagues"`,
  `"other"`. Le groupe principal de la personne : il définit la couleur de son
  cercle et c’est le seul groupe que lit une ancienne version.
- `extraGroups` : liste facultative des autres groupes dont la personne fait
  aussi partie, parmi les mêmes quatre valeurs, dans l’ordre ci-dessus. Elle
  ne contient jamais `group` lui-même ni de doublons ; une personne qui
  appartient à un seul groupe n’a pas de clé `extraGroups`. Une personne fait
  partie d’un groupe quand il s’agit de `group` ou qu’il figure dans cette
  liste. La lecture est tolérante : une valeur qui n’est pas une liste compte
  comme absente, et un groupe inconnu, un doublon ou `group` lui-même est
  retiré au lieu de refuser le fichier. Les fichiers écrits avant que les
  personnes puissent appartenir à plusieurs groupes n’en ont pas. Une version
  qui ne connaît pas la clé la conserve quand elle fusionne ou modifie
  l’enregistrement (les enregistrements sont fusionnés en entier et une
  modification ne change que les champs qu’elle définit), mais ne l’affiche
  pas ; une telle version peut donner à `group` un groupe déjà présent dans
  cette liste, qu’un lecteur retire alors de la liste comme indiqué
  ci-dessus. Fusionner deux personnes avec la fonction Trouver les doublons
  d’une ancienne version ne conserve que les `extraGroups` de la personne
  gardée.
- `phone`, `email`, `about` : texte facultatif, enregistré tel qu’il a été
  saisi.
- `address` : adresse personnelle facultative, un objet dont les parties
  `line1`, `line2`, `city`, `region` (comté, État ou province), `postcode` et
  `country` sont chacune du texte facultatif. Les parties vides sont omises, et
  une personne sans adresse n’a pas de clé `address`. Un fichier dont
  `address` n’est pas un objet, ou dont l’une de ces parties n’est pas du
  texte, est refusé comme endommagé. Les autres clés qu’il contient sont
  conservées et ignorées. Les fichiers écrits avant l’existence des adresses
  n’en ont pas, et une version qui ne connaît pas les adresses conserve la clé
  quand elle fusionne l’enregistrement, mais ne l’affiche pas.
- `timeZone` : texte facultatif, le fuseau horaire où vit la personne, sous
  forme de nom IANA comme `"Europe/London"` ou `"America/New_York"`. L’app
  propose les fuseaux que l’appareil connaît et affiche à partir de celui-ci
  l’heure locale de la personne ; elle ne cherche jamais un fuseau en ligne.
  Une personne sans fuseau n’a pas de clé `timeZone`. Une valeur qui n’est pas
  du texte, ou qui est vide, est lue comme absente au lieu de refuser le
  fichier. Un nom que cet appareil ne connaît pas, venant par exemple d’un
  appareil plus récent, est conservé, mais aucune heure locale n’est affichée
  pour lui. Les fichiers écrits avant l’existence des fuseaux horaires n’en ont
  pas, et une version qui ne connaît pas la clé la conserve quand elle
  fusionne ou modifie l’enregistrement, mais ne l’affiche pas.
- `cadenceDays` : nombre entier facultatif, le nombre de jours que
  l’utilisateur souhaite entre deux prises de nouvelles. S’il est absent, il
  n’y a pas de rappel pour prendre des nouvelles.
- `snoozedUntil` : date locale facultative, `YYYY-MM-DD`. Le rappel pour
  prendre des nouvelles a été reporté et ne revient pas avant cette date. Il
  n’a plus d’effet dès lors que le rappel reviendrait de toute façon plus
  tard. Noter un contact l’efface.
- `closeness` : facultatif, la proximité de l’utilisateur avec la personne,
  l’une des valeurs `"inner"`, `"close"`, `"regular"`, `"wider"`, de la plus
  proche à la plus éloignée. S’il est absent, la proximité n’est pas définie.
  C’est une étiquette choisie par l’utilisateur, pas une note, et elle ne
  modifie pas `cadenceDays`. Un lecteur qui rencontre une valeur qu’il ne
  connaît pas doit la traiter comme non définie.
- `pausedSince` : date locale facultative, `YYYY-MM-DD`. Présent tant que
  l’utilisateur a mis en pause les rappels pour cette personne : aucun rappel
  pour prendre des nouvelles n’est affiché ni notifié, quoi qu’indiquent
  `cadenceDays` et `snoozedUntil`. Tout ce qui n’est pas une date compte comme
  pas en pause.
- `pauseSilencesDates` : facultatif, `true` ou absent. Pendant la pause, les
  dates de la personne (anniversaires et autres) ne sont pas non plus
  affichées ni notifiées. Ignoré quand la personne n’est pas en pause.
- `resumedOn` : date locale facultative, `YYYY-MM-DD`, le jour où les rappels
  ont été repris pour la dernière fois après une pause. L’intervalle entre
  deux prises de nouvelles est compté à partir de ce jour quand il est
  postérieur au dernier contact ; ainsi, reprendre les rappels ne fait pas
  apparaître la personne comme en attente.
- `createdAt` : le moment où la personne a été ajoutée, sous forme d’heure
  ISO 8601 en UTC.

## Dates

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

- `label` : texte, obligatoire, par exemple « Anniversaire ».
- `month` : nombre entier, de 1 à 12.
- `day` : nombre entier, de 1 à 31.
- `year` : nombre entier facultatif. Omis quand l’année n’est pas connue.
- `acknowledgedOn` : date locale facultative, `YYYY-MM-DD` : le jour de
  l’occurrence marquée comme notée dans À venir. Tant qu’elle est égale au
  jour où la date tombe la prochaine fois, cette occurrence n’apparaît pas
  dans À venir ; celle de l’année suivante ne correspond plus, elle réapparaît
  donc. Les rappels, le widget et Imprimer les dates n’en tiennent pas compte.
  Une valeur qui n’est pas un vrai jour au format `YYYY-MM-DD` est ignorée à
  l’import au lieu de faire refuser le fichier.

## Notes

```
{
  "id": "a3a1b2de-9c1f-4b62-b7a0-6d2f4f1f9e03",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "date": "2026-12-01",
  "kind": "call",
  "text": "Talked about the move."
}
```

- `date` : la date locale de l’échange, au format `YYYY-MM-DD`.
- `kind` : l’une des valeurs `"call"`, `"met"`, `"message"`, `"caughtup"`,
  `"note"`. `"caughtup"` est un contact noté avec le bouton « Nouvelles prises
  aujourd’hui », en un seul geste. Tous les types sauf `"note"` comptent comme
  un contact pour les rappels pour prendre des nouvelles.
- `text` : texte. Peut être vide.
- `withIds` : tableau facultatif d’identifiants de personnes : les autres personnes qui étaient là,
  quand l’entrée a été notée pour plusieurs personnes à la fois (Avec d’autres, ou
  Noter sur un rendez-vous prévu). Chacune d’elles a sa propre note avec son propre
  `id` ; ce champ sert seulement à afficher « Avec Anna et Ben ». Supprimer une personne
  l’en retire, mais il peut encore nommer quelqu’un supprimé sur un autre
  appareil avant une synchronisation, qui est alors omis de ce qui est affiché. Absent quand
  l’entrée a été notée pour une seule personne.

## Recommandations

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

- `title` : texte, obligatoire, non vide.
- `category` : texte saisi par l’utilisateur, par exemple « Livre ». Peut être
  vide.
- `done` : `true` quand l’utilisateur l’a cochée, sinon `false`.
- `createdAt` : le moment où elle a été ajoutée, sous forme d’heure ISO 8601
  en UTC.

## Infos épinglées

```
{
  "id": "e7d6c5b4-a392-4817-9f6e-5d4c3b2a1f05",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "label": "Partner",
  "text": "Sam",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `label` : texte, obligatoire, non vide, saisi par l’utilisateur, par exemple
  « Conjoint » ou « Idées de cadeaux ». Un libellé est intégré : un import
  d’amis Facebook écrit `"Facebook friend since"`, toujours en anglais, et
  l’app l’affiche dans sa propre langue.
- `text` : texte. FriendButlr n’enregistre pas une info épinglée dont `text`
  est vide. Pour `"Facebook friend since"`, c’est le mois au format `YYYY-MM`
  (par exemple `"2014-05"`), affiché sous forme de mois et d’année dans la
  langue de l’app ; tout autre texte sous ce libellé est affiché tel quel.
- `createdAt` : le moment où elle a été épinglée, sous forme d’heure ISO 8601
  en UTC. Les infos sont affichées dans cet ordre.

## Liens

Un lien relie deux personnes du carnet. Il y a un seul enregistrement pour la
paire, et non un par personne.

```
{
  "id": "f8e7d6c5-b4a3-4928-8a7f-6e5d4c3b2a06",
  "fromId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "toId": "1c0a7d2f-5a6f-4d69-8e1f-3a2a6e2d8b12",
  "kind": "friend",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `fromId`, `toId` : l’`id` de chaque personne. Ils doivent être différents.
- `kind` : l’une des valeurs `"family"`, `"friend"`, `"colleague"`,
  `"knows"`, les mêmes quatre que pour les groupes. Ce sont des identifiants
  fixes, jamais traduits. Chaque type est symétrique : l’ordre de `fromId` et
  `toId` n’a aucune signification. `"family"` désigne n’importe quel membre de
  la famille, `"friend"` un ami, `"colleague"` quelqu’un avec qui l’autre
  travaille ou a travaillé, et `"knows"` indique seulement que les deux
  personnes se connaissent.
- Les anciennes versions enregistraient la relation familiale plus en
  détail : `"partner"`, `"parent"`, `"sibling"`, `"grandparent"`, `"auntUncle"`
  et `"cousin"` (pour `"parent"`, `"grandparent"` et `"auntUncle"`, `fromId`
  était la personne la plus âgée). Cette version lit chacun d’eux comme
  `"family"` partout où des liens arrivent (un import, une restauration, une
  fusion, un dossier de synchronisation et le serveur MCP), et réécrit ceux
  déjà présents sur l’appareil en `"family"` à la première ouverture, avec un
  nouveau `updatedAt`. Ainsi, le lien réécrit l’emporte lors de la fusion sur
  un appareil resté sur une ancienne version, qui l’affiche alors comme
  « autre membre de la famille ». Un fichier ne devrait pas contenir ces
  types ; ils ne sont plus jamais écrits.
- Un lien de tout autre `kind` est omis à l’import, à la fusion et à la
  synchronisation, sans être rejeté : il a été créé par une version plus
  récente, et le reste du fichier est lu normalement. L’appareil qui l’a créé
  le conserve, car omettre un enregistrement n’est pas le supprimer : seule
  une marque de suppression supprime. Une version qui omet un lien l’omet aussi du
  fichier de synchronisation qu’elle réécrit ; le lien manque donc dans ce
  fichier jusqu’à ce que l’appareil plus récent se synchronise à nouveau et
  le réécrive, et l’appareil plus récent, en fusionnant ce fichier, conserve
  sa propre copie.
- `"friend"` est nouveau dans cette version. Les versions précédentes omettent
  les liens d’amitié comme ci-dessus ; un ancien appareil qui partage le même
  dossier de synchronisation ne les affiche donc pas et ne les supprime pas.
  Deux cas en modifient pourtant un : supprimer une personne sur l’ancien
  appareil supprime tous ses liens, liens d’amitié compris, comme sur
  n’importe quel appareil ; et relier à nouveau les deux mêmes personnes sur
  l’ancien appareil, qui ne voit pas le lien d’amitié, crée un second lien
  pour la paire ; le plus récent des deux est alors conservé (voir la fusion)
  et le lien d’amitié peut être celui qui est supprimé. `"colleague"` et
  `"knows"` sont aussi connus des anciennes versions, et `"family"` de toutes
  les versions qui ont les liens « Autre membre de la famille » ; une ancienne
  version qui ne les a pas omet les liens `"family"` de la même façon.
- La version 0.1.0 n’a pas de liens et ignore complètement `links`. Les
  versions non publiées construites entre elle et `"knows"`, qui ne
  connaissaient que `"partner"`, `"parent"` et `"sibling"`, rejettent comme
  endommagé un fichier qui contient tout autre type et n’en importent rien ;
  lors d’une synchronisation par dossier, une telle version laisse le fichier
  du dossier tel quel au lieu de l’écraser.
- `createdAt` : le moment où le lien a été créé, sous forme d’heure ISO 8601
  en UTC.

## Photos

La photo d’une personne, une au plus par personne.

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "data": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD..."
}
```

- `id` : l’`id` de la personne. L’`id` d’une photo est toujours celui de sa
  personne ; ainsi, deux appareils qui ajoutent chacun une photo pour la même
  personne en conservent une seule, et non deux.
- `personId` : la même valeur que `id`.
- `data` : l’image sous forme d’URL de données (RFC 2397) contenant du base64.
  FriendButlr écrit un JPEG carré d’au plus 256 sur 256 pixels avec une
  qualité de 0,8, soit en général environ 14 Ko d’image et 19 Ko de texte,
  sans EXIF ni autres métadonnées.
  Il lit `image/jpeg`, `image/png`, `image/gif` et `image/webp`, jusqu’à
  100 Ko (102 400 octets) d’image.

Les photos ont leur propre liste plutôt qu’un champ dans la personne, pour
qu’une photo ajoutée sur un appareil et, par exemple, un numéro de téléphone
modifié sur un autre survivent tous deux à une fusion (les enregistrements
sont fusionnés en entier, voir ci-dessous). Une sauvegarde de 150 personnes
qui ont toutes une photo pèse environ 2,9 Mo, contre environ 45 Ko sans.

## Étiquettes

Une étiquette est un nom que l’utilisateur invente, comme « Chorale », et qu’il
attribue à autant de personnes qu’il veut, en plus de leur groupe. Il y a un
enregistrement par étiquette dans `tags`, et un enregistrement par personne
portant une étiquette dans `personTags`.

```
{
  "id": "9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07",
  "name": "Choir",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `name` : texte, obligatoire, non vide. Deux étiquettes affichées n’ont jamais
  le même nom, sans tenir compte de la casse ni des espaces superflues. Un nom
  ne contient jamais de virgule ni de point-virgule : l’import les transforme
  en espaces, et un nom qui reste vide fait échouer le fichier.
- `createdAt` : le moment où l’étiquette a été créée, sous forme d’heure
  ISO 8601 en UTC.
- `mergedInto` : facultatif, l’`id` d’une autre étiquette. L’étiquette a été
  réunie avec celle-ci (renommée avec son nom, ou le même nom créé sur deux
  appareils) et n’est plus affichée. Elle est conservée pour qu’un appareil
  qui attribue encore cette étiquette à des personnes voie ces attributions
  déplacées vers l’autre étiquette lors de la fusion des deux.

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11|9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "tagId": "9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07"
}
```

- `personId` : l’`id` de la personne.
- `tagId` : l’`id` de l’étiquette.
- `id` : le `personId` et le `tagId` réunis par `|` ; ainsi, une personne porte
  une étiquette au plus une fois, sur chaque appareil.

Renommer une étiquette ne modifie que son enregistrement dans `tags`.
Supprimer une étiquette supprime celle-ci, ses enregistrements dans
`personTags` et les étiquettes réunies avec elle, et ne supprime personne.

## Types de contact

Les types d’entrée intégrés n’ont pas besoin d’enregistrement. Un
enregistrement n’apparaît que lorsque l’utilisateur renomme ou masque un type
intégré, ou ajoute un type à lui ; un carnet dont les types n’ont jamais été
modifiés a donc un `contactTypes` vide.

```
{
  "id": "type:9a4c2e71-3b5d-4f08-a6e2-1d7b8c0f5e33",
  "name": "Video call",
  "counts": true,
  "hidden": true,
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `id` : pour un type intégré, son `kind` (par exemple `"call"`). Pour un type
  ajouté par l’utilisateur, `"type:"` suivi d’un UUID aléatoire. L’id ne
  contient jamais le nom ; l’ancien nom d’un type renommé n’est donc conservé
  nulle part.
- `name` : le nom affiché, obligatoire, non vide, 40 caractères au plus. Pour
  un type intégré que l’utilisateur n’a pas renommé (seulement masqué, par
  exemple), c’est le nom anglais du type (`"Call"`, `"Met up"`, `"Message"`,
  `"Caught up"`, `"Note"`), quelle que soit la langue de l’app ; l’app
  l’affiche dans sa propre langue.
- `counts` : `true` si une entrée de ce type compte comme un contact pour les
  rappels pour prendre des nouvelles. Pour un type intégré, il est ignoré :
  ceux-ci gardent leur comportement habituel.
- `hidden` : facultatif, `true` quand le type n’est pas proposé au moment de
  noter. Les types sont masqués plutôt que supprimés ; ainsi, les entrées qui
  en utilisent un gardent son nom et son `counts`.
- `createdAt` : le moment où l’enregistrement a été créé, sous forme d’heure
  ISO 8601 en UTC. Les types ajoutés sont listés dans cet ordre.

## Vérifications écartées

Vérifier les fiches liste les personnes sans anniversaire, sans e-mail, sans
numéro de téléphone, sans adresse personnelle ou sans lien avec quelqu’un
d’autre. Quand l’utilisateur indique que l’un de ces points ne s’applique pas
à quelqu’un (une grand-mère qui n’utilise pas l’e-mail), ce choix est conservé
sous forme d’un enregistrement :

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11|email",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "check": "email"
}
```

- `personId` : l’`id` de la personne.
- `check` : la vérification concernée, l’une des valeurs `"birthday"`,
  `"email"`, `"phone"`, `"address"` ou `"links"`. Une vérification que cette
  version ne connaît pas est conservée et ignorée.
- `id` : le `personId` et le `check` réunis par `|` ; ainsi, le même choix
  fait sur deux appareils forme un seul enregistrement.

Annuler le choix supprime l’enregistrement, ce qui écrit une marque de suppression.
Fusionner deux personnes avec Trouver les doublons déplace les enregistrements
de l’autre personne vers la personne gardée.

## Rendez-vous prévus

Un rendez-vous que l’utilisateur prévoit avec une ou plusieurs personnes :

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

- `date` : le jour, au format `YYYY-MM-DD`.
- `time` : facultatif, l’heure locale au format `HH:MM`.
- `personIds` : l’`id` de chaque personne concernée par le rendez-vous, au
  moins une.
- `place`, `note` : texte facultatif.
- `invites` : facultatif, la liste d’invités, tenue à la main : le statut de
  chaque personne sous son `id`, parmi `"invited"` (invitation envoyée, pas
  encore de réponse), `"coming"` (vient), `"maybe"` (peut-être) ou
  `"declined"` (ne peut pas). Une personne sans entrée n’a pas encore été
  invitée. Seules les personnes de `personIds` y figurent. Un rendez-vous qui
  n’en a pas, ou où personne n’a de statut, est un rendez-vous simple. Un
  statut que cette version ne connaît pas (d’une version plus récente) est
  gardé et lu comme aucun. Les versions d’avant les listes d’invités ignorent
  ce champ. Avec une liste d’invités, Noter note l’entrée `"met"` seulement
  pour les personnes en `"coming"`, et pour celles en `"maybe"` si
  l’utilisateur indique qu’elles sont venues aussi.
- `createdAt` : le moment où il a été ajouté, sous forme d’heure ISO 8601 en
  UTC.
- `loggedAt` : facultatif. Défini quand l’utilisateur a indiqué que le
  rendez-vous a eu lieu, ce qui a noté une entrée Vus (kind `"met"`) à la date
  `date` pour chaque personne. Un rendez-vous qui n’en a pas est encore à
  venir, ou l’utilisateur n’a pas encore été interrogé à son sujet.

Supprimer une personne la retire de chaque rendez-vous prévu, et supprime un
rendez-vous qui ne compte plus personne. Un rendez-vous dont l’utilisateur a
dit qu’il n’a pas eu lieu est supprimé. Fusionner deux personnes avec Trouver
les doublons place la personne gardée dans les rendez-vous de l’autre
personne. Une personne supprimée sort aussi de `invites` ; en fusionnant, la
personne gardée prend le statut de l’autre si elle n’en a pas dans ce
rendez-vous.

## Rappels pour organiser un rendez-vous, et rappels généraux

Un rappel, créé avec Me rappeler d’organiser, pour contacter une ou plusieurs
personnes un jour donné afin de fixer un rendez-vous dont la date n’est pas
encore connue, ou, avec `purpose` `"general"`, un rappel ponctuel créé avec Me
rappeler pour faire quelque chose les concernant un jour donné (« Lui souhaiter
joyeux Noël ») :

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

- `personIds` : l’`id` de chaque personne concernée, au moins une.
- `remindOn` : le jour du rappel, au format `YYYY-MM-DD`. Reporter d’une
  semaine le déplace.
- `note` : texte facultatif sur un rappel pour organiser ; sur un rappel
  général, ce qu’il faut faire (obligatoire, et c’est ce qui lui sert de
  titre).
- `purpose` : `"general"` pour un rappel général. S’il manque, il s’agit d’un
  rappel pour organiser, comme dans les fichiers écrits avant l’existence des
  rappels généraux ; l’app ne l’écrit que pour un rappel général. Tout autre
  texte est conservé et lu comme un rappel pour organiser ; ainsi, une version
  qui ne connaît pas les rappels généraux en affiche un comme un rappel pour
  organiser (avec sa note) au lieu de le perdre.
- `createdAt` : le moment où il a été ajouté, sous forme d’heure ISO 8601 en
  UTC.

Un rappel pour organiser suspend les rappels pour prendre des nouvelles de ses
personnes jusqu’au lendemain de sa date ; un rappel général, non. Fait, et
Prévoir le rendez-vous (qui enregistre un rendez-vous prévu à sa place), le
suppriment.
Supprimer une personne la retire de chacun d’eux, et supprime un rappel qui ne
compte plus personne ; fusionner deux personnes avec Trouver les doublons
place la personne gardée dans les rappels de l’autre personne.

## Marques de suppression

Une marque de suppression indique qu’un enregistrement a été supprimé, pour que la
fusion du fichier sur un autre appareil l’y supprime aussi.

```
{
  "table": "people",
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "deletedAt": "2026-12-18T09:30:00.000Z"
}
```

- `table` : le tableau dans lequel se trouvait l’enregistrement : `"people"`,
  `"dates"`, `"notes"`, `"recs"`, `"facts"`, `"links"`, `"photos"`, `"tags"`,
  `"personTags"`, `"contactTypes"`, `"checkDismissals"`, `"plans"` ou
  `"arrangeReminders"`.
- `id` : l’`id` qu’avait l’enregistrement.
- `deletedAt` : le moment où il a été supprimé, sous forme d’heure ISO 8601 en
  UTC.

Supprimer une personne écrit une marque de suppression pour la personne et une pour
chacun de ses enregistrements de dates, notes, recommandations, infos
épinglées, liens, photo, `personTags` et `checkDismissals`, et la retire de
ses rendez-vous prévus et de ses rappels pour organiser (celui qui ne compte
plus personne est supprimé, avec une marque de suppression). Retirer une photo écrit
une marque de suppression pour celle-ci. Les marques de suppression de plus de 365 jours
sont omises du fichier et oubliées par l’appareil.

## Ce que vérifie l’import

FriendButlr vérifie tout le fichier avant d’écrire quoi que ce soit, et un
fichier qui échoue est rejeté en entier.

- `app` vaut `"friendbutlr"`, et `version` vaut `1`.
- `people`, `dates`, `notes` et `recs` sont des tableaux d’objets.
- Chaque personne a un `id`, un `name` et un `createdAt` non vides, et un
  `group` connu.
- Chaque date a un `id`, un `personId` et un `label` non vides, et des `month`
  et `day` entiers.
- Chaque note a un `id` et un `personId` non vides, un `kind` connu, un `text`
  qui est une chaîne, un `withIds` qui, s’il est présent, est un tableau de chaînes
  non vides, et une `date` qui est un vrai jour du calendrier au
  format `YYYY-MM-DD`. Une heure ISO 8601 complète est acceptée et lue comme
  le jour par lequel elle commence (`2024-05-01T09:00:00Z` donne
  `2024-05-01`) ; toute autre valeur, comme une chaîne vide ou le 30 février,
  fait échouer le fichier.
- Chaque recommandation a un `id`, un `personId` et un `title` non vides, et
  un `done` qui vaut `true` ou `false`.
- `facts` et `links`, s’ils sont présents, sont des tableaux d’objets.
- Chaque info épinglée a un `id`, un `personId`, un `label` et un `createdAt`
  non vides, et un `text` qui est une chaîne.
- Chaque lien a un `id`, un `fromId`, un `toId`, un `kind` et un `createdAt`
  non vides, et un `fromId` différent de son `toId`. Un lien dont le `kind`
  ne figure pas dans la liste de la section Liens est ignoré, et le reste du
  fichier est importé.
- `photos`, s’il est présent, est un tableau d’objets. Chaque photo a un `id`
  non vide, un `personId` égal à celui-ci, et un `data` qui est une URL de
  données en base64 de l’un des types d’image ci-dessus, contenant au plus
  100 Ko d’image. Une adresse web est refusée : FriendButlr ne télécharge
  jamais d’image.
- `tags` et `personTags`, s’ils sont présents, sont des tableaux d’objets.
  Chaque étiquette a un `id` et un `name` non vides (une fois les virgules et
  les points-virgules transformés en espaces) et, si elle a un `mergedInto`,
  un `mergedInto` non vide ; chaque enregistrement `personTags` a un `id`, un
  `personId` et un `tagId` non vides.
- `contactTypes`, s’il est présent, est un tableau d’objets, chacun avec un
  `id` et un `name` non vides et un `counts` qui vaut `true` ou `false`.
- `checkDismissals`, s’il est présent, est un tableau d’objets, chacun avec un
  `id`, un `personId` et un `check` non vides.
- `plans`, s’il est présent, est un tableau d’objets, chacun avec un `id` et
  un `createdAt` non vides, une `date` qui est un vrai jour du calendrier au
  format `YYYY-MM-DD`, un `personIds` qui est un tableau non vide de chaînes
  non vides, un `time` qui, s’il est présent, est au format `HH:MM`, un
  `place` et une `note` qui, s’ils sont présents, sont des chaînes, et un
  `loggedAt` non vide s’il est présent, et un `invites` qui, s’il est
  présent, est un objet dont les valeurs sont des chaînes.
- `arrangeReminders`, s’il est présent, est un tableau d’objets, chacun avec
  un `id` et un `createdAt` non vides, un `remindOn` qui est un vrai jour du
  calendrier au format `YYYY-MM-DD`, un `personIds` qui est un tableau non
  vide de chaînes non vides, une `note` qui, si elle est présente, est une
  chaîne, et un `purpose` qui, s’il est présent, est une chaîne ; quand il
  vaut `"general"`, `note` doit être présente et non vide.

- `tombstones`, s’il est présent, est un tableau d’objets, chacun avec une
  `table` et un `id` non vides.

Un `updatedAt` ou un `deletedAt` qui n’est pas une heure ISO 8601 ne fait pas
échouer le fichier : l’enregistrement compte comme le plus ancien, et la
marque de suppression est ignorée. Une valeur postérieure à l’horloge de l’appareil
qui importe est lue comme l’heure actuelle.

L’import ne vérifie pas que `month` et `day` sont dans les limites, qu’un
`personId`, `fromId` ou `toId` correspond à une personne du fichier, ni que
les champs facultatifs ont le bon type.
Les champs supplémentaires sont conservés tels quels.

## Comment l’import fusionne

Importer une sauvegarde, ainsi que Téléphone et ordinateur, fusionnent le
fichier avec l’appareil, pour que les deux aient pu être modifiés depuis leur
dernière rencontre. Pour chaque enregistrement :

- La copie dont le `updatedAt` est le plus récent est conservée, en entier.
  Les champs ne sont pas fusionnés un par un. En cas d’égalité exacte, la
  copie du fichier est conservée.
- Un enregistrement présent d’un seul côté est conservé.
- Une marque de suppression supprime l’enregistrement, sauf si le `updatedAt` de
  l’enregistrement est postérieur au `deletedAt` de la marque de suppression. Dans ce
  cas, l’enregistrement reste et la marque de suppression est abandonnée. Les pierres
  tombales sont conservées après une fusion ; ainsi, un fichier plus ancien
  qui contient encore l’enregistrement ne le fait pas revenir.
- Une personne qui reste de cette façon garde aussi les dates, notes,
  recommandations, infos épinglées, liens et photo supprimés en même temps.
- Un enregistrement qui désigne une personne supprimée (par `personId`,
  `fromId` ou `toId`) est supprimé avec elle. Un rendez-vous prévu ou un
  rappel pour organiser fait exception : une personne supprimée est retirée
  de ses `personIds`, et il n’est supprimé que lorsqu’il ne compte plus
  personne.
- Deux personnes ont au plus un lien. Si chaque côté a un lien pour les deux
  mêmes personnes sous un `id` différent, celui dont le `updatedAt` est le
  plus récent est conservé, ou, en cas d’égalité, celui dont l’`id` vient en
  premier dans l’ordre de tri, et l’autre est supprimé.
- Deux étiquettes affichées qui ont le même nom (sans tenir compte de la casse
  ni des espaces superflues) forment une seule étiquette. Chaque côté peut
  créer la même étiquette avant leur première fusion, et un renommage peut
  aboutir à un nom que l’autre côté utilise. L’étiquette dont l’`id` vient en
  premier dans l’ordre de tri est conservée, et l’autre reçoit un
  `mergedInto` qui la désigne, daté d’une milliseconde après son propre
  `updatedAt`.
- Un enregistrement `personTags` sur une étiquette qui a un `mergedInto` est
  déplacé vers l’étiquette au bout de cette chaîne : il est supprimé et
  remplacé par un enregistrement pour la même personne et cette étiquette. Si
  deux étiquettes se désignent l’une l’autre, celle dont l’`id` vient en
  premier dans l’ordre de tri perd son `mergedInto`.
- Un enregistrement `personTags` dont l’étiquette a été supprimée est supprimé
  avec elle, comme une note disparaît avec sa personne.
- Les types de contact suivent les mêmes règles, puis les types qui ont le
  même `name` (sans tenir compte de la casse ni des espaces) n’en forment plus
  qu’un. Un type ajouté par l’utilisateur avec le nom d’un type intégré est
  fondu dans le type intégré ; sinon, le type ajouté dont l’`id` vient en
  premier dans l’ordre de tri est conservé et les autres sont supprimés. Les
  notes d’un type supprimé reçoivent l’`id` du type conservé comme `kind`. Le
  type conservé est affiché si l’un de ceux qui y ont été fondus l’était.

« Plus récent » se juge selon l’horloge de chaque appareil ; un appareil dont
l’horloge est fausse peut donc gagner ou perdre un conflit à tort.

## En quoi la restauration diffère

Restaurer une sauvegarde sert à récupérer quelque chose supprimé par erreur,
ou à remplir un appareil neuf ou réinitialisé. Elle ignore les `tombstones` du
fichier, et un enregistrement du fichier supprimé depuis sur l’appareil
revient avec son `updatedAt` réglé sur l’heure de la restauration, pour que
la prochaine fusion le transmette à l’autre appareil. Les enregistrements
encore présents sur l’appareil sont fusionnés comme ci-dessus, et rien de ce
qui a été ajouté depuis la sauvegarde n’est retiré.

## Sauvegardes protégées par mot de passe

Quand un mot de passe de sauvegarde est défini, les sauvegardes que vous
exportez comme les sauvegardes automatiques sont écrites sous forme
d’enveloppe : un fichier JSON qui contient la sauvegarde ordinaire décrite
ci-dessus, chiffrée.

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

- `format` : toujours `"friendbutlr-encrypted-backup"`. Un fichier qui porte
  cette valeur est une enveloppe, pas une sauvegarde, et `version` est la
  version propre de l’enveloppe, le nombre `1`, distincte de celle de la
  sauvegarde.
- `kdf` : la façon dont la clé est obtenue à partir du mot de passe. `name`
  vaut `"PBKDF2"`, `hash` vaut `"SHA-256"`, `iterations` est le nombre de
  tours (600000 tel qu’écrit, et un lecteur doit utiliser la valeur du
  fichier) et `salt` est composé de 16 octets aléatoires en base64. Le mot de
  passe est pris en UTF-8 après normalisation Unicode NFKC, et la clé fait
  256 bits.
- `cipher` : `name` vaut `"AES-GCM"` et `iv` est composé de 12 octets
  aléatoires en base64, nouveaux pour chaque fichier.
- `data` : la sauvegarde chiffrée en base64. C’est le texte chiffré
  AES-256-GCM suivi de l’étiquette d’authentification de 16 octets, ce que
  renvoie WebCrypto. Il n’y a pas de données authentifiées supplémentaires.
  Une fois déchiffré, c’est le texte UTF-8 d’une sauvegarde ordinaire,
  exactement comme décrit sur cette page.
- Le base64 utilise l’alphabet standard avec remplissage (RFC 4648,
  section 4).

Le sel est créé quand le mot de passe est défini et réutilisé pour chaque
fichier écrit avec ce mot de passe. Le mot de passe lui-même n’est jamais
enregistré ; l’appareil conserve la clé dérivée pour que les sauvegardes
automatiques puissent être chiffrées sans vous le demander.

Comme l’étiquette d’authentification authentifie les données, un mauvais mot
de passe et un fichier modifié échouent de la même façon, et rien n’est
importé. FriendButlr refuse une enveloppe qui a un autre `version`,
`kdf.name`, `kdf.hash` ou `cipher.name`, un `iv` qui ne fait pas 12 octets, ou
un `iterations` supérieur à 10 000 000.

N’importe quelle implémentation de PBKDF2 et d’AES-GCM peut en ouvrir une.

## Fichiers de synchronisation chiffrés

Quand Chiffrer le fichier de synchronisation est activé (Paramètres, Téléphone
et ordinateur), le fichier de synchronisation `friendbutlr-sync.json`, et
toute copie qu’un appareil en écrit ou en envoie, est la même enveloppe qu’une
sauvegarde protégée par mot de passe, créée avec le mot de passe propre au
fichier de synchronisation plutôt qu’avec le mot de passe de sauvegarde. Il
s’ouvre avec Importer une sauvegarde et ce mot de passe comme n’importe quelle
sauvegarde protégée, et une fois déchiffré c’est un fichier de synchronisation
ordinaire.

Ce qui diffère, c’est le sel. Chaque appareil qui synchronise garde la même
clé : le premier appareil qui chiffre crée le sel, et un appareil qui trouve
un fichier dont il n’a pas de clé pour le `kdf.salt` et le `kdf.iterations`
demande le mot de passe une fois, crée la clé avec le sel de ce fichier et la
conserve, en écrivant avec elle chaque fichier suivant. Les appareils finissent
donc par partager un même sel, et chacun ouvre le fichier de l’autre sans rien
demander. Changer le mot de passe crée un nouveau sel ; chaque autre appareil
demande alors une fois le nouveau mot de passe.

Un lecteur ne doit pas écraser `friendbutlr-sync.json` sans l’avoir d’abord
ouvert et fusionné. FriendButlr n’écrit rien tant que le fichier est chiffré
avec un mot de passe qu’il n’a pas ou qu’on lui a mal donné : un appareil sans
le mot de passe laisse donc le fichier exactement tel quel.

Un appareil qui chiffre ne fusionne pas de lui-même un fichier de
synchronisation non chiffré, ni une copie `friendbutlr-sync-*.json` non
chiffrée : toute personne qui peut écrire dans le dossier aurait pu l’y
déposer, sans avoir besoin du mot de passe. Il demande d’abord (Fusionner, ou
Laisser tel quel). Fusionner fusionne le fichier et réécrit le fichier de
synchronisation chiffré ; Laisser tel quel ne fusionne rien de ces fichiers,
ne les retire pas et n’écrase pas un `friendbutlr-sync.json` non chiffré.
Désactiver le chiffrement signifie donc le désactiver sur chaque appareil.

Le serveur MCP (`mcp/`), si on lui donne le mot de passe, écrit ses fichiers
`friendbutlr-sync-ai-*.json` sous forme d’enveloppes avec le sel du fichier de
synchronisation, pour que l’app les ouvre avec la clé qu’elle conserve.

## Modifications prévues

Un chantier en cours étendra ce format. Il ajoutera sa propre section à cette
page lorsqu’il aboutira.

- Un mot de passe facultatif sur le fichier de sauvegarde (ticket 3).
