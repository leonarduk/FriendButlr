---
title: Format der Sicherungsdatei
permalink: /de/backup-format/
lang: de
description: "Das Format der FriendButlr-Sicherungsdatei: eine JSON-Datei mit dem ganzen Notizbuch, so beschrieben, dass sie sich ohne die App lesen lässt."
---

[English](../../backup-format/) · **Deutsch** · [Español](../../es/backup-format/) · [Français](../../fr/backup-format/) · [Português](../../pt/backup-format/)

# Das Format der FriendButlr-Sicherungsdatei

*Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung; diese Übersetzung kann hinter ihr zurückliegen.*

Eine FriendButlr-Sicherung ist eine einzige JSON-Datei, die alles im Notizbuch
enthält. Diese Seite beschreibt sie, damit die Daten auch ohne FriendButlr
gelesen werden können, von einem Menschen oder von einem anderen Programm. Sie
beschreibt Formatversion 1, also das, was FriendButlr 0.1.0 schreibt.

## Die Datei

- **Name**: `friendbutlr-backup-YYYY-MM-DD.json` für eine Sicherung, die du
  exportierst. Die automatischen Sicherungen, die in einem Ordner gespeichert
  werden (Einstellungen, Sicherungen), heißen
  `friendbutlr-auto-backup-YYYY-MM-DDTHH-MM-SSZ.json`, mit der Uhrzeit in UTC.
  Beim Import wird der Name nicht geprüft.
  Die Datei, die zwischen einem Telefon und einem Computer hin- und hergeht
  (Einstellungen, Handy und Computer), hat dasselbe Format unter dem festen
  Namen `friendbutlr-sync.json`. Kopien, deren Name mit `friendbutlr-sync`
  beginnt, auf den irgendetwas folgt, und mit `.json` endet, werden ebenfalls
  zusammengeführt. Der MCP-Server (`mcp/`) schreibt seine Änderungen als solche
  Kopien, `friendbutlr-sync-ai-<time>-<random>.json`, die nur die von ihm
  geänderten Datensätze und seine Löschvermerke enthalten.
- **Kodierung**: UTF-8-JSON, mit zwei Leerzeichen eingerückt.
- **Nicht verschlüsselt, außer du legst ein Sicherungspasswort fest**
  (Einstellungen, Sicherungen): Dann ist die Datei die Hülle, die unter
  „Passwortgeschützte Sicherungen“ beschrieben ist, und der unten beschriebene
  Inhalt steckt darin. Ohne Passwort kann jeder, der die Datei öffnen kann, sie
  auch lesen. Die Datei `friendbutlr-sync.json` (und ihre Kopien) folgt nicht
  dem Sicherungspasswort: Sie wird nur verschlüsselt, wenn „Sync-Datei
  verschlüsseln“ eingeschaltet ist, mit ihrem eigenen Passwort, wie unter
  „Verschlüsselte Sync-Dateien“ beschrieben.
- **Vollständig**: Jede Person, jedes Datum, jede Notiz, jede Empfehlung, jeder
  angeheftete Fakt, jede Verknüpfung zwischen Personen, jedes Foto, jedes
  Schlagwort und jede Kontaktart, die du geändert oder hinzugefügt hast, steht
  in der Datei.
  Einstellungen, die das Gerät selbst verwaltet, etwa ob Benachrichtigungen
  erlaubt sind, stehen nicht darin.

## Oberste Ebene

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

- `app`: immer `"friendbutlr"`.
- `version`: die Formatversion, die Zahl `1`. FriendButlr lehnt eine Datei mit
  jedem anderen Wert ab.
- `exportedAt`: wann die Datei geschrieben wurde, als ISO-8601-Zeit in UTC.
- `people`, `dates`, `notes`, `recs`: Arrays der unten beschriebenen
  Datensätze. Alle vier müssen vorhanden sein. Jedes davon darf leer sein.
- `facts`, `links`: Arrays der unten beschriebenen angehefteten Fakten und
  Verknüpfungen. Dateien, die geschrieben wurden, bevor es diese gab, lassen
  sie weg, und FriendButlr liest eine solche Datei so, als gäbe es keine.
- `photos`: ein Array der unten beschriebenen Fotos. Dateien, die geschrieben
  wurden, bevor es Fotos gab, lassen es weg, und FriendButlr liest eine solche
  Datei so, als gäbe es keine.
- `tags`, `personTags`: Arrays der Schlagwörter und der Angabe, welche Person
  welches Schlagwort trägt, wie unten beschrieben. Dateien, die geschrieben
  wurden, bevor es Schlagwörter gab, lassen sie weg und werden so gelesen, als
  gäbe es keine.
- `contactTypes`: die unten beschriebenen Kontaktarten. Dateien, die
  geschrieben wurden, bevor es diese gab, lassen es weg, und FriendButlr liest
  eine solche Datei so, als gäbe es nur die eingebauten Arten.
- `checkDismissals`: die Prüfungen unter „Angaben prüfen“, von denen die
  Nutzerin oder der Nutzer gesagt hat, dass sie für jemanden nicht gelten, wie
  unten beschrieben. Dateien, die geschrieben wurden, bevor es diese gab,
  lassen es weg und werden so gelesen, als gäbe es keine.
- `plans`: die unten beschriebenen geplanten Treffen. Dateien, die geschrieben
  wurden, bevor es diese gab, lassen es weg und werden so gelesen, als gäbe es
  keine. Eine Version, die geplante Treffen nicht kennt, ignoriert den
  Schlüssel: Sie importiert sie weder, noch löscht sie sie.
- `arrangeReminders`: die unten beschriebenen Erinnerungen, ein Treffen zu
  vereinbaren. Dateien, die geschrieben wurden, bevor es diese gab, lassen es
  weg und werden so gelesen, als gäbe es keine. Eine Version, die sie nicht
  kennt, ignoriert den Schlüssel, genau wie bei geplanten Treffen.

- `tombstones`: Vermerke über Löschungen, unten beschrieben. Dateien, die
  geschrieben wurden, bevor es diese gab, lassen es weg, und FriendButlr liest
  eine solche Datei so, als gäbe es keine.

Jeder Datensatz hat eine `id`, eine Zeichenkette, die innerhalb ihres Arrays
eindeutig ist. FriendButlr erzeugt eine zufällige UUID. Daten, Notizen,
Empfehlungen und angeheftete Fakten verweisen mit `personId` auf ihre Person.

