---
title: Privacy policy
permalink: /privacy/
description: "FriendButlr's privacy policy: no account, no FriendButlr server, no analytics or advertising. Your notebook stays on your device."
---

**English** · [Deutsch](../de/privacy/) · [Español](../es/privacy/) · [Français](../fr/privacy/) · [Português](../pt/privacy/)

# FriendButlr privacy policy

Last updated 24 December 2026. This describes FriendButlr 0.2.3.

## Privacy at a glance

- No account, and no FriendButlr server.
- No analytics, advertising or crash reporting.
- The app's own code makes no network requests. A copy from an app store asks
  that store whether you have bought it, and the price.
- Your notebook stays on your device. Something leaves it only when you
  send it: you export a backup or a sync file, or press a button such as
  Call or Open in maps. Your device's own backup may also include it.

How to check, rather than take our word for it:

- Read [the Android permissions](#permissions-on-android): every one the app declares
  is listed, with why it is needed.
- Open a backup file. Unless you set a backup password, it is plain JSON,
  in [a documented format](../backup-format/).
- Turn the network off (airplane mode) and use the Android or Windows app.
  It keeps working, because it needs no server.
- The source code is not public at the moment, so you cannot read it
  yourself yet.

The full policy below is the authority; each line above is explained in it.

## Summary

FriendButlr keeps your notebook on the device you use it on. There is no account
and no FriendButlr server. FriendButlr contains no analytics, advertising or crash
reporting, and none of its code sends your data anywhere. Your data leaves
the device only when you export a backup file and send it somewhere yourself,
or when your device's own backup includes it (see "Android system backup").

## What FriendButlr stores

Only what you type in or import:

- People: name (with first and last name), group (and any other groups they are also in), and if you add them a phone number, an email address,
  a home address, the time zone where they live,
  free-text notes about the person, how close you are (a tier you choose),
  and how often you want to catch up.
  Whether you have paused or snoozed their reminders, and since when, is
  stored with them.
- Dates to remember for each person, such as birthdays. When you acknowledge
  one on Upcoming, the day you did is stored with it.
- Your log of calls, meet-ups, messages and notes for each person,
  including text you dictated (see "Dictating a note"). Recordings are not
  stored.
- Recommendations each person gave you.
- Facts you pin to a person, such as a partner's name or a gift idea.
- Links you make between two people: that they are family, friends or (ex-)colleagues, or
  that they know each other.
- A photo of a person, if you add one or it comes in a contact file you
  import.
- Tags you make up and put on people, such as a choir or a street. They are
  kept with the rest of the notebook, go into backups, and are written into
  contact files you export (vCard and CSV) alongside the group.
- Types of contact you add or rename for that log, such as "Video call",
  and whether each counts as being in touch. They are kept and backed up
  like the rest of the notebook.
- Which details you marked as not needed for someone under Check details,
  such as no email for a person who does not use it. Kept and backed up like
  the rest of the notebook.
- Meet-ups you plan: the date, and if you add them a time, place and note,
  and who is coming, with, if you keep a guest list, whether you have asked
  each person and how they replied (typed in by you: nothing is sent to them).
  Kept and backed up like the rest of the notebook. On the
  day, the reminder shows the names and place unless the app lock is on.
  Add to calendar puts one plan in a calendar file (see Backups and export).
- Reminders to arrange a meet-up (Remind me to arrange) and general reminders
  about someone (Remind me, such as Wish her merry Christmas): who it is
  about, the day to be reminded, and a note (optional on a reminder to
  arrange; on a general one, what to do). Kept and backed up like the rest
  of the notebook. On the day, the reminder shows the names and note unless
  the app lock is on. Add to calendar in Upcoming puts one in a calendar file
  (see Backups and export); the Dates export does not include them.

In a browser and in the Windows app, FriendButlr also stores the date it last
showed you reminders, so it shows them once a day.
It also remembers how you last sorted the People list, and whether you left its
Filters panel open, on that device only.
On every device it stores the day the app was last opened (and the one before
that), on that device only, so that after time away Upcoming starts with a few
people rather than everyone; this is not in backups and does not sync.
It also stores the day a backup was last restored or imported there, so what
that backup brings is not greeted as a return from time away, and when the app
was first used on that device, so the reminder to back up counts from then;
both stay on that device only, are not in backups and do not sync.
If you choose a language in Settings, it remembers that choice, on that device
only; otherwise it reads which language the device is set to. All the app's
translations are part of the app: none is downloaded.
If you choose a text size in Settings, it remembers that choice the same way,
on that device only; it is not in backups and does not sync.
Search runs on the device over the notebook already there; what you search
for is not stored or sent anywhere.

If you turn on the app lock, FriendButlr stores its settings in the same local
storage as the rest of the app: a salted one-way hash of your PIN (never the
PIN), how long before it locks, whether biometric unlock is on, an identifier
for the Windows Hello or browser credential if you use one, and a count of
recent wrong PINs. These are not part of backup files. FriendButlr never sees or
stores your fingerprint or face; the device checks those and tells FriendButlr
yes or no.

## Where it is stored

- **In a browser, or installed from a browser**: in that browser's storage for
  the site FriendButlr is served from.
- **Android app**: in the app's private storage on the phone.
- **Windows app**: in your Windows user profile, under `%APPDATA%\FriendButlr`.
  The copy from the Microsoft Store keeps it in the folder Windows gives that
  app in your user profile instead; Settings, Where your data is, shows where.

FriendButlr does not encrypt this data itself. It is protected by whatever
protects the device: its screen lock, its disk encryption and your user
account.

A browser can clear a site's storage when you clear your browsing data, and
some browsers do so for sites that have not been opened for a while. Export a
backup if the notebook matters to you.

## Accounts, servers and analytics

There are none. FriendButlr has no sign-in, no server that receives data, and no
analytics, advertising, crash reporting or tracking code. The people who make
FriendButlr cannot see your notebook and could not hand it to anyone.

FriendButlr is paid for after a free trial. A copy from Google Play or the
Microsoft Store asks that store whether you have bought the full version, and
its price: when it opens, when you open Settings, and when you press Buy or
Restore purchase. The store answers from
your own store account, under its own privacy policy. FriendButlr sends nothing
else with the question, and nothing from your notebook. A copy that is not
from a store asks nothing. The day the trial started, and whether a purchase
was found, are kept on the device only, and are not in backups or the sync
file.

In the copy from the Microsoft Store, FriendButlr asks Windows, and Windows
asks Microsoft over the internet, using the Microsoft account you use in the
Store. You pay in the Store's own window. FriendButlr is told only whether the
purchase went through: it never sees your name, your account or how you paid.

If you install FriendButlr from the Microsoft Store, Microsoft handles the
download and updates under its own privacy statement, and tells the publisher
how many people installed it and bought it. Windows may also send Microsoft a report when an
app crashes, depending on your Windows diagnostic data settings, and Microsoft
can share those reports with the app's publisher. FriendButlr adds nothing to
them.

## Network connections

FriendButlr's own code makes no network requests. The software it runs inside
makes some:

- **In a browser**: the browser downloads the app's files from the site that
  hosts it, and checks that site for a newer version when you open the app.
  The host sees what any website sees, such as your IP address and browser
  type. Nothing from your notebook is in those requests. FriendButlr is not hosted
  on a public site yet.
- **Android app**: the app's files are inside the app, so nothing is
  downloaded when it runs.
- **Windows app**: the app's files are inside the app, and it does not update
  itself (the copy from the Microsoft Store is updated by the Store, and has
  Windows ask the Store about your purchase and the price, as described
  above). It is
  built on Electron, which includes the Chromium browser engine. Chromium's
  spell checker can download a dictionary file for your language from
  Google's servers. That request does not contain what you
  type. This has not been measured on a Windows PC.

The Call, Message and Email buttons pass that one phone number or email
address to your device's phone, messaging or mail app when you press them.
What you then say or write happens in that app: this app does not send,
read or see your calls, messages or emails, and asks for no permission to.
Afterwards it offers to log the contact; nothing is saved unless you choose
"Log it". Message is shown on Android, iPhone and iPad only.

A home address is kept on the device, and in backups and the sync file,
like a person's other details; it is written into contact files you export
(vCard and CSV). Open in maps, under the address, passes that address to a
maps app when you press it: on Android, whichever maps app you have; on an
iPhone or iPad, Apple Maps; elsewhere, OpenStreetMap's website in your
browser, which then receives the address as a search. Nothing is passed on
unless you press it.

A person's time zone, if you choose one, is kept like their other details.
The list of zones comes from your device, the suggestion from a country is
built into the app, and the time where they are is worked out on the
device: nothing is looked up online. It is not written into exported
contact files.

## Permissions on Android

The Android app declares these permissions and no others. It does not ask
for your location, camera, files or call log, and it cannot change your
contacts. It asks for the microphone only if you use dictation.

- `INTERNET`: declared by the framework the app is built with (Capacitor),
  which shows the app in a web view. FriendButlr's code does not use it to send or
  fetch anything.
- `READ_CONTACTS`: optional, and only for importing people from the phone's
  contacts. Android asks you for this when you tap "Import from this phone",
  and not before. See "Importing from your phone's contacts". The permission
  to change contacts (`WRITE_CONTACTS`) is not declared.
- `RECORD_AUDIO`: optional, and only for dictating a note. Android asks you
  for this the first time you tap Dictate, and not before. Speech is turned
  into text on the phone and no recording is kept. See "Dictating a note".
- `POST_NOTIFICATIONS`: to show reminders. Android asks you for this when you
  turn reminders on in Settings, and not before.
- `SCHEDULE_EXACT_ALARM`: so a reminder arrives at the time you chose and not some time
  later. On Android 14 and later this is off until you allow it; FriendButlr
  offers a button for that in Settings and does not open the system screen
  unasked. Without it a reminder still arrives, but can be late.
- `RECEIVE_BOOT_COMPLETED`: to put your scheduled reminders back after the
  phone restarts, and to move the home-screen widget on to the right day. The
  same steps run after the app is updated.
- `WAKE_LOCK`: so a reminder can be delivered while the phone is asleep.
- `USE_BIOMETRIC`: to ask Android to check your fingerprint or face when you
  choose biometric unlock for the app lock. Android does the check and gives
  FriendButlr only a yes or no.

`WAKE_LOCK`, `SCHEDULE_EXACT_ALARM`, `RECEIVE_BOOT_COMPLETED` and
`POST_NOTIFICATIONS` come from the notifications component FriendButlr uses
(`@capacitor/local-notifications`). The components used to hand a file to
the share sheet (`@capacitor/filesystem`, `@capacitor/share`) declare no
permissions.

FriendButlr also reads whether Android's battery optimisation applies to it, to
tell you in Settings when that may hold reminders back, and can open its own
page in Android's settings for you to change it. Neither needs a permission,
and FriendButlr does not ask to be exempted.

## Permissions in a browser and on Windows

FriendButlr asks for permission to show notifications when you turn reminders on.
In a browser that offers dictation (see "Dictating a note"), the browser asks
for the microphone the first time you tap Dictate. FriendButlr asks for nothing
else.

The Windows app can start when you sign in to Windows and wait by the clock
with no window, so reminders arrive without opening it. This is off unless
you turn it on in Settings. Turning it on adds FriendButlr to your own Windows
startup apps (an entry named FriendButlr, visible in Windows Settings, Apps,
Startup); turning it off, or uninstalling, removes it. The copy from the
Microsoft Store does not offer it. While it waits FriendButlr does what it
does when open and nothing more: it reads your notebook on the PC to work out
the day's reminders, and makes no network requests.

## Home-screen widget (Android)

If you add FriendButlr's widget to your home screen, it shows the next few people
to catch up with and dates coming up. The widget cannot read your notebook,
so whenever your data changes and when the app starts, FriendButlr writes a
short list for it in the app's private storage on the phone: for each of the
next six weeks, the names (or initials) and occasions to show that day, and
an identifier for each person so a tap opens them. Nothing is uploaded. The
list is replaced each time, removed with the app, and left out of Android's
own backup of the app's data.

A home screen can be seen by anyone who can see the phone. In Settings, Home-
screen widget, you can show initials instead of names; the list then holds no
names, and a date's label is shown only if it is a plain word such as
Birthday or Anniversary, otherwise it reads "A date", since a label you typed
may name someone. While the app lock is on, the list holds nothing about anyone and the
widget only says that FriendButlr is locked. The widget's "Caught up" button opens
the app to log the catch-up, so the app lock still applies. The widget's
setting is kept on this device and is not part of a backup.

## Reminders

Reminders are created on the device from your own data. No server sends
them. On a phone they are handed to the system's alarm service up to a year
ahead, so the name and occasion of each are held by the system until then. A
reminder shows the person's name and the occasion, so it can be read on a lock
screen by anyone who can see the device. If you turn on the app lock, reminders
say only that you have a reminder, with no name or occasion, and reminders
already on the screen are cleared. Reminders that the phone's alarm service
holds are rewritten with the generic text when you turn the lock on. The app
lock does not encrypt your notebook: it keeps out someone using the app, not
someone who can read the device's files.

## Dictating a note

Optional. Where it is offered, a Dictate button under "Log a conversation"
turns what you say into text in the note field, for you to correct before you
save. FriendButlr uses speech recognition only where it runs on your device, so
your voice is not sent anywhere. It never falls back to an online speech
service. No recording is kept: the recogniser hands FriendButlr text, and only the
text you save is stored.

- **Android 12 and later**: FriendButlr uses Android's on-device speech recogniser.
  If the speech pack for your language is not on the phone, FriendButlr says so and
  offers a button to download it through Android; that download comes from
  your phone's speech service (on most phones Google's), contains none of your
  speech, and happens only if you press it. Older Android versions can only
  be asked to prefer offline recognition, which they may ignore, so FriendButlr
  does not offer dictation on them.
