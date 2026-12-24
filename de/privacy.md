---
title: Datenschutzerklärung
permalink: /de/privacy/
lang: de
description: "Die Datenschutzerklärung von FriendButlr: kein Konto, kein FriendButlr-Server, keine Analyse und keine Werbung. Dein Notizbuch bleibt auf deinem Gerät."
---

[English](../../privacy/) · **Deutsch** · [Español](../../es/privacy/) · [Français](../../fr/privacy/) · [Português](../../pt/privacy/)

# Datenschutzerklärung von FriendButlr

*Dies ist eine Übersetzung. Maßgeblich ist die englische Fassung; diese Übersetzung kann hinter ihr zurückliegen.*

Zuletzt aktualisiert am 24. Dezember 2026. Sie beschreibt FriendButlr 0.2.3.

## Datenschutz auf einen Blick

- Kein Konto und kein FriendButlr-Server.
- Keine Analyse, keine Werbung und keine Absturzberichte.
- Der eigene Code der App stellt keine Netzwerkanfragen. Eine Ausgabe aus einem
  App-Store fragt diesen Store, ob du sie gekauft hast, und nach dem Preis.
- Dein Notizbuch bleibt auf deinem Gerät. Etwas verlässt es nur, wenn du es
  selbst weitergibst: wenn du eine Sicherung oder eine Sync-Datei exportierst
  oder auf eine Schaltfläche wie Anrufen oder In Karten öffnen tippst. Auch die
  eigene Sicherung deines Geräts kann es enthalten.

So kannst du es selbst prüfen, statt uns einfach zu glauben:

- Lies [die Android-Berechtigungen](#berechtigungen-unter-android): Jede Berechtigung, die die App angibt,
  steht dort, zusammen mit dem Grund, warum sie nötig ist.
- Öffne eine Sicherungsdatei. Solange du kein Sicherungspasswort festlegst, ist sie
  einfaches JSON, in [einem dokumentierten Format](../backup-format/).
- Schalte das Netzwerk aus (Flugmodus) und nutze die Android- oder Windows-App.
  Sie funktioniert weiter, weil sie keinen Server braucht.
- Der Quellcode ist im Moment nicht öffentlich, du kannst ihn also noch nicht
  selbst lesen.

Maßgeblich ist die vollständige Erklärung unten; jeder Punkt oben wird dort erklärt.

## Zusammenfassung

FriendButlr bewahrt dein Notizbuch auf dem Gerät auf, auf dem du es nutzt. Es gibt
kein Konto und keinen FriendButlr-Server. FriendButlr enthält keine Analyse, keine
Werbung und keine Absturzberichte, und kein Teil seines Codes schickt deine Daten
irgendwohin. Deine Daten verlassen das Gerät nur, wenn du eine Sicherungsdatei
exportierst und sie selbst irgendwohin schickst, oder wenn die eigene Sicherung
deines Geräts sie enthält (siehe „Android-Systemsicherung“).

## Was FriendButlr speichert

Nur das, was du eintippst oder importierst:

- Personen: Name (mit Vor- und Nachname), Gruppe (und alle weiteren Gruppen, in denen sie auch sind) und, wenn du sie hinzufügst, eine Telefonnummer, eine E-Mail-Adresse,
  eine Wohnadresse, die Zeitzone, in der die Person lebt,
  freie Notizen über die Person, wie nah ihr euch steht (eine Stufe, die du wählst)
  und wie oft du dich bei ihr melden möchtest.
  Ob du ihre Erinnerungen pausiert oder zurückgestellt hast, und seit wann, wird
  bei ihr gespeichert.
- Daten, die du dir für jede Person merken willst, etwa Geburtstage. Wenn du
  einen in Demnächst abhakst, wird der Tag dazu gespeichert.
- Dein Verlauf von Anrufen, Treffen, Nachrichten und Notizen zu jeder Person,
  einschließlich Text, den du diktiert hast (siehe „Eine Notiz diktieren“). Aufnahmen
  werden nicht gespeichert.
- Empfehlungen, die dir jede Person gegeben hat.
- Fakten, die du an eine Person anheftest, etwa den Namen des Partners oder eine Geschenkidee.
- Verbindungen, die du zwischen zwei Personen herstellst: dass sie Familie, befreundet oder (ehemalige) Kollegen sind oder
  dass sie sich kennen.
- Ein Foto einer Person, wenn du eines hinzufügst oder es in einer Kontaktdatei
  steckt, die du importierst.
- Schlagwörter, die du dir ausdenkst und Personen gibst, etwa ein Chor oder eine Straße. Sie
  werden mit dem restlichen Notizbuch aufbewahrt, kommen in Sicherungen und werden
  neben der Gruppe in Kontaktdateien geschrieben, die du exportierst (vCard und CSV).
- Kontaktarten, die du für diesen Verlauf hinzufügst oder umbenennst, etwa „Videoanruf“,
  und ob jede davon als Kontakt zählt. Sie werden wie das restliche Notizbuch
  aufbewahrt und gesichert.
- Welche Angaben du unter Angaben prüfen für jemanden als nicht nötig markiert hast,
  etwa keine E-Mail für eine Person, die keine nutzt. Wird wie das restliche
  Notizbuch aufbewahrt und gesichert.
- Treffen, die du planst: das Datum und, wenn du sie hinzufügst, Uhrzeit, Ort und Notiz
  sowie wer dabei ist, und wenn du eine Gästeliste führst, ob du jede Person gefragt hast und
  was sie geantwortet hat (von dir eingetragen: an sie wird nichts geschickt). Wird wie das
  restliche Notizbuch aufbewahrt und gesichert. Am
  Tag selbst zeigt die Erinnerung die Namen und den Ort, außer die App-Sperre ist an.
  Zum Kalender hinzufügen legt einen Plan in einer Kalenderdatei ab (siehe Sicherungen und Export).
- Erinnerungen, ein Treffen zu verabreden („Ans Verabreden erinnern“), und allgemeine
  Erinnerungen zu jemandem („Erinnere mich“, etwa „Ihr frohe Weihnachten wünschen“): um wen es
  geht, an welchem Tag du erinnert werden willst, und eine Notiz (bei einer Erinnerung
  zum Verabreden freiwillig; bei einer allgemeinen steht darin, was zu tun ist). Wird
  wie das restliche Notizbuch aufbewahrt und gesichert. Am Tag selbst zeigt die
  Erinnerung die Namen und die Notiz, außer die App-Sperre ist an. Zum Kalender
  hinzufügen unter Demnächst legt eine davon in einer Kalenderdatei ab (siehe
  Sicherungen und Export); die Kalenderdatei „Wichtige Tage“ enthält sie nicht.

Im Browser und in der Windows-App speichert FriendButlr außerdem, wann es dir zuletzt
Erinnerungen gezeigt hat, damit es sie einmal am Tag zeigt.
Es merkt sich auch, wie du die Personen-Liste zuletzt sortiert hast und ob du ihren
Filter-Bereich offen gelassen hast, nur auf diesem Gerät.
Auf jedem Gerät speichert es den Tag, an dem die App zuletzt geöffnet wurde (und den
davor), nur auf diesem Gerät, damit Demnächst nach einer Pause mit ein paar Personen
beginnt statt mit allen; das ist nicht in Sicherungen enthalten und wird nicht abgeglichen.
Es speichert auch den Tag, an dem dort zuletzt eine Sicherung wiederhergestellt oder
importiert wurde, damit das, was sie mitbringt, nicht als Rückkehr nach einer Pause gilt,
und wann die App auf diesem Gerät zuerst benutzt wurde, damit die Erinnerung ans Sichern
ab dann zählt; beides bleibt nur auf diesem Gerät, ist nicht in Sicherungen enthalten und
wird nicht abgeglichen.
Wenn du in den Einstellungen eine Sprache wählst, merkt es sich diese Wahl, nur auf
diesem Gerät; sonst liest es aus, auf welche Sprache das Gerät eingestellt ist. Alle
Übersetzungen der App gehören zur App: Keine wird heruntergeladen.
Wenn du in den Einstellungen eine Textgröße wählst, merkt es sich diese Wahl genauso,
nur auf diesem Gerät; sie ist nicht in Sicherungen enthalten und wird nicht abgeglichen.
Die Suche läuft auf dem Gerät über das Notizbuch, das schon dort ist; wonach du
suchst, wird weder gespeichert noch irgendwohin geschickt.

Wenn du die App-Sperre einschaltest, speichert FriendButlr ihre Einstellungen im selben
lokalen Speicher wie den Rest der App: einen gesalzenen Einweg-Hash deiner PIN (nie die
PIN selbst), wie lange es dauert, bis sie sperrt, ob die biometrische Entsperrung an ist,
eine Kennung für die Windows-Hello- oder Browser-Anmeldedaten, falls du sie nutzt, und
eine Zählung der letzten falschen PIN-Eingaben. Diese sind nicht Teil der Sicherungsdateien.
FriendButlr sieht oder speichert nie deinen Fingerabdruck oder dein Gesicht; das Gerät
prüft sie und sagt FriendButlr nur Ja oder Nein.

## Wo es gespeichert wird

- **Im Browser oder über den Browser installiert**: im Speicher dieses Browsers für
  die Website, von der FriendButlr geladen wird.
- **Android-App**: im privaten Speicher der App auf dem Handy.
- **Windows-App**: in deinem Windows-Benutzerprofil, unter `%APPDATA%\FriendButlr`.

FriendButlr verschlüsselt diese Daten nicht selbst. Sie sind durch das geschützt,
was das Gerät schützt: seine Bildschirmsperre, seine Festplattenverschlüsselung und
dein Benutzerkonto.

Ein Browser kann den Speicher einer Website löschen, wenn du deine Browserdaten löschst,
und manche Browser tun das bei Websites, die eine Weile nicht geöffnet wurden. Exportiere
eine Sicherung, wenn dir das Notizbuch wichtig ist.

## Konten, Server und Analyse

Gibt es nicht. FriendButlr hat keine Anmeldung, keinen Server, der Daten empfängt, und
keinen Code für Analyse, Werbung, Absturzberichte oder Tracking. Die Leute, die
FriendButlr entwickeln, können dein Notizbuch nicht sehen und könnten es niemandem geben.

FriendButlr kostet nach einer kostenlosen Testphase Geld. Eine Ausgabe von
Google Play oder aus dem Microsoft Store fragt diesen Store, ob du die
Vollversion gekauft hast und was sie kostet: beim Öffnen, wenn du die
Einstellungen öffnest und wenn du auf „Kaufen“ oder „Kauf
wiederherstellen“ tippst. Der Store antwortet aus deinem eigenen Store-Konto,
nach seiner eigenen Datenschutzerklärung. FriendButlr sendet mit dieser Frage
nichts anderes und nichts aus deinem Notizbuch. Eine Ausgabe, die nicht aus
einem Store kommt, fragt nichts. Der Tag, an dem die Testphase begann, und ob
ein Kauf gefunden wurde, bleiben nur auf dem Gerät und sind weder in
Sicherungen noch in der Sync-Datei.

In der Ausgabe aus dem Microsoft Store fragt FriendButlr Windows, und Windows
fragt Microsoft über das Internet, mit dem Microsoft-Konto, das du im Store
verwendest. Du bezahlst im eigenen Fenster des Stores. FriendButlr erfährt nur,
ob der Kauf geklappt hat: Es sieht weder deinen Namen noch dein Konto noch, wie
du bezahlt hast.

## Netzwerkverbindungen

Der eigene Code von FriendButlr stellt keine Netzwerkanfragen. Die Software, in der es
läuft, stellt einige:

- **Im Browser**: Der Browser lädt die Dateien der App von der Website herunter, auf
  der sie liegt, und fragt dort nach einer neueren Version, wenn du die App öffnest.
  Der Betreiber sieht, was jede Website sieht, etwa deine IP-Adresse und deinen
  Browsertyp. In diesen Anfragen steht nichts aus deinem Notizbuch. FriendButlr liegt
  noch auf keiner öffentlichen Website.
- **Android-App**: Die Dateien der App stecken in der App, es wird also nichts
  heruntergeladen, wenn sie läuft.
- **Windows-App**: Die Dateien der App stecken in der App, und sie aktualisiert sich
  nicht selbst. Die Ausgabe aus dem Microsoft Store lässt Windows den Store nach
  deinem Kauf und dem Preis fragen, wie oben beschrieben. Sie baut auf Electron auf, das die Browser-Engine Chromium enthält.
  Die Rechtschreibprüfung von Chromium kann eine Wörterbuchdatei für deine Sprache
  von Googles Servern herunterladen. Diese Anfrage enthält nicht, was du tippst.
  Das wurde noch nicht auf einem Windows-PC gemessen.

Die Schaltflächen Anrufen, Nachricht und E-Mail geben genau diese eine Telefonnummer
oder E-Mail-Adresse an die Telefon-, Nachrichten- oder Mail-App deines Geräts weiter,
wenn du darauf tippst. Was du dann sagst oder schreibst, passiert in dieser App: Diese
App verschickt, liest oder sieht deine Anrufe, Nachrichten oder E-Mails nicht und bittet
auch um keine Berechtigung dafür. Danach bietet sie an, den Kontakt zu notieren; es wird
nichts gespeichert, solange du nicht „Notieren“ wählst. Nachricht wird nur auf Android,
iPhone und iPad angezeigt.

Eine Wohnadresse wird auf dem Gerät aufbewahrt, und in Sicherungen und der Sync-Datei,
wie die anderen Angaben zu einer Person; sie wird in Kontaktdateien geschrieben, die du
exportierst (vCard und CSV). In Karten öffnen, unter der Adresse, gibt diese Adresse an
eine Karten-App weiter, wenn du darauf tippst: auf Android an die Karten-App, die du hast;
auf einem iPhone oder iPad an Apple Karten; anderswo an die Website von OpenStreetMap in
deinem Browser, die die Adresse dann als Suche erhält. Es wird nichts weitergegeben,
solange du nicht darauf tippst.

Die Zeitzone einer Person wird, wenn du eine wählst, wie ihre anderen Angaben aufbewahrt.
Die Liste der Zeitzonen kommt von deinem Gerät, der Vorschlag anhand eines Landes ist in
die App eingebaut, und die Uhrzeit dort, wo die Person ist, wird auf dem Gerät berechnet:
Nichts wird online nachgeschlagen. Sie wird nicht in exportierte Kontaktdateien geschrieben.

## Berechtigungen unter Android

Die Android-App gibt diese Berechtigungen an und keine anderen. Sie fragt nicht nach
deinem Standort, deiner Kamera, deinen Dateien oder deiner Anrufliste, und sie kann deine
Kontakte nicht ändern. Nach dem Mikrofon fragt sie nur, wenn du diktierst.

- `INTERNET`: angegeben vom Framework, mit dem die App gebaut ist (Capacitor), das die
  App in einer Web-Ansicht anzeigt. Der Code von FriendButlr nutzt sie nicht, um etwas zu
  senden oder abzurufen.
- `READ_CONTACTS`: freiwillig und nur, um Personen aus den Kontakten des Handys zu
  importieren. Android fragt dich danach, wenn du auf „Von diesem Handy importieren“
  tippst, und nicht vorher. Siehe „Aus den Kontakten deines Handys importieren“. Die
  Berechtigung, Kontakte zu ändern (`WRITE_CONTACTS`), wird nicht angegeben.
- `RECORD_AUDIO`: freiwillig und nur, um eine Notiz zu diktieren. Android fragt dich
  danach, wenn du zum ersten Mal auf Diktieren tippst, und nicht vorher. Sprache wird
  auf dem Handy in Text umgewandelt, und es wird keine Aufnahme aufbewahrt. Siehe „Eine
  Notiz diktieren“.
- `POST_NOTIFICATIONS`: um Erinnerungen anzuzeigen. Android fragt dich danach, wenn du
  Erinnerungen in den Einstellungen einschaltest, und nicht vorher.
- `SCHEDULE_EXACT_ALARM`: damit eine Erinnerung zur gewählten Zeit kommt und nicht
  irgendwann später. Ab Android 14 ist das aus, bis du es erlaubst; FriendButlr bietet
  dafür in den Einstellungen eine Schaltfläche an und öffnet den Systembildschirm nicht
  ungefragt. Ohne diese Berechtigung kommt eine Erinnerung trotzdem, kann aber zu spät sein.
- `RECEIVE_BOOT_COMPLETED`: um deine geplanten Erinnerungen nach einem Neustart des
  Handys wieder einzurichten und das Startbildschirm-Widget auf den richtigen Tag
  weiterzustellen. Dieselben Schritte laufen nach einem Update der App.
- `WAKE_LOCK`: damit eine Erinnerung auch ankommt, während das Handy schläft.
- `USE_BIOMETRIC`: um Android zu bitten, deinen Fingerabdruck oder dein Gesicht zu
  prüfen, wenn du für die App-Sperre die biometrische Entsperrung wählst. Android
  übernimmt die Prüfung und gibt FriendButlr nur Ja oder Nein.

`WAKE_LOCK`, `SCHEDULE_EXACT_ALARM`, `RECEIVE_BOOT_COMPLETED` und
`POST_NOTIFICATIONS` stammen aus der Benachrichtigungs-Komponente, die FriendButlr nutzt
(`@capacitor/local-notifications`). Die Komponenten, mit denen eine Datei an das
Teilen-Menü übergeben wird (`@capacitor/filesystem`, `@capacitor/share`), geben keine
Berechtigungen an.

FriendButlr liest außerdem aus, ob die Akku-Optimierung von Android für die App gilt,
um dir in den Einstellungen zu sagen, wenn sie Erinnerungen aufhalten könnte, und kann
seine eigene Seite in den Android-Einstellungen öffnen, damit du das ändern kannst.
Beides braucht keine Berechtigung, und FriendButlr bittet nicht darum, ausgenommen zu werden.

## Berechtigungen im Browser und unter Windows

FriendButlr bittet um die Erlaubnis, Benachrichtigungen anzuzeigen, wenn du Erinnerungen
einschaltest. In einem Browser, der Diktieren anbietet (siehe „Eine Notiz diktieren“),
fragt der Browser nach dem Mikrofon, wenn du zum ersten Mal auf Diktieren tippst. Um
sonst nichts bittet FriendButlr.

Die Windows-App kann starten, wenn du dich bei Windows anmeldest, und ohne Fenster an
der Uhr warten, damit Erinnerungen ankommen, ohne dass du sie öffnest. Das ist aus,
solange du es nicht in den Einstellungen einschaltest. Wenn du es einschaltest, wird
FriendButlr zu deinen eigenen Windows-Autostart-Apps hinzugefügt (ein Eintrag namens
FriendButlr, sichtbar in den Windows-Einstellungen unter Apps, Autostart); wenn du es
ausschaltest oder die App deinstallierst, wird er entfernt. Während es wartet, tut
FriendButlr dasselbe wie im geöffneten Zustand und nichts weiter: Es liest dein Notizbuch
auf dem PC, um die Erinnerungen des Tages zu berechnen, und stellt keine Netzwerkanfragen.

## Startbildschirm-Widget (Android)

Wenn du das Widget von FriendButlr auf deinen Startbildschirm legst, zeigt es die nächsten
paar Personen, bei denen du dich melden willst, und anstehende Daten. Das Widget kann
dein Notizbuch nicht lesen. Deshalb schreibt FriendButlr, wann immer sich deine Daten
ändern und wenn die App startet, eine kurze Liste dafür in den privaten Speicher der App
auf dem Handy: für jeden Tag der nächsten sechs Wochen die Namen (oder Initialen) und
Anlässe, die an diesem Tag angezeigt werden, und eine Kennung für jede Person, damit
ein Tippen sie öffnet. Nichts wird hochgeladen. Die Liste wird jedes Mal ersetzt, mit
der App entfernt und aus der eigenen Android-Sicherung der App-Daten herausgelassen.

Ein Startbildschirm ist für alle sichtbar, die das Handy sehen können. In den
Einstellungen unter Startbildschirm-Widget kannst du Initialen statt Namen anzeigen
lassen; die Liste enthält dann keine Namen, und die Bezeichnung eines Datums wird nur
angezeigt, wenn sie ein schlichtes Wort wie Geburtstag oder Jahrestag ist, sonst steht
dort „Ein Datum“, denn eine Bezeichnung, die du eingetippt hast, könnte jemanden nennen.
Solange die App-Sperre an ist, enthält die Liste nichts über irgendwen, und das Widget
sagt nur, dass FriendButlr gesperrt ist. Die Schaltfläche „Gemeldet“ im Widget öffnet
die App, um den Kontakt zu notieren, die App-Sperre gilt also weiterhin. Die Einstellung
des Widgets wird auf diesem Gerät aufbewahrt und ist nicht Teil einer Sicherung.

## Erinnerungen

Erinnerungen werden auf dem Gerät aus deinen eigenen Daten erstellt. Kein Server schickt
sie. Auf einem Handy werden sie bis zu ein Jahr im Voraus an den Wecker-Dienst des Systems
übergeben, Name und Anlass jeder Erinnerung liegen also bis dahin beim System. Eine
Erinnerung zeigt den Namen der Person und den Anlass, sie kann also auf dem Sperrbildschirm
von allen gelesen werden, die das Gerät sehen können. Wenn du die App-Sperre einschaltest,
sagen Erinnerungen nur, dass du eine Erinnerung hast, ohne Namen oder Anlass, und
Erinnerungen, die schon auf dem Bildschirm sind, werden entfernt. Erinnerungen, die beim
Wecker-Dienst des Handys liegen, werden mit dem allgemeinen Text neu geschrieben, wenn du
die Sperre einschaltest. Die App-Sperre verschlüsselt dein Notizbuch nicht: Sie hält
jemanden fern, der die App benutzt, aber nicht jemanden, der die Dateien des Geräts lesen kann.

## Eine Notiz diktieren

Freiwillig. Wo es angeboten wird, wandelt eine Schaltfläche Diktieren unter „Gespräch
notieren“ das, was du sagst, in Text im Notizfeld um, den du vor dem Speichern noch
korrigieren kannst. FriendButlr nutzt Spracherkennung nur dort, wo sie auf deinem Gerät
läuft, deine Stimme wird also nirgendwohin geschickt. Es weicht nie auf einen
Online-Sprachdienst aus. Es wird keine Aufnahme aufbewahrt: Die Spracherkennung gibt
FriendButlr Text, und nur der Text, den du speicherst, wird gespeichert.

- **Android 12 und neuer**: FriendButlr nutzt die Spracherkennung von Android auf dem Gerät.
  Wenn das Sprachpaket für deine Sprache nicht auf dem Handy ist, sagt FriendButlr das und
  bietet eine Schaltfläche an, um es über Android herunterzuladen; dieser Download kommt
  vom Sprachdienst deines Handys (auf den meisten Handys von Google), enthält nichts von
  dem, was du sagst, und passiert nur, wenn du darauf tippst. Ältere Android-Versionen
  kann man nur bitten, die Offline-Erkennung zu bevorzugen, was sie ignorieren können,
  deshalb bietet FriendButlr dort kein Diktieren an.
- **Im Browser**: nur angeboten, wenn der Browser eine Spracherkennung unterstützt, die
  nach dem Webstandard auf dem Gerät laufen muss, und das Sprachpaket für deine Sprache
  hat. Sonst könnte die Spracherkennung des Browsers deine Stimme an die Server seines
  Herstellers schicken, deshalb bietet FriendButlr sie dann nicht an. Chrome auf einem
  Computer bietet vielleicht einmal an, das Sprachpaket von Google herunterzuladen; dieser
  Download enthält nichts von dem, was du sagst.
- **Windows-App und iPhone**: nicht angeboten. Die Windows-App hat keine Spracherkennung,
  die garantiert auf dem Computer läuft, und sie verweigert den Zugriff aufs Mikrofon.

Das Diktieren stoppt, wenn du die App verlässt oder sie sich sperrt, das Mikrofon bleibt
also nicht im Hintergrund offen. Wo Diktieren nicht angeboten wird, nennt „Warum kann ich
nicht diktieren?“ unter dem Notizfeld den Grund. Du kannst die Mikrofon-Berechtigung
jederzeit in den Einstellungen deines Geräts oder Browsers zurücknehmen. Das wurde noch
nicht auf einem Handy oder mit der Erkennung auf dem Gerät in einem Browser getestet.

## Kontakte aus einer Datei importieren

Du kannst Personen aus einer vCard- oder CSV-Datei importieren, die aus Google Kontakte,
Outlook oder iCloud exportiert wurde. FriendButlr liest die Datei auf dem Gerät. Es meldet
sich nicht bei diesen Diensten an, lädt die Datei nicht hoch und ändert weder die Datei
noch dein Adressbuch. Beim Import aus einer Datei werden nie die eigenen Kontakte des
Handys gelesen.

## Deine Facebook-Freunde importieren

Du kannst deine Freundesliste aus der Datei importieren, die dir Facebooks „Deine
Informationen herunterladen“ gibt (die .zip-Datei oder die JSON-Datei mit den Freunden
darin). FriendButlr liest die Datei auf dem Gerät. Es meldet sich nicht bei Facebook an,
kontaktiert weder Facebook noch einen anderen Dienst und lädt die Datei nicht hoch. In
einer .zip-Datei öffnet es nur die Freundesliste; Fotos, Nachrichten und alles andere im
Archiv werden nicht gelesen.

Von dieser Liste behält FriendButlr nur, was du importieren willst: den Namen jedes
Freundes und den Monat, in dem ihr auf Facebook Freunde geworden seid, gespeichert als
angehefteter Fakt („Facebook-Freund seit“). Nichts wird gespeichert, bevor du es
bestätigst, und die Datei selbst wird nicht aufbewahrt.

## Aus den Kontakten deines Handys importieren

Nur in der Android-App, und freiwillig. FriendButlr funktioniert auch ohne vollständig.

FriendButlr fragt nur dann nach der Kontakte-Berechtigung, wenn du auf „Von diesem Handy
importieren“ tippst. Wenn du sie erlaubst, liest FriendButlr deine Kontakte einmal, auf
deinem Handy, um dir eine Liste zu zeigen. Nur die Personen, die du ankreuzt, werden in
FriendButlr übernommen: ihr Name, eine Telefonnummer, eine E-Mail-Adresse, eine
Postadresse (die Wohnadresse, wenn sie so markiert ist), ihr Geburtstag sowie ihre
Firma und Notizen.

FriendButlr liest deine Kontakte erst wieder, wenn du erneut auf Importieren tippst. Es
liest sie nie im Hintergrund, und es ändert, ergänzt oder löscht nie etwas in deinem
Adressbuch. Nichts, was es liest, wird hochgeladen oder irgendwohin geschickt.

Wenn du die Berechtigung ablehnst, wird nichts gelesen, und der Import aus einer Datei
funktioniert trotzdem. Du kannst die Berechtigung jederzeit in den Android-Einstellungen
zurücknehmen, unter Apps, FriendButlr, Berechtigungen. Personen, die du schon importiert
hast, bleiben in FriendButlr, bis du sie löschst.

Das wurde noch nicht auf einem Handy getestet.

## Fotos

Du kannst einer Person auf ihrer Seite „Ändern“ ein Foto geben, indem du ein Bild
auswählst oder, auf einem Handy oder Tablet, eines aufnimmst. FriendButlr bittet dafür
um keine Berechtigung. Es nutzt die eigene Bildauswahl und Kamera des Systems, die sich
nur öffnen, wenn du auf Foto auswählen oder Foto aufnehmen tippst. Die Android-App gibt
keine Kamera- oder Speicher-Berechtigungen an; die iPhone-App beschreibt, wofür sie die
Kamera nutzt, und iOS fragt dich, wenn du zum ersten Mal ein Foto aufnimmst.

FriendButlr verkleinert das Bild auf dem Gerät auf ein Quadrat von höchstens 256 mal 256
Pixeln und speichert es als neues JPEG. Diese Kopie enthält nur das Bild: Standort,
Aufnahmezeit, Angaben zur Kamera und alle anderen Metadaten des Originals werden
weggelassen. Das Original wird nicht aufbewahrt.
Wenn du in der Android-App ein Foto aufnimmst, speichert die Kamera-App das Bild zuerst
in voller Größe, mit dem Standort, den die Kamera eben aufzeichnet, im eigenen Ordner von
FriendButlr im Speicher des Handys (unter `Android/data`, nicht in deiner Galerie), damit
FriendButlr es lesen kann. FriendButlr löscht diese Datei, sobald es seine kleine Kopie
erstellt hat, und löscht jede übrig gebliebene Datei dieser Art (zum Beispiel von einem
abgebrochenen Foto oder wenn die App zwischendurch geschlossen wurde), sobald die App
startet oder die Foto-Schaltflächen angezeigt werden. Bis dahin könnte sie in der eigenen
Android-Sicherung enthalten sein (siehe „Android-Systemsicherung“). Das wurde noch nicht
auf einem Handy geprüft.

Beim Import einer vCard bleibt ein Foto erhalten, das in der Datei steckt (eines, das
größer als etwa 1,5 MB ist, wird ignoriert). Wenn eine Datei mehr als 200 Fotos enthält,
kannst du dich entscheiden, sie nicht zu importieren. Eine Kontaktdatei kann ein Foto
auch als Webadresse angeben (Google Kontakte macht das); FriendButlr ignoriert solche
Adressen und lädt sie nie herunter, weil das dem Server verraten würde, wen du importierst.
Fotos sind in Sicherungen, in der Sync-Datei und im vCard-Export enthalten, und sonst
nirgends. Wenn du ein Foto entfernst, werden wieder die Initialen der Person angezeigt.

## Sicherungen und Export

Sicherung exportieren schreibt dein ganzes Notizbuch, Fotos eingeschlossen, in eine Datei
und übergibt sie an das Teilen-Menü deines Geräts oder speichert sie als Download. Die
Datei ist nicht verschlüsselt, außer du legst ein Sicherungspasswort fest (siehe
„Automatische Sicherungen“). Wohin sie von dort geht, entscheidest du, und wer die Datei
hat, kann sie lesen, wenn sie nicht verschlüsselt ist. Das Format ist beschrieben in
[dem Format der Sicherungsdatei](../backup-format/).

„Für andere Apps exportieren“ (Einstellungen) schreibt Kontakt- und Kalenderdateien auf
dieselbe Weise. Die Kalenderdatei „Wichtige Tage“ enthält außerdem jedes geplante
Treffen, das noch bevorsteht: wer dabei ist, den Ort und die Notiz.

Zum Kalender hinzufügen schreibt eine Kalenderdatei (`.ics`) für eine einzelne Sache:

- ein geplantes Treffen: die Namen der Personen, die dabei sind, Datum und Uhrzeit, den
  Ort und die Notiz;
- einen Geburtstag oder ein anderes Datum, aus Demnächst: den Namen der Person, um was für
  ein Datum es sich handelt und seinen Tag, jedes Jahr wiederkehrend (genauso wie dieses
  Datum in der Kalenderdatei „Wichtige Tage“);
- eine Kontakt-Erinnerung aus Demnächst: den Namen der Person und den Tag, an dem sie dran ist;
- eine Erinnerung, ein Treffen zu verabreden, aus Demnächst: die Namen der Personen darin,
  ihren Tag und ihre Notiz;
- eine allgemeine Erinnerung, aus Demnächst: ihre Notiz (was zu tun ist), die Namen der
  Personen, um die es geht, und ihren Tag.

Keine Telefonnummer, E-Mail, Adresse oder andere Angabe kommt hinein. Jede Datei enthält
außerdem eine Erinnerung zu deiner Erinnerungszeit an diesem Tag. Sie wird nur erstellt,
wenn du auf Zum Kalender hinzufügen tippst, nie von selbst. Danach geht sie über das
Teilen-Menü deines Geräts oder wird als Download gespeichert. Sie verlässt FriendButlr also
nur, wenn du sie teilst oder öffnest, und landet dann in der App oder dem Kalender, den du
wählst, und dort gelten dessen eigene Bedingungen. Der Dateiname enthält nur, um welche Art
von Sache es sich handelt, und das Datum, keinen Namen.

Sicherung importieren liest eine Datei auf dem Gerät und führt sie mit dem Notizbuch
zusammen. Aus Sicherung wiederherstellen macht dasselbe und holt außerdem zurück, was du
seit dem Erstellen der Sicherung gelöscht hast.

## Automatische Sicherungen

In der Windows- und der Android-App kannst du unter Einstellungen, Sicherungen einen
Ordner wählen. FriendButlr speichert dann von selbst eine Sicherungsdatei dort, höchstens
einmal am Tag und nur, während die App offen ist, und behält die neuesten fünf
automatischen Dateien; ältere, die es selbst gespeichert hat, löscht es. Andere Dateien im
Ordner rührt es nie an, auch keine Sicherungen, die du selbst exportiert hast. Den Ordner
wählst du mit der eigenen Ordnerauswahl deines Geräts; FriendButlr kann nur in diesen Ordner
schreiben und bekommt keinen weiteren Zugriff auf deinen Speicher. FriendButlr lädt die
Dateien nicht hoch. Wenn der Ordner von deinem eigenen Cloud-Speicher abgeglichen wird,
kopiert dieser Dienst sie, nach seinen Bedingungen und nicht nach dieser Erklärung.

Die Einstellungen zeigen, wann die letzte Sicherung erstellt wurde, und warnen, wenn sie
alt ist. Im Browser, der nicht von selbst in einen Ordner schreiben kann, wirst du ans
Exportieren erinnert.

Du kannst ein Sicherungspasswort festlegen. Sicherungen, exportierte wie automatische,
werden dann auf dem Gerät damit verschlüsselt (PBKDF2-HMAC-SHA-256 und AES-256-GCM).
Das Passwort wird nicht gespeichert und lässt sich nicht wiederherstellen: Wenn du es
vergisst, lassen sich diese Dateien nicht öffnen. Das Gerät behält den aus dem Passwort
erzeugten Schlüssel, damit automatische Sicherungen verschlüsselt werden können. Das
schützt die Dateien, sobald sie das Gerät verlassen, aber nicht das Notizbuch auf dem
Gerät selbst. Die unten beschriebene Datei `friendbutlr-sync.json` wird nicht mit diesem
Passwort verschlüsselt; sie hat ihr eigenes (Sync-Datei verschlüsseln, siehe unten). Wenn du ein Passwort festlegst, werden die ungeschützten
automatischen Sicherungen, die FriendButlr vorher gespeichert hat, durch eine geschützte
ersetzt; Sicherungen, die du vorher exportiert hast, bleiben, wie sie sind.

## Handy und Computer

Damit du auf zwei Geräten dasselbe Notizbuch hast, schreibt FriendButlr eine Datei namens
`friendbutlr-sync.json`, im Sicherungsformat, und führt die Kopie zusammen, die dein
anderes Gerät geschrieben hat. Sie ist nicht verschlüsselt, außer du schaltest Sync-Datei
verschlüsseln ein (siehe unten). FriendButlr schickt diese Datei nirgendwohin
und meldet sich nirgends an. Sie erreicht das andere Gerät nur, wenn du sie in einem Ordner
aufbewahrst, den dein eigener Cloud-Speicher (OneDrive, Google Drive, Dropbox) abgleicht,
und dann hat dieser Dienst eine Kopie nach seinen Bedingungen, nicht nach denen von FriendButlr.

- **Windows-App sowie Chrome oder Edge auf einem Computer**: Du wählst einen Ordner.
  FriendButlr liest und schreibt in diesem Ordner nur Dateien, deren Name mit
  `friendbutlr-sync` beginnt und auf `.json` endet, und nur, wenn du auf Mit Ordner
  abgleichen tippst. Es merkt sich, welchen Ordner du gewählt hast, auf diesem Gerät.
- **Android-App**: FriendButlr schreibt die Datei in den privaten Speicher der App und
  übergibt sie an das Teilen-Menü von Android. Du wählst die App, die sie bekommt. Um eine
  Datei zu lesen, wählst du sie in der Dateiauswahl von Android aus.

Die Datei vermerkt außerdem 365 Tage lang, was du gelöscht hast (welcher Eintrag und wann,
nicht dessen Inhalt), damit das andere Gerät es auch löschen kann.

**Sync-Datei verschlüsseln** (optional, standardmäßig aus): Mit einem Passwort, das du
wählst, wird die Sync-Datei auf dem Gerät verschlüsselt, bevor sie geschrieben oder
gesendet wird (PBKDF2-HMAC-SHA-256 und AES-256-GCM, wie bei geschützten Sicherungen),
sodass dein Cloud-Speicher und jeder, der den Ordner öffnen kann, nur die verschlüsselte
Datei hat. Jedes Gerät, das abgleicht, braucht dasselbe Passwort. Das Passwort wird nicht
gespeichert und lässt sich nicht wiederherstellen; jedes Gerät behält den daraus erzeugten
Schlüssel (im eigenen Speicher der App auf diesem Gerät, nicht in Sicherungen oder der
Sync-Datei), damit es abgleichen kann, ohne jedes Mal zu fragen. Ein Gerät ohne das
Passwort, oder mit einem falschen, liest die Datei nicht, führt sie nicht zusammen und
schreibt nicht über sie. Ein Gerät, das verschlüsselt, fragt nach, bevor es eine
Sync-Datei zusammenführt, die nicht verschlüsselt ist, weil jeder, der in den Ordner
schreiben kann, eine dort abgelegt haben könnte; wählst du So lassen, wird aus dieser
Datei nichts zusammengeführt. Wie das Sicherungspasswort schützt das die Datei, sobald
sie das Gerät verlassen hat, aber nicht das Notizbuch auf dem Gerät selbst.

### KI-Assistenten

Der Quellcode enthält ein freiwilliges Programm, den FriendButlr-MCP-Server (`mcp/`), den
du auf deinem eigenen Computer laufen lassen kannst, damit ein KI-Assistent (Claude
Desktop, Claude Code oder ein anderer, der das Model Context Protocol spricht) den
Sync-Ordner lesen und, außer du startest ihn nur zum Lesen, Dateien darin anlegen kann.
Er ist nicht Teil der App, und nichts startet ihn, solange du ihn nicht einrichtest. Wenn
du das tust, wird alles, was der Assistent darüber liest, und das kann alles in deinem
Notizbuch sein, an das Unternehmen geschickt, das den Assistenten betreibt, nach dessen
Bedingungen, nicht nach denen von FriendButlr. Die Änderungen, die er macht, werden als
zusätzliche Dateien gespeichert, deren Name mit `friendbutlr-sync-ai-` beginnt, gefolgt
von einer Uhrzeit und `.json`; die App führt sie beim nächsten Abgleichen zusammen und
entfernt sie. Sie sind verschlüsselt, wenn die Sync-Datei es ist, mit dem Passwort, das
du dem Server gibst. Er schreibt nie `friendbutlr-sync.json` und ändert
oder löscht nie eine Datei, die er nicht selbst angelegt hat.

## Android-Systemsicherung

Android kann die Daten von Apps in deinem Google-Konto sichern und auf ein neues Handy
kopieren, wenn du das in den Einstellungen des Handys eingeschaltet hast. Die Android-App
von FriendButlr schließt sich davon nicht aus, dein Notizbuch kann also enthalten sein.
Diese Kopie erstellt Android nach den Bedingungen von Google, nicht FriendButlr. Ob Android
das Notizbuch in der Praxis einschließt, wurde noch nicht auf einem Handy getestet.

## Deine Daten löschen

Wenn du in FriendButlr eine Person löschst, werden ihre wichtigen Tage, Notizen, Empfehlungen,
angehefteten Fakten, Schlagwörter und Verbindungen zu anderen Personen mit gelöscht, und
sie wird aus geplanten Treffen und Erinnerungen zum Verabreden entfernt (eines, bei dem
niemand mehr übrig ist, wird gelöscht). Wenn du ein Schlagwort löschst,
wird es bei allen entfernt, und niemand wird gelöscht.

Um alles zu entfernen, nutze **Einstellungen, Alles auf diesem Gerät löschen** (zum
Bestätigen LÖSCHEN eintippen). PIN vergessen? auf dem Sperrbildschirm macht dasselbe. Es
löscht auf diesem Gerät:

- beide Datenbanken von FriendButlr (das Notizbuch und den Sicherungsstatus mit einem
  eventuellen Schlüssel des Sicherungspassworts und der Sync-Datei), gelöscht statt nur geleert;
- jede Einstellung, die FriendButlr im lokalen Speicher der App hat, darunter App-Sperre
  und PIN, Einstellungen für Erinnerungen und Widget, Sortierung, ob die Filter unter
  Personen offen sind, Sprache und Textgröße;
- auf Android geplante Erinnerungen und Erinnerungen, die schon angezeigt werden;
- die gespeicherten Zeilen des Android-Widgets, sodass es „App öffnen“ zeigt;
- den Ordner für automatische Sicherungen und den Sync-Ordner, die es sich merkt: Auf
  Android wird die Berechtigung für den Sicherungsordner zurückgegeben, und die
  Windows-App vergisst beide Pfade; der Sync-Ordner eines Browsers verschwindet mit der
  Datenbank;
- Dateien, die vom Teilen eines Exports oder einer Sicherung im Cache der Android-App
  liegen geblieben sind;
- „FriendButlr bei der Anmeldung starten“ der Windows-App, das wieder ausgeschaltet wird.

Danach startet die App neu, als wäre sie gerade installiert worden. Nicht löschen kann sie:

- Sicherungsdateien, die du exportiert oder gespeichert hast, und die Dateien in einem
  Ordner für automatische Sicherungen oder die Sync-Datei in deinem Cloud-Speicher:
  Lösch sie dort, wo sie liegen;
- eine Kopie in der eigenen Android-Sicherung in deinem Google-Konto (siehe oben);
- Dinge, die das System aufbewahrt und nicht FriendButlr: die Erlaubnis, Benachrichtigungen
  anzuzeigen, ein Sprachpaket für die Spracherkennung, das Android fürs Diktieren
  heruntergeladen hat, und Windows-Hello- oder Passkey-Anmeldedaten, die für die
  App-Sperre erstellt wurden.

Auf Android werden die Daten von FriendButlr auch beim Deinstallieren entfernt, im Browser
beim Löschen der Website-Daten. Wenn du die Windows-App deinstallierst, bleiben deine Daten
erhalten, damit ein Upgrade sie nicht verliert; sie liegen im Ordner `%APPDATA%\FriendButlr`.

## Falls die Entwicklung endet

Dein Notizbuch würde weiter funktionieren. Die Android- und die Windows-App laufen ohne
jeden Server. Eine über den Browser installierte Kopie öffnet sich weiter offline, solange
der Browser ihre Dateien behält. Exportiere also eine Sicherung, wenn du dich auf eine
solche Kopie verlässt.

Du kannst jederzeit alles exportieren, ganz ohne Konto und ohne Server. Die Sicherung ist
eine einfache JSON-Datei, deren Format in [dem Format der Sicherungsdatei](../backup-format/)
beschrieben ist, sie lässt sich also auch ohne FriendButlr lesen.

## Änderungen an dieser Erklärung

Diese Erklärung wird in derselben Änderung aktualisiert wie jede Änderung daran, was
FriendButlr speichert, um welche Berechtigungen es bittet oder was das Gerät verlässt.
Solche Änderungen stehen in den Versionshinweisen der App.

## Kontakt

Fragen zu dieser Erklärung oder zu deinen Daten: Eröffne ein Issue unter
[github.com/leonarduk/FriendButlr/issues](https://github.com/leonarduk/FriendButlr/issues).
Issues sind öffentlich, schreib also bitte keine persönlichen Angaben hinein. FriendButlr
hat keine Daten über dich, die man nachschlagen, berichtigen oder löschen könnte: Alles
liegt auf deinem eigenen Gerät, unter deiner Kontrolle.