Als optional gekennzeichnete Felder werden im Datensatz weggelassen, wenn sie
keinen Wert haben.

Jeder Datensatz in jedem Array kann außerdem `updatedAt` tragen: wann er
zuletzt auf irgendeinem Gerät geändert wurde, als ISO-8601-Zeit in UTC, zum
Beispiel `"2026-12-18T09:30:00.000Z"`. FriendButlr setzt es bei jeder
Änderung. In den Beispielen unten ist es weggelassen. Ein Datensatz ohne
dieses Feld, wie in Dateien, die geschrieben wurden, bevor es das Feld gab,
gilt als älter als jeder Datensatz, der es hat.

## Personen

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

- `name`: Text, Pflichtfeld, nicht leer. Der vollständige Name, wie er
  angezeigt wird. Er bleibt der maßgebliche Name: Versionen vor Vor- und
  Nachnamen lesen nur ihn, und ein Leseprogramm, das die Felder unten nicht
  kennt, kann sie ignorieren.
- `firstName`, `lastName`: optionaler Text, der Name in zwei Teilen. Sie
  werden zusammen mit `name` geschrieben, der dann immer aus den beiden Teilen
  besteht, verbunden durch ein Leerzeichen (`"Ada" + "Example"` ergibt
  `"Ada Example"`; jeder der beiden Teile darf fehlen, wie bei `"Cher"`).
  Datensätze aus älteren Versionen haben keinen von beiden. Eine ältere
  Version, die jemanden umbenennt, ändert `name` und lässt die Teile, wie sie
  waren. Ein Leseprogramm muss also prüfen, ob die Teile, von Leerraum
  befreit und verbunden, noch `name` ergeben (mehrere Leerzeichen hintereinander
  zählen dabei nicht); wenn nicht, gilt `name`, und die Teile werden
  ignoriert. Schreibende Programme dürfen nie Teile schreiben, die nicht
  `name` ergeben. Ein Datensatz ohne brauchbare Teile wird beim Lesen nicht
  umgeschrieben: Die App schlägt eine Aufteilung vor (Namen aufteilen) und
  speichert sie erst, wenn du das tust.
- `group`: einer der Werte `"friends"`, `"family"`, `"colleagues"`, `"other"`.
  Die Hauptgruppe der Person: Sie bestimmt die Farbe ihres Kreises und ist die
  einzige Gruppe, die eine ältere Version liest.
- `extraGroups`: optionale Liste der anderen Gruppen, in denen die Person
  ebenfalls ist, aus denselben vier Werten, in der obigen Reihenfolge. Sie
  enthält nie `group` selbst und keine Wiederholungen; eine Person in nur einer
  Gruppe hat keinen Schlüssel `extraGroups`. Eine Person ist in einer Gruppe,
  wenn diese ihre `group` ist oder hier aufgeführt wird. Das Lesen ist
  nachsichtig: Ein Wert, der keine Liste ist, gilt als nicht vorhanden, und
  eine unbekannte Gruppe, eine Wiederholung oder `group` selbst wird
  weggelassen, statt die Datei abzulehnen. Dateien, die geschrieben wurden,
  bevor Personen in mehreren Gruppen sein konnten, haben keine. Eine Version,
  die den Schlüssel nicht kennt, behält ihn, wenn sie den Datensatz
  zusammenführt oder bearbeitet (Datensätze werden als Ganzes zusammengeführt,
  und eine Bearbeitung ändert nur die Felder, die sie setzt), zeigt ihn aber
  nicht an; eine solche Version kann `group` auf eine Gruppe setzen, die hier
  bereits aufgeführt ist, und ein Leseprogramm entfernt sie dann wie oben
  beschrieben aus der Liste. Wenn zwei Personen mit „Doppelte finden“ einer
  älteren Version zusammengelegt werden, bleiben nur die `extraGroups` der
  behaltenen Person erhalten.
- `phone`, `email`, `about`: optionaler Text, so gespeichert, wie er eingegeben
  wurde.
- `address`: optionale Wohnadresse, ein Objekt, dessen Teile `line1`, `line2`,
  `city`, `region` (Grafschaft, Bundesstaat oder Provinz), `postcode` und
  `country` jeweils optionaler Text sind. Leere Teile werden weggelassen, und
  eine Person ohne Adresse hat keinen Schlüssel `address`. Eine Datei, deren
  `address` kein Objekt ist oder bei der einer dieser Teile etwas anderes als
  Text ist, wird als beschädigt abgelehnt. Andere Schlüssel darin werden
  behalten und ignoriert. Dateien, die geschrieben wurden, bevor es Adressen
  gab, haben keine, und eine Version, die Adressen nicht kennt, behält den
  Schlüssel, wenn sie den Datensatz zusammenführt, zeigt ihn aber nicht an.
- `timeZone`: optionaler Text, die Zeitzone, in der die Person lebt, als
  IANA-Name wie `"Europe/London"` oder `"America/New_York"`. Die App bietet die
  Zeitzonen an, die das Gerät kennt, und zeigt daraus die Ortszeit der Person
  an; sie schlägt eine Zeitzone nie online nach. Eine Person ohne Zeitzone hat
  keinen Schlüssel `timeZone`. Ein Wert, der kein Text ist oder leer ist, wird
  als nicht vorhanden gelesen, statt die Datei abzulehnen. Ein Name, den dieses
  Gerät nicht kennt, etwa von einem neueren Gerät, wird behalten, aber für ihn
  wird keine Ortszeit angezeigt. Dateien, die geschrieben wurden, bevor es
  Zeitzonen gab, haben keine, und eine Version, die den Schlüssel nicht kennt,
  behält ihn, wenn sie den Datensatz zusammenführt oder bearbeitet, zeigt ihn
  aber nicht an.
- `cadenceDays`: optionale ganze Zahl, die Anzahl der Tage, die du zwischen
  zwei Kontakten haben möchtest. Fehlt sie, gibt es keine Erinnerung, dich zu
  melden.
- `snoozedUntil`: optionales lokales Kalenderdatum, `YYYY-MM-DD`. Die
  Erinnerung, dich zu melden, wurde zurückgestellt und wird nicht vor diesem
  Datum fällig. Sie hat keine Wirkung mehr, sobald die Erinnerung ohnehin
  später fällig würde. Wenn du einen Kontakt einträgst, wird sie gelöscht.