- **In a browser**: offered only if the browser supports speech recognition
  that the web standard requires to run on the device, and has the language
  pack for your language. Otherwise the browser's speech recognition may send
  your voice to its maker's servers, so FriendButlr does not offer it. Chrome on a
  computer may offer to download the language pack from Google once; that
  download contains none of your speech.
- **Windows app and iPhone**: not offered. The Windows app has no speech
  recogniser that is guaranteed to run on the computer, and it refuses
  microphone access.

Dictation stops when you leave the app or it locks, so the microphone is not
left open in the background. Where dictation is not offered, "Why can't I
dictate?" under the note field gives the reason. You can withdraw the microphone permission at any time in
your device's or browser's settings. This has not yet been tested on a phone
or with a browser's on-device recognition.

## Importing contacts from a file

You can import people from a vCard or CSV file exported from Google
Contacts, Outlook or iCloud. FriendButlr reads the file on the device. It does
not sign in to those services, does not upload the file, and does not change
the file or your address book. Importing from a file never
reads the phone's own contacts.

## Importing your Facebook friends

You can import your friends list from the file Facebook's "Download Your
Information" gives you (the .zip, or the friends JSON file inside it).
FriendButlr reads the file on the device. It does not sign in to Facebook,
contact Facebook or any other service, or upload the file. Inside a .zip it
opens only the friends list; photos, messages and anything else in the
archive are not read.