- `closeness`: optional, wie nah du der Person stehst, einer der Werte
  `"inner"`, `"close"`, `"regular"`, `"wider"`, die nächste Stufe zuerst.
  Fehlt der Wert, ist keine Nähe-Stufe gesetzt. Es ist eine Bezeichnung, die
  du gewählt hast, keine Bewertung, und sie ändert `cadenceDays` nicht. Ein
  Leseprogramm, das auf einen Wert stößt, den es nicht kennt, sollte ihn als
  nicht gesetzt behandeln.
- `pausedSince`: optionales lokales Kalenderdatum, `YYYY-MM-DD`. Vorhanden,
  solange du die Erinnerungen für diese Person pausiert hast: Es wird keine
  Erinnerung, dich zu melden, angezeigt oder gemeldet, egal was
  `cadenceDays` und `snoozedUntil` sagen. Alles, was kein Datum ist, gilt als
  nicht pausiert.
- `pauseSilencesDates`: optional, `true` oder nicht vorhanden. Während der
  Pause werden auch die Daten der Person (Geburtstage und Ähnliches) weder
  angezeigt noch gemeldet. Wird ignoriert, wenn die Person nicht pausiert ist.
- `resumedOn`: optionales lokales Kalenderdatum, `YYYY-MM-DD`, der Tag, an dem
  die Erinnerungen nach einer Pause zuletzt fortgesetzt wurden. Der Abstand bis
  zur nächsten Erinnerung, dich zu melden, zählt ab diesem Tag, wenn er nach
  dem letzten Kontakt liegt, sodass die Person durch das Fortsetzen nicht
  überfällig wird.
- `createdAt`: wann die Person hinzugefügt wurde, als ISO-8601-Zeit in UTC.

## Wichtige Tage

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

- `label`: Text, Pflichtfeld, zum Beispiel „Geburtstag“.
- `month`: ganze Zahl, 1 bis 12.
- `day`: ganze Zahl, 1 bis 31.
- `year`: optionale ganze Zahl. Wird weggelassen, wenn das Jahr nicht bekannt
  ist.
- `acknowledgedOn`: optionales lokales Kalenderdatum, `YYYY-MM-DD`: der Tag
  des Vorkommens, das in Demnächst abgehakt wurde. Solange es dem Tag
  entspricht, auf den der Tag als Nächstes fällt, steht dieses Vorkommen nicht
  in Demnächst; das Vorkommen im nächsten Jahr passt nicht mehr dazu und wird
  wieder angezeigt. Erinnerungen, das Widget und „Tage drucken“ beachten es
  nicht. Ein Wert, der kein echter Kalendertag als `YYYY-MM-DD` ist, wird beim
  Import weggelassen, statt die Datei abzulehnen.

## Notizen

```
{
  "id": "a3a1b2de-9c1f-4b62-b7a0-6d2f4f1f9e03",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "date": "2026-12-01",
  "kind": "call",
  "text": "Talked about the move."
}
```

- `date`: das lokale Kalenderdatum des Gesprächs, als `YYYY-MM-DD`.
- `kind`: einer der Werte `"call"`, `"met"`, `"message"`, `"caughtup"`,
  `"note"`. `"caughtup"` ist ein Kontakt, der mit der Schaltfläche „Heute
  gemeldet“ mit einem Tippen eingetragen wurde. Jede Art außer `"note"`
  zählt als Kontakt für die Erinnerungen, dich zu melden.
- `text`: Text. Darf leer sein.
- `withIds`: optionale Liste von Personen-ids: die anderen, die dabei waren,
  wenn der Eintrag für mehrere Personen auf einmal notiert wurde („Mit anderen“
  oder „Notieren“ bei einem geplanten Treffen). Jede von ihnen hat ihre eigene
  Notiz mit eigener `id`; dies lässt die App nur „Mit Anna und Ben“ anzeigen.
  Wird eine Person gelöscht, wird sie daraus entfernt, aber es kann noch
  jemanden nennen, der vor einem Abgleich auf einem anderen Gerät gelöscht
  wurde; diese Person wird dann bei der Anzeige ausgelassen. Fehlt, wenn der
  Eintrag für eine Person notiert wurde.

## Empfehlungen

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

- `title`: Text, Pflichtfeld, nicht leer.
- `category`: Text, den du eingegeben hast, zum Beispiel „Buch“. Darf leer
  sein.
- `done`: `true`, wenn du sie abgehakt hast, sonst `false`.
- `createdAt`: wann sie hinzugefügt wurde, als ISO-8601-Zeit in UTC.

## Angeheftete Fakten