From that list FriendButlr keeps only what you choose to import: each
friend's name and the month you became friends on Facebook, stored as a
pinned fact ("Facebook friend since"). Nothing is saved until you confirm,
and the file itself is not kept.

## Importing from your phone's contacts

Android app only, and optional. FriendButlr works fully without it.

FriendButlr asks for the Contacts permission only when you tap "Import from this
phone". If you allow it, FriendButlr reads your contacts once, on your phone, to
show you a list. Only the people you tick are copied into FriendButlr: their name,
one phone number, one email address, one postal address (the home one if
it is marked), their birthday, and their company and notes.

FriendButlr does not read your contacts again unless you tap the import again. It
never reads them in the background, and it never changes, adds to or deletes
anything in your address book. Nothing it reads is uploaded or sent anywhere.

If you refuse the permission, nothing is read and importing from a file still
works. You can withdraw the permission at any time in Android's Settings,
under Apps, FriendButlr, Permissions. People you have already imported stay in
FriendButlr until you delete them.

This has not yet been tested on a phone.

## Photos

You can give a person a photo on their Edit page, by choosing a picture or,
on a phone or tablet, by taking one. FriendButlr asks for no permission to do
this. It uses the system's own picker and camera, which open only when you
tap Choose photo or Take photo. The Android app does not declare the camera
or storage permissions; the iPhone app describes its camera use, and iOS asks
you the first time you take a photo.

FriendButlr shrinks the picture on the device to a square of at most 256 by 256
pixels and saves it again as a new JPEG. That copy keeps only the picture:
the location, the time it was taken, the camera's details and any other
metadata in the original are left out. The original is not kept.
When you take a photo in the Android app, the camera app first saves the
full-size picture, with whatever location the camera records, in FriendButlr's
own folder in the phone's storage (under `Android/data`, not in your
gallery) so that FriendButlr can read it. FriendButlr deletes that file as soon as it
has made its small copy, and deletes any such file left over (for example
from a cancelled photo, or if the app was closed in between) whenever the
app starts or the photo buttons are shown. Until then it could be included
in Android's own backup (see "Android system backup"). This has not yet been
checked on a phone.

Importing a vCard keeps a photo carried inside the file (one larger than
about 1.5 MB is ignored). When a file carries more than 200 photos, you can
choose not to import them. A contact file can
also give a photo as a web address (Google Contacts does this); FriendButlr
ignores those and never downloads them, because doing so would tell that
server who you are importing. Photos are in backups, in the sync file and in
the vCard export, and nowhere else. Removing a photo goes back to the
person's initials.

## Backups and export

Export backup writes your whole notebook, photos included, to one file and hands it to your
device's share sheet or saves it as a download. The file is not encrypted
unless you set a backup password (see "Automatic backups"). Where it goes
from there is your choice, and whoever has the file can read it if it is not
encrypted. The format is described in
[the backup file format](../backup-format/).