```
{
  "id": "e7d6c5b4-a392-4817-9f6e-5d4c3b2a1f05",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "label": "Partner",
  "text": "Sam",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `label`: Text, Pflichtfeld, nicht leer, von dir eingegeben, zum Beispiel
  „Partner“ oder „Geschenkideen“. Eine Bezeichnung ist eingebaut: Ein Import
  von Facebook-Freunden schreibt `"Facebook friend since"`, immer auf
  Englisch, und die App zeigt sie in ihrer eigenen Sprache an.
- `text`: Text. FriendButlr speichert keinen angehefteten Fakt mit leerem
  `text`. Bei `"Facebook friend since"` ist es der Monat als `YYYY-MM` (zum
  Beispiel `"2014-05"`), angezeigt als Monat und Jahr in der Sprache der App;
  jeder andere Text unter dieser Bezeichnung wird so angezeigt, wie er
  geschrieben ist.
- `createdAt`: wann er angeheftet wurde, als ISO-8601-Zeit in UTC. Fakten
  werden in dieser Reihenfolge angezeigt.

## Verknüpfungen

Eine Verknüpfung verbindet zwei Personen im Notizbuch. Es gibt einen Datensatz
für das Paar, nicht einen für jede Person.

```
{
  "id": "f8e7d6c5-b4a3-4928-8a7f-6e5d4c3b2a06",
  "fromId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "toId": "1c0a7d2f-5a6f-4d69-8e1f-3a2a6e2d8b12",
  "kind": "friend",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `fromId`, `toId`: die `id` der beiden Personen. Sie müssen sich
  unterscheiden.
- `kind`: einer der Werte `"family"`, `"friend"`, `"colleague"`, `"knows"`,
  dieselben vier wie bei den Gruppen. Das sind feste Bezeichner, die nie
  übersetzt werden. Jede Art ist symmetrisch: Die Reihenfolge von `fromId` und
  `toId` hat keine Bedeutung. `"family"` ist irgendein Verwandter oder eine
  Verwandte, `"friend"` ein Freund oder eine Freundin, `"colleague"` jemand,
  mit dem die Person zusammenarbeitet oder zusammengearbeitet hat, und
  `"knows"` sagt nur, dass die beiden Personen sich kennen.
- Ältere Versionen haben die Familienbeziehung genauer gespeichert:
  `"partner"`, `"parent"`, `"sibling"`, `"grandparent"`, `"auntUncle"` und
  `"cousin"` (bei `"parent"`, `"grandparent"` und `"auntUncle"` war `fromId`
  die ältere Person). Diese Version liest jede davon als `"family"`, überall
  wo Verknüpfungen hereinkommen (ein Import, eine Wiederherstellung, eine
  Zusammenführung, ein Sync-Ordner und der MCP-Server), und schreibt die
  bereits auf dem Gerät vorhandenen beim ersten Öffnen als `"family"` um, mit
  einem neuen `updatedAt`. So gewinnt die umgeschriebene Verknüpfung die
  Zusammenführung auf einem Gerät, das noch eine ältere Version hat, und dieses
  zeigt sie dann als sonstige Familie an. Eine Datei sollte diese Arten nicht
  enthalten; sie werden nie wieder geschrieben.
- Eine Verknüpfung mit irgendeinem anderen `kind` wird bei Import,
  Zusammenführung und Synchronisierung weggelassen, nicht abgelehnt: Sie wurde
  von einer neueren Version angelegt, und der Rest der Datei wird wie üblich
  gelesen. Das Gerät, das sie angelegt hat, behält sie, denn einen Datensatz
  wegzulassen heißt nicht, ihn zu löschen: Nur ein Löschvermerk löscht. Eine
  Version, die eine Verknüpfung weglässt, lässt sie auch in der Sync-Datei
  weg, die sie zurückschreibt. Die Verknüpfung fehlt in dieser Datei also,
  bis das neuere Gerät das nächste Mal synchronisiert und sie wieder
  schreibt, und das neuere Gerät behält beim Zusammenführen dieser Datei seine
  eigene Kopie.
- `"friend"` ist in dieser Version neu. Ältere Versionen lassen
  Freundschafts-Verknüpfungen wie oben beschrieben weg, sodass ein älteres
  Gerät im selben Sync-Ordner sie weder anzeigt noch löscht. Zwei Fälle ändern
  dort doch eine: Wenn auf dem älteren Gerät eine Person gelöscht wird, werden
  wie auf jedem Gerät alle ihre Verknüpfungen gelöscht, auch
  Freundschafts-Verknüpfungen; und wenn auf dem älteren Gerät, das die
  Freundschafts-Verknüpfung nicht sieht, dieselben zwei Personen erneut
  verknüpft werden, entsteht eine zweite Verknüpfung für das Paar. Dann wird
  die spätere der beiden behalten (siehe „Wie der Import zusammenführt“), und
  die Freundschafts-Verknüpfung ist womöglich die, die gelöscht wird.
  `"colleague"` und `"knows"` kennen auch ältere Versionen, und `"family"`
  jede Version, die Verknüpfungen zu sonstiger Familie hat; eine ältere
  Version ohne diese lässt `"family"`-Verknüpfungen auf dieselbe Weise weg.
- Version 0.1.0 hat keine Verknüpfungen und ignoriert `links` ganz.
  Unveröffentlichte Builds, die zwischen ihr und `"knows"` entstanden sind und
  nur `"partner"`, `"parent"` und `"sibling"` kannten, lehnen eine Datei, die
  irgendeine andere Art enthält, als beschädigt ab und importieren nichts
  daraus; beim Synchronisieren über einen Ordner lässt ein solcher Build die
  Datei im Ordner, wie sie ist, statt sie zu überschreiben.
- `createdAt`: wann die Verknüpfung angelegt wurde, als ISO-8601-Zeit in UTC.

## Fotos

Das Foto einer Person, höchstens eines pro Person.

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "data": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD..."
}
```

- `id`: die `id` der Person. Die `id` eines Fotos ist immer die seiner
  Person, sodass zwei Geräte, die jeweils ein Foto für dieselbe Person
  hinzufügen, eines behalten, nicht zwei.
- `personId`: derselbe Wert wie `id`.
- `data`: das Bild als Data-URL (RFC 2397) mit base64-Inhalt. FriendButlr
  schreibt ein quadratisches JPEG von höchstens 256 mal 256 Pixeln mit der
  Qualität 0.8, typischerweise etwa 14 KB Bild und 19 KB Text, ohne EXIF- oder
  andere Metadaten.
  Gelesen werden `image/jpeg`, `image/png`, `image/gif` und `image/webp`, bis
  zu 100 KB (102.400 Byte) Bild.

Fotos haben eine eigene Liste statt eines Felds bei der Person, damit ein auf
einem Gerät hinzugefügtes Foto und, sagen wir, eine auf einem anderen Gerät
geänderte Telefonnummer beide eine Zusammenführung überstehen (Datensätze
werden als Ganzes zusammengeführt, siehe unten). Eine Sicherung von 150
Personen, die alle ein Foto haben, ist etwa 2,9 MB groß, ohne Fotos etwa
45 KB.

## Schlagwörter

Ein Schlagwort ist ein Name, den du dir ausdenkst, etwa „Chor“, und den du
beliebig vielen Personen zusätzlich zu ihrer Gruppe gibst. Es gibt einen
Datensatz pro Schlagwort in `tags` und einen Datensatz pro Person, die ein
Schlagwort trägt, in `personTags`.

```
{
  "id": "9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07",
  "name": "Choir",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `name`: Text, Pflichtfeld, nicht leer. Zwei angezeigte Schlagwörter haben
  nie denselben Namen, ohne Rücksicht auf Groß- und Kleinschreibung und
  überzählige Leerzeichen. Ein Name enthält nie ein Komma oder ein Semikolon:
  Der Import macht daraus Leerzeichen, und ein Name, der dadurch leer wird,
  lässt die Datei scheitern.
- `createdAt`: wann das Schlagwort angelegt wurde, als ISO-8601-Zeit in UTC.
- `mergedInto`: optional, die `id` eines anderen Schlagworts. Das Schlagwort
  wurde in jenes überführt (auf dessen Namen umbenannt, oder derselbe Name
  wurde auf zwei Geräten angelegt) und wird nicht mehr angezeigt. Es bleibt
  erhalten, damit bei einem Gerät, das Personen noch damit versieht, diese
  Zuordnungen beim Zusammenführen auf das andere Schlagwort verschoben werden.

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11|9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "tagId": "9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07"
}
```

- `personId`: die `id` der Person.
- `tagId`: die `id` des Schlagworts.
- `id`: `personId` und `tagId`, verbunden durch `|`, sodass eine Person ein
  Schlagwort auf jedem Gerät höchstens einmal trägt.

Wenn du ein Schlagwort umbenennst, ändert sich nur sein Datensatz in `tags`.
Wenn du ein Schlagwort löschst, werden es selbst, seine Datensätze in
`personTags` und die in es überführten Schlagwörter gelöscht, aber keine
Person.

## Kontaktarten

Die eingebauten Arten von Einträgen brauchen keinen Datensatz. Ein Datensatz
entsteht erst, wenn du eine eingebaute Art umbenennst oder ausblendest oder
eine eigene Art hinzufügst. Ein Notizbuch, dessen Arten nie geändert wurden,
hat also ein leeres `contactTypes`.

```
{
  "id": "type:9a4c2e71-3b5d-4f08-a6e2-1d7b8c0f5e33",
  "name": "Video call",
  "counts": true,
  "hidden": true,
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `id`: bei einer eingebauten Art deren `kind` (zum Beispiel `"call"`). Bei
  einer Art, die du hinzugefügt hast, `"type:"` gefolgt von einer zufälligen
  UUID. Die ID enthält nie den Namen, sodass der alte Name einer umbenannten
  Art nirgends erhalten bleibt.
- `name`: der angezeigte Name, Pflichtfeld, nicht leer, höchstens 40 Zeichen.
  Bei einer eingebauten Art, die du nicht umbenannt hast (sondern zum Beispiel
  nur ausgeblendet), ist es der englische Name der Art (`"Call"`,
  `"Met up"`, `"Message"`, `"Caught up"`, `"Note"`), egal in welcher Sprache
  die App ist; die App zeigt ihn in ihrer eigenen Sprache an.
- `counts`: `true`, wenn ein Eintrag dieser Art als Kontakt für die
  Erinnerungen, dich zu melden, zählt. Bei einer eingebauten Art wird es
  ignoriert: Diese behalten ihr übliches Verhalten.
- `hidden`: optional, `true`, wenn die Art beim Eintragen nicht angeboten
  wird. Arten werden ausgeblendet statt gelöscht, sodass Einträge, die eine
  solche Art verwenden, ihren Namen und ihr `counts` behalten.
- `createdAt`: wann der Datensatz angelegt wurde, als ISO-8601-Zeit in UTC.
  Hinzugefügte Arten werden in dieser Reihenfolge aufgelistet.

## Ausgeblendete Prüfungen

„Angaben prüfen“ listet Personen ohne Geburtstag, ohne E-Mail-Adresse, ohne
Telefonnummer, ohne Wohnadresse oder ohne Verknüpfung zu jemand anderem auf.
Wenn du sagst, dass eine dieser Prüfungen für jemanden nicht gilt (eine
Großmutter, die keine E-Mail nutzt), wird das als ein Datensatz gespeichert:

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11|email",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "check": "email"
}
```

- `personId`: die `id` der Person.
- `check`: welche Prüfung, einer der Werte `"birthday"`, `"email"`,
  `"phone"`, `"address"` oder `"links"`. Eine Prüfung, die diese Version nicht
  kennt, wird behalten und ignoriert.
- `id`: `personId` und `check`, verbunden durch `|`, sodass dieselbe Wahl auf
  zwei Geräten ein einziger Datensatz ist.

Machst du die Wahl rückgängig, wird der Datensatz gelöscht, wobei ein
Löschvermerk geschrieben wird. Werden zwei Personen unter „Doppelte finden“
zusammengelegt, wandern die Datensätze der anderen Person zur behaltenen
Person.

## Geplante Treffen

Ein Treffen, das du mit einer oder mehreren Personen vorhast:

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

- `date`: der Tag, als `YYYY-MM-DD`.
- `time`: optional, die Ortszeit als `HH:MM`.
- `personIds`: die `id` jeder Person in der Planung, mindestens eine.
- `place`, `note`: optionaler Text.
- `invites`: optional, die Gästeliste, von Hand geführt: der Stand jeder
  Person unter ihrer `id`, einer von `"invited"` (eingeladen, noch keine
  Antwort), `"coming"` (kommt), `"maybe"` (vielleicht) oder `"declined"`
  (kann nicht). Wer keinen Eintrag hat, wurde noch nicht gefragt. Es stehen
  nur Personen aus `personIds` darin. Ein geplantes Treffen ohne dieses Feld,
  oder in dem niemand einen Stand hat, ist ein einfaches Treffen. Einen Stand,
  den diese Version nicht kennt (aus einer späteren), behält sie und liest ihn
  als keinen. Versionen von vor den Gästelisten übergehen das Feld. Mit
  Gästeliste trägt „Notieren“ die Notiz `"met"` nur für die mit `"coming"`
  ein, und für die mit `"maybe"`, wenn du sagst, dass sie auch da waren.
- `createdAt`: wann es hinzugefügt wurde, als ISO-8601-Zeit in UTC.
- `loggedAt`: optional. Wird gesetzt, wenn du gesagt hast, dass es
  stattgefunden hat, wodurch für jede Person eine Notiz „Getroffen“ (Art
  `"met"`) am `date` eingetragen wurde. Ein geplantes Treffen ohne dieses Feld
  steht noch bevor oder wurde noch nicht abgefragt.

Wird eine Person gelöscht, wird sie aus jedem geplanten Treffen
herausgenommen, und ein Treffen, in dem niemand mehr übrig ist, wird gelöscht.
Ein geplantes Treffen, von dem du gesagt hast, dass es nicht stattgefunden
hat, wird gelöscht. Werden zwei Personen unter „Doppelte finden“
zusammengelegt, kommt die behaltene Person in die geplanten Treffen der
anderen Person. Eine gelöschte Person verschwindet auch aus `invites`; beim
Zusammenlegen übernimmt die behaltene Person den Stand der anderen, wenn sie
dort selbst keinen hat.

## Erinnerungen, ein Treffen zu vereinbaren, und allgemeine Erinnerungen

Eine Erinnerung aus „Ans Verabreden erinnern“, dich an einem
bestimmten Tag bei einer oder mehreren Personen zu melden, um ein Treffen
festzumachen, dessen Datum noch nicht feststeht, oder, mit `purpose`
`"general"`, eine einmalige Erinnerung aus „Erinnere mich an etwas“, an einem
bestimmten Tag etwas für sie zu tun („Ihr frohe Weihnachten wünschen“):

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

- `personIds`: die `id` jeder Person darin, mindestens eine.
- `remindOn`: der Tag der Erinnerung, als `YYYY-MM-DD`. „Eine Woche
  später“ verschiebt ihn.
- `note`: bei einer Erinnerung, ein Treffen zu vereinbaren, optionaler Text;
  bei einer allgemeinen Erinnerung das, was zu tun ist (Pflichtfeld, und die
  Erinnerung wird damit betitelt).
- `purpose`: `"general"` für eine allgemeine Erinnerung. Fehlt es, ist es eine
  Erinnerung, ein Treffen zu vereinbaren, wie in Dateien, die geschrieben
  wurden, bevor es allgemeine Erinnerungen gab; die App schreibt es nur bei
  einer allgemeinen Erinnerung. Jeder andere Text wird behalten und als
  Erinnerung, ein Treffen zu vereinbaren, gelesen. Eine Version, die
  allgemeine Erinnerungen nicht kennt, zeigt eine solche also als Erinnerung,
  ein Treffen zu vereinbaren (mit ihrer Notiz), statt sie zu verlieren.
- `createdAt`: wann sie hinzugefügt wurde, als ISO-8601-Zeit in UTC.

Eine Erinnerung, ein Treffen zu vereinbaren, hält die Erinnerungen, dich bei
ihren Personen zu melden, bis zum Tag nach ihr zurück; eine allgemeine
Erinnerung tut das nicht. „Erledigt“ und „Treffen planen“ (das an ihrer
Stelle ein geplantes Treffen speichert) löschen sie.
Wird eine Person gelöscht, wird sie aus jeder Erinnerung herausgenommen, und
eine Erinnerung, in der niemand mehr übrig ist, wird gelöscht; werden zwei
Personen unter „Doppelte finden“ zusammengelegt, kommt die behaltene Person
in die Erinnerungen der anderen Person.

## Löschvermerke

Ein Löschvermerk hält fest, dass ein Datensatz gelöscht wurde, damit er beim
Zusammenführen der Datei in ein anderes Gerät auch dort gelöscht wird.

```
{
  "table": "people",
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "deletedAt": "2026-12-18T09:30:00.000Z"
}
```

- `table`: das Array, in dem der Datensatz stand: `"people"`, `"dates"`,
  `"notes"`, `"recs"`, `"facts"`, `"links"`, `"photos"`, `"tags"`,
  `"personTags"`, `"contactTypes"`, `"checkDismissals"`, `"plans"` oder
  `"arrangeReminders"`.
- `id`: die `id`, die der Datensatz hatte.
- `deletedAt`: wann er gelöscht wurde, als ISO-8601-Zeit in UTC.

Wird eine Person gelöscht, wird ein Löschvermerk für die Person geschrieben
und je einer für jedes ihrer Daten, jede Notiz, jede Empfehlung, jeden
angehefteten Fakt, jede Verknüpfung, ihr Foto und jeden ihrer Datensätze in
`personTags` und `checkDismissals`, und sie wird aus ihren geplanten Treffen
und Erinnerungen, ein Treffen zu vereinbaren, herausgenommen (eines, in dem
niemand mehr übrig ist, wird gelöscht, mit einem Löschvermerk). Wird ein Foto
entfernt, wird ein Löschvermerk dafür geschrieben. Löschvermerke, die älter
als 365 Tage sind, werden nicht mehr in die Datei geschrieben und vom Gerät
vergessen.

## Was der Import prüft

FriendButlr prüft die ganze Datei, bevor es irgendetwas schreibt, und eine
Datei, die eine Prüfung nicht besteht, wird als Ganzes abgelehnt.

- `app` ist `"friendbutlr"`, und `version` ist `1`.
- `people`, `dates`, `notes` und `recs` sind Arrays von Objekten.
- Jede Person hat eine nicht leere `id`, einen nicht leeren `name` und ein
  nicht leeres `createdAt` sowie eine bekannte `group`.
- Jedes Datum hat eine nicht leere `id`, `personId` und `label` sowie
  ganzzahlige Werte für `month` und `day`.
- Jede Notiz hat eine nicht leere `id` und `personId`, eine bekannte `kind`,
  einen `text`, der eine Zeichenkette ist, ein `withIds`, das, falls
  vorhanden, eine Liste nicht leerer Zeichenketten ist, und ein `date`, das ein echter
  Kalendertag als `YYYY-MM-DD` ist. Eine vollständige ISO-8601-Zeit wird
  akzeptiert und als der Tag gelesen, mit dem sie beginnt
  (`2024-05-01T09:00:00Z` ist `2024-05-01`); alles andere, etwa eine leere
  Zeichenkette oder der 30. Februar, lässt die Datei scheitern.
- Jede Empfehlung hat eine nicht leere `id`, `personId` und `title` sowie ein
  `done`, das `true` oder `false` ist.
- `facts` und `links` sind, wenn vorhanden, Arrays von Objekten.
- Jeder angeheftete Fakt hat eine nicht leere `id`, `personId`, `label` und
  `createdAt` sowie einen `text`, der eine Zeichenkette ist.
- Jede Verknüpfung hat eine nicht leere `id`, `fromId`, `toId`, `kind` und
  `createdAt` sowie eine `fromId`, die sich von ihrer `toId` unterscheidet.
  Eine Verknüpfung, deren `kind` nicht unter „Verknüpfungen“ aufgeführt ist,
  wird übersprungen, und der Rest der Datei wird importiert.
- `photos` ist, wenn vorhanden, ein Array von Objekten. Jedes Foto hat eine
  nicht leere `id`, eine `personId`, die ihr gleicht, und ein `data`, das eine
  base64-Data-URL eines der oben genannten Bildtypen ist und höchstens 100 KB
  Bild enthält. Eine Webadresse wird abgelehnt: FriendButlr lädt nie ein Bild
  aus dem Netz.
- `tags` und `personTags` sind, wenn vorhanden, Arrays von Objekten. Jedes
  Schlagwort hat eine nicht leere `id` und einen nicht leeren `name` (nachdem
  Kommas und Semikolons zu Leerzeichen geworden sind) und, falls es ein
  `mergedInto` hat, ein nicht leeres; jeder Datensatz in `personTags` hat eine
  nicht leere `id`, `personId` und `tagId`.
- `contactTypes` ist, wenn vorhanden, ein Array von Objekten, jeweils mit
  einer nicht leeren `id` und einem nicht leeren `name` sowie einem `counts`,
  das `true` oder `false` ist.
- `checkDismissals` ist, wenn vorhanden, ein Array von Objekten, jeweils mit
  einer nicht leeren `id`, `personId` und `check`.
- `plans` ist, wenn vorhanden, ein Array von Objekten, jeweils mit einer nicht
  leeren `id` und einem nicht leeren `createdAt`, einem `date`, das ein echter
  Kalendertag als `YYYY-MM-DD` ist, einem `personIds`, das ein nicht leeres
  Array nicht leerer Zeichenketten ist, einer `time`, die, falls vorhanden,
  `HH:MM` ist, einem `place` und einer `note`, die, falls vorhanden,
  Zeichenketten sind, einem nicht leeren `loggedAt`, falls vorhanden, und
  einem `invites`, das, falls vorhanden, ein Objekt mit Zeichenketten als
  Werten ist.
- `arrangeReminders` ist, wenn vorhanden, ein Array von Objekten, jeweils mit
  einer nicht leeren `id` und einem nicht leeren `createdAt`, einem
  `remindOn`, das ein echter Kalendertag als `YYYY-MM-DD` ist, einem
  `personIds`, das ein nicht leeres Array nicht leerer Zeichenketten ist,
  einer `note`, die, falls vorhanden, eine Zeichenkette ist, und einem
  `purpose`, das, falls vorhanden, eine Zeichenkette ist; ist es
  `"general"`, muss `note` vorhanden und nicht leer sein.

- `tombstones` ist, wenn vorhanden, ein Array von Objekten, jeweils mit einem
  nicht leeren `table` und einer nicht leeren `id`.

Ein `updatedAt` oder `deletedAt`, das keine ISO-8601-Zeit ist, lässt die Datei
nicht scheitern: Der Datensatz gilt als der älteste, und der Löschvermerk wird
ignoriert. Eines, das später liegt als die Uhr des importierenden Geräts, wird
als die aktuelle Zeit gelesen.

Der Import prüft nicht, ob `month` und `day` im gültigen Bereich liegen, ob
eine `personId`, `fromId` oder `toId` zu einer Person in der Datei passt oder
ob optionale Felder den richtigen Typ haben.
Zusätzliche Felder werden unverändert behalten.

## Wie der Import zusammenführt

„Sicherung importieren“ und „Handy und Computer“ führen die Datei so mit dem
Gerät zusammen, dass beide seit ihrem letzten Abgleich bearbeitet worden sein
können. Für jeden Datensatz gilt:

- Die Kopie mit dem späteren `updatedAt` wird behalten, als Ganzes. Felder
  werden nicht einzeln zusammengeführt. Bei exaktem Gleichstand wird die Kopie
  aus der Datei behalten.
- Ein Datensatz, den nur eine Seite hat, wird behalten.
- Ein Löschvermerk löscht den Datensatz, es sei denn, das `updatedAt` des
  Datensatzes liegt nach dem `deletedAt` des Löschvermerks. In diesem Fall
  bleibt der Datensatz, und der Löschvermerk wird verworfen. Löschvermerke
  bleiben nach einer Zusammenführung erhalten, damit eine ältere Datei, die
  den Datensatz noch enthält, ihn nicht zurückbringt.
- Eine Person, die auf diese Weise bleibt, behält auch die Daten, Notizen,
  Empfehlungen, angehefteten Fakten, Verknüpfungen und das Foto, die zur
  selben Zeit gelöscht wurden.
- Ein Datensatz, der auf eine gelöschte Person verweist (über `personId`,
  `fromId` oder `toId`), wird mit ihr gelöscht. Ein geplantes Treffen oder eine
  Erinnerung, ein Treffen zu vereinbaren, ist die Ausnahme: Eine gelöschte
  Person wird aus ihren `personIds` herausgenommen, und gelöscht wird es oder
  sie erst, wenn niemand mehr darin übrig ist.
- Zwei Personen haben höchstens eine Verknüpfung. Wenn jede Seite eine
  Verknüpfung für dieselben zwei Personen unter einer anderen `id` hat, wird
  die mit dem späteren `updatedAt` behalten, bei Gleichstand die, deren `id`
  in der Sortierung zuerst kommt, und die andere wird gelöscht.
- Zwei angezeigte Schlagwörter mit demselben Namen (ohne Rücksicht auf Groß-
  und Kleinschreibung und überzählige Leerzeichen) sind ein Schlagwort. Jede
  Seite kann dasselbe Schlagwort anlegen, bevor sie zum ersten Mal
  zusammengeführt werden, und eine Umbenennung kann auf einen Namen treffen,
  den die andere Seite verwendet. Das Schlagwort, dessen `id` in der Sortierung
  zuerst kommt, wird behalten, und das andere bekommt ein `mergedInto`, das auf
  es verweist, datiert eine Millisekunde nach seinem eigenen `updatedAt`.
- Ein Datensatz in `personTags` zu einem Schlagwort mit `mergedInto` wird auf
  das Schlagwort am Ende dieser Kette verschoben: gelöscht und ersetzt durch
  einen für dieselbe Person und dieses Schlagwort. Wenn zwei Schlagwörter
  jeweils auf das andere verweisen, verliert das, dessen `id` in der
  Sortierung zuerst kommt, sein `mergedInto`.
- Ein Datensatz in `personTags`, dessen Schlagwort gelöscht wurde, wird mit
  ihm gelöscht, so wie eine Notiz mit ihrer Person geht.
- Kontaktarten folgen denselben Regeln, und danach werden Arten mit demselben
  `name` (ohne Rücksicht auf Groß- und Kleinschreibung und Leerzeichen) zu
  einer. Eine von dir hinzugefügte Art mit dem Namen einer eingebauten Art geht
  in der eingebauten auf; ansonsten wird die hinzugefügte Art behalten, deren
  `id` in der Sortierung zuerst kommt, und die anderen werden gelöscht.
  Notizen einer gelöschten Art bekommen die `id` der behaltenen Art als ihre
  `kind`. Die behaltene Art wird angezeigt, wenn eine der in ihr
  aufgegangenen Arten angezeigt wurde.

„Später“ richtet sich nach der Uhr des jeweiligen Geräts. Ein Gerät, dessen
Uhr falsch geht, kann also einen Konflikt gewinnen oder verlieren, den es
nicht gewinnen oder verlieren sollte.

## Worin sich das Wiederherstellen unterscheidet

„Aus Sicherung wiederherstellen“ ist dafür da, versehentlich Gelöschtes
zurückzuholen, oder für ein neues oder zurückgesetztes Gerät. Es ignoriert die
`tombstones` der Datei, und ein Datensatz in der Datei, der seitdem auf dem
Gerät gelöscht wurde, kommt zurück, wobei sein `updatedAt` auf den Zeitpunkt
der Wiederherstellung gesetzt wird, damit die nächste Zusammenführung ihn auf
das andere Gerät bringt. Datensätze, die noch auf dem Gerät sind, werden wie
oben beschrieben zusammengeführt, und nichts, was seit der Sicherung
hinzugekommen ist, wird entfernt.

## Passwortgeschützte Sicherungen

Wenn ein Sicherungspasswort festgelegt ist, werden sowohl die Sicherungen, die
du exportierst, als auch die automatischen als Hülle geschrieben: eine
JSON-Datei, die die oben beschriebene gewöhnliche Sicherung verschlüsselt
enthält.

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

- `format`: immer `"friendbutlr-encrypted-backup"`. Eine Datei mit diesem Wert
  ist eine Hülle, keine Sicherung, und `version` ist die eigene Version der
  Hülle, die Zahl `1`, unabhängig von der der Sicherung.
- `kdf`: wie der Schlüssel aus dem Passwort erzeugt wird. `name` ist
  `"PBKDF2"`, `hash` ist `"SHA-256"`, `iterations` ist die Anzahl der Runden
  (600000 beim Schreiben, und ein Leseprogramm sollte den Wert aus der Datei
  verwenden) und `salt` sind 16 zufällige Bytes in base64. Das Passwort wird
  als UTF-8 nach Unicode-NFKC-Normalisierung verwendet, und der Schlüssel hat
  256 Bit.
- `cipher`: `name` ist `"AES-GCM"`, und `iv` sind 12 zufällige Bytes in
  base64, für jede Datei neu.
- `data`: die verschlüsselte Sicherung in base64. Es ist der
  AES-256-GCM-Chiffretext mit angehängtem 16-Byte-Authentifizierungs-Tag, also
  das, was WebCrypto zurückgibt. Es gibt keine zusätzlichen authentifizierten
  Daten. Entschlüsselt ist es der UTF-8-Text einer gewöhnlichen Sicherung,
  genau wie auf dieser Seite beschrieben.
- Base64 ist das Standardalphabet mit Auffüllung (RFC 4648, Abschnitt 4).

Das Salt wird erzeugt, wenn das Passwort festgelegt wird, und für jede Datei
wiederverwendet, die unter diesem Passwort geschrieben wird. Das Passwort
selbst wird nie gespeichert; das Gerät behält den abgeleiteten Schlüssel,
damit automatische Sicherungen ohne Nachfrage verschlüsselt werden können.

Weil das Tag die Daten authentifiziert, scheitern ein falsches Passwort und
eine veränderte Datei auf dieselbe Weise, und nichts wird importiert.
FriendButlr lehnt eine Hülle mit einer anderen `version`, einem anderen
`kdf.name`, `kdf.hash` oder `cipher.name`, einem `iv`, der nicht 12 Bytes
lang ist, oder `iterations` über 10.000.000 ab.

Jede Implementierung von PBKDF2 und AES-GCM kann eine solche Hülle öffnen.

## Verschlüsselte Sync-Dateien

Ist „Sync-Datei verschlüsseln“ eingeschaltet (Einstellungen, Handy und Computer),
ist die Sync-Datei `friendbutlr-sync.json`, und jede Kopie davon, die ein Gerät
schreibt oder sendet, dieselbe Hülle wie eine passwortgeschützte Sicherung,
erzeugt mit dem eigenen Passwort der Sync-Datei statt mit dem Sicherungspasswort.
Sie lässt sich wie jede geschützte Sicherung mit „Sicherung importieren“ und
diesem Passwort öffnen, und entschlüsselt ist sie eine gewöhnliche Sync-Datei.

Anders ist das Salt. Jedes Gerät, das abgleicht, behält denselben Schlüssel: Das
erste Gerät, das verschlüsselt, erzeugt das Salt, und ein Gerät, das eine Datei
findet, für deren `kdf.salt` und `kdf.iterations` es keinen Schlüssel hat, fragt
einmal nach dem Passwort, erzeugt den Schlüssel mit dem Salt dieser Datei und
behält ihn, und schreibt jede spätere Datei damit. So teilen sich die Geräte am
Ende ein Salt, und jedes öffnet die Datei des anderen ohne Nachfrage. Wird das
Passwort geändert, entsteht ein neues Salt; jedes andere Gerät fragt dann einmal
nach dem neuen Passwort.

Ein Leseprogramm darf `friendbutlr-sync.json` nicht überschreiben, ohne die Datei
vorher geöffnet und zusammengeführt zu haben. FriendButlr schreibt nichts, solange
die Datei mit einem Passwort verschlüsselt ist, das es nicht hat oder das falsch
eingegeben wurde, sodass ein Gerät ohne das Passwort die Datei genau so lässt, wie
sie ist.

Ein Gerät, das verschlüsselt, führt eine unverschlüsselte Sync-Datei oder eine
unverschlüsselte Kopie `friendbutlr-sync-*.json` nicht von sich aus zusammen:
Jeder, der in den Ordner schreiben kann, könnte sie dort abgelegt haben, ohne das
Passwort zu brauchen. Es fragt zuerst („Zusammenführen“ oder „So lassen“).
„Zusammenführen“ führt die Datei zusammen und schreibt die Sync-Datei wieder
verschlüsselt; „So lassen“ führt aus diesen Dateien nichts zusammen, entfernt sie
nicht und überschreibt keine unverschlüsselte `friendbutlr-sync.json`. Die
Verschlüsselung auszuschalten heißt deshalb, sie auf jedem Gerät auszuschalten.

Der MCP-Server (`mcp/`) schreibt, wenn er das Passwort bekommt, seine Dateien
`friendbutlr-sync-ai-*.json` als Hüllen mit dem Salt der Sync-Datei, sodass die
App sie mit dem Schlüssel öffnet, den sie behält.

## Geplante Änderungen

Eine laufende Arbeit wird dieses Format erweitern. Sie bekommt einen eigenen
Abschnitt auf dieser Seite, sobald sie fertig ist.

- Ein optionales Passwort für die Sicherungsdatei (Issue 3).