Export to other apps (Settings) writes contact and calendar files the same
way. The Dates calendar file also holds each meet-up you have planned that is
still to come: who is coming, the place and the note.

Add to calendar writes a calendar file (`.ics`) for one thing:

- a planned meet-up: the names of the people in it, the date and time, the
  place and the note;
- a birthday or other date, from Upcoming: the person's name, what the date
  is and its day, repeating every year (the same as that date in the Dates
  calendar file);
- a catch-up, from Upcoming: the person's name and the day it is due;
- a reminder to arrange a meet-up, from Upcoming: the names of the people in
  it, its day and its note;
- a general reminder, from Upcoming: its note (what to do), the names of the
  people it is about and its day.

No phone number, email, address or other detail goes in. Each file also
carries a reminder at your reminder time on the day. It is made only when you
tap Add to calendar, never on its own. It then goes through your device's
share sheet or is saved as a download, so it leaves FriendButlr only when you
share or open it, and then reaches whichever app or calendar you choose, which
keeps it under its own terms. The file name holds only what kind of thing it
is and the date, not any name.

Import backup reads a file on the device and merges it into the notebook.
Restore from backup does the same and also brings back what you have deleted
since the backup was made.

## Automatic backups

In the Windows and Android apps you can choose a folder in Settings, Backups.
FriendButlr then saves a backup file there on its own, at most once a day and only
while the app is open, and keeps the newest five automatic files, deleting
older ones that it saved. It never touches other files in the folder, including
backups you exported yourself. The folder is one you pick with your device's
own folder chooser; FriendButlr can write to that folder only and gets no other
access to your storage. FriendButlr does not upload the files. If the folder is one
that your own cloud drive syncs, that service copies them, under its terms and
not this policy.

Settings shows when the last backup was made and warns when it is old. In a
browser, which cannot write to a folder by itself, you are reminded to export.

You can set a backup password. Backups, both exported and automatic, are then
encrypted with it on the device (PBKDF2-HMAC-SHA-256 and AES-256-GCM). The
password is not stored and cannot be recovered: if you forget it, those files
cannot be opened. The device keeps the key made from the password so that
automatic backups can be encrypted, which protects the files once they leave
the device and not the notebook on the device itself. The `friendbutlr-sync.json`
file described below is not encrypted by this password; it has its own
(Encrypt the sync file, below). Setting a password
replaces the unprotected automatic backups FriendButlr saved earlier with a
protected one; backups you exported earlier are left as they are.

## Phone and computer

To have the same notebook on two devices, FriendButlr writes a file called
`friendbutlr-sync.json`, in the backup format, and merges the copy your other
device wrote. It is not encrypted unless you turn on Encrypt the sync file
(below). FriendButlr does not send this file anywhere and
does not sign in to anything. It reaches the other device only if you keep it
in a folder that your own cloud drive (OneDrive, Google Drive, Dropbox)
syncs, and then that service holds a copy under its terms, not FriendButlr's.

- **Windows app, and Chrome or Edge on a computer**: you choose one folder.
  FriendButlr reads and writes only files named `friendbutlr-sync` followed by `.json`
  in that folder, and only when you press Sync with folder. It remembers
  which folder you chose, on that device.
- **Android app**: FriendButlr writes the file to the app's private storage and
  hands it to Android's share sheet. You choose the app that receives it. To
  read a file, you pick it in Android's file picker.

The file also records what you deleted (which record, and when, not its
contents) for 365 days, so the other device can delete it too.

**Encrypt the sync file** (optional, off by default): with a password you
choose, the sync file is encrypted on the device before it is written or sent
(PBKDF2-HMAC-SHA-256 and AES-256-GCM, as for protected backups), so your
cloud drive, and anyone who can open the folder, holds only the encrypted
file. Every device that syncs needs the same password. The password is not
stored and cannot be recovered; each device keeps the key made from it (in
the app's own storage on that device, not in backups or the sync file) so it
can sync without asking each time. A device without the password, or given
the wrong one, does not read, merge or write over the file. A device that
encrypts asks before it merges a sync file that is not encrypted, since
anyone who can write to the folder could have put one there; if you choose
Leave it, nothing is merged from that file. Like the backup
password, this protects the file once it leaves the device, not the notebook
on the device itself.

### AI assistants

The source code includes an optional program, the FriendButlr MCP server
(`mcp/`), that you can run on your own computer to let an AI assistant (Claude
Desktop, Claude Code or another that speaks the Model Context Protocol) read
the sync folder and, unless you start it read-only, add files to it. It is
not part of the app and nothing runs it unless you set it up. When you do,
whatever the assistant reads through it, which can be anything in your
notebook, is sent to the company that runs the assistant, under that
company's terms, not FriendButlr's. The changes it makes are saved as extra
files named `friendbutlr-sync-ai-` followed by a time and `.json`, which the
app merges and removes on its next sync. They are encrypted when the sync file
is, with the password you give the server. It never
writes `friendbutlr-sync.json` and never changes or deletes a file it did not make.

## Android system backup

Android can back up apps' data to your Google account and copy it to a new
phone, if you have turned that on in the phone's settings. FriendButlr's Android
app does not opt out of this, so your notebook may be included. That copy is
made by Android under Google's terms, not by FriendButlr. Whether Android includes
the notebook in practice has not been tested on a phone.

## Deleting your data

Deleting a person in FriendButlr deletes their dates, notes, recommendations,
pinned facts, tags and links to other people with them, and takes them out of
planned meet-ups and reminders to arrange one (one left with nobody is
deleted). Deleting a tag
takes it off everyone and deletes nobody.

To remove everything, use **Settings, Delete everything on this device** (type
ERASE to confirm). Forgot PIN? on the lock screen does the same. It deletes,
on this device:

- both of FriendButlr's databases (the notebook, and the backup state with any
  backup password key and sync file key), deleted rather than emptied;
- every setting FriendButlr keeps in the app's local storage, including the
  app lock and PIN, reminder and widget settings, sort order, whether the People
  filters are open, language and text size;
- reminders scheduled on Android, and reminders already showing;
- the Android widget's stored rows, so it shows "open the app";
- the automatic backup folder and sync folder it remembers: on Android the
  permission to the backup folder is given up, and the Windows app forgets
  both paths; a browser's sync folder goes with the database;
- files left in the Android app's cache from sharing an export or backup;
- the Windows app's "Start at sign-in", turned back off.

Then the app starts again as if just installed. It cannot delete:

- backup files you exported or saved, and the files in an automatic backup
  folder or the sync file in your cloud drive: delete those where they are;
- a copy in Android's own backup to your Google account (see above);
- things the system keeps rather than FriendButlr: the permission to show
  notifications, a speech-recognition language pack Android downloaded for
  dictation, and a Windows Hello or passkey credential made for the app lock.

Uninstalling also removes FriendButlr's data on Android, and clearing the site's
data does in a browser. Uninstalling the Windows app keeps your data so that
an upgrade does not lose it; the `%APPDATA%\FriendButlr` folder holds it.
Uninstalling the copy from the Microsoft Store deletes its data, because
Windows removes a Store app's folder with it: export a backup first if you
want to keep the notebook.

## If development stops

Your notebook would keep working. The Android and Windows apps run without
any server. A copy installed from a browser keeps opening offline for as long
as the browser keeps its files, so export a backup if you rely on one.

You can export everything at any time, with no account and no server
involved. The backup is a plain JSON file whose format is written down in
[the backup file format](../backup-format/), so it can be read without FriendButlr.

## Changes to this policy

This policy is updated in the same change as any change to what FriendButlr
stores, which permissions it asks for, or what leaves the device. Those
changes are listed in the app's release notes.

## Contact

Questions about this policy or your data: open an issue at
[github.com/leonarduk/FriendButlr/issues](https://github.com/leonarduk/FriendButlr/issues).
Issues are public, so please do not include personal details. FriendButlr
holds no data about you to look up, correct or delete: everything is on your
own device, under your control.
