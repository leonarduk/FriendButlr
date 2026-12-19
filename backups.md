---
title: Keeping your notebook safe
permalink: /backups/
description: "How to back up your FriendButlr notebook, move it to a new phone, and keep the same notebook on a phone and a computer."
---

# Keeping your notebook safe

FriendButlr has no account and no server. Your notebook is kept only on your
device, which keeps it private, but it also means that if the device is lost,
broken or reset, anything not in a backup is lost with it. This page shows how
to keep a copy, how to move to a new phone, and how to use the same notebook on
two devices.

Everything here is in **Settings**. Nothing leaves your device unless you send
it somewhere yourself.

## Export a backup

A backup is one file holding your whole notebook: people, notes, dates,
recommendations, pinned facts, who knows whom, tags, photos and planned
meet-ups.

1. Open **Settings** and go to **Your data**.
2. Tap **Export backup**.
3. On Android, the share sheet opens: save the file to a drive, email it to
   yourself or pass it to another app. A browser that can share files does the
   same; otherwise the file downloads. The Windows app asks where to save it.

![Settings, Your data: "Everything is stored on this device only", with Export backup, Import backup and Restore from backup](../assets/guide/16-backup.png){: width="320" style="border: 1px solid #d0d7de; border-radius: 6px"}

**Where to keep it.** Keep the file somewhere that is not the device itself:
your own cloud drive, a computer, or a USB stick. Unless you set a backup
password (below), whoever has the file can read it, so treat it as you would a
private diary.

A backup does not hold this device's own settings: reminders, the app lock,
the backup folder and password, and the widget. You set those again on a new
device.

## Automatic backups (Android and Windows)

In the Android and Windows apps, FriendButlr can save a backup for you.

1. Open **Settings** and go to **Backups**.
2. Tap **Choose backup folder** and pick a folder with your device's own folder
   chooser.
3. That's it. FriendButlr saves a backup there at most once a day, while it is
   in use and something has changed, and keeps the newest 5.

FriendButlr can write only to the folder you chose, and it never touches other
files in it, including backups you exported yourself. It uploads nothing. If
you pick a folder that your own cloud drive (OneDrive, Google Drive, Dropbox)
keeps in sync, your drive copies the backups too, which also covers losing the
device.

Under **Backups** you can also tap **Back up now**, **Change folder** or
**Stop automatic backups**. Settings shows when the last backup was made, and
warns you if 7 days go by without one.

You can also choose a backup folder on the last step of the short start the
first time you open the app.

## In a browser: the reminder to export

A browser cannot save files by itself, so there are no automatic backups when
you use FriendButlr in a browser or install it from one. Instead:

1. Export a backup now and then, as above.
2. If your last backup is more than 30 days old, FriendButlr reminds you with a
   note at the top of the page. Tap **Backup settings** to go straight there.

A browser can also clear a site's storage when you clear your browsing data,
and some browsers do so for sites that have not been opened for a while. If the
notebook matters to you, keep an exported backup.

## A backup password

You can protect your backups with a password. Both the backups you export and
the automatic ones are then encrypted on your device before they are saved.

1. Open **Settings** and go to **Backups**.
2. Tap **Set a backup password**.
3. Type it under **Password** and again under **Password again**, then tap
   **Save password**.

**Write the password down somewhere safe.** It is not stored anywhere and
nobody can recover it for you. If you forget it, those backups cannot be
opened.

A few things to know:

- **Import backup** and **Restore from backup** ask for the password when you
  open a protected file.
- Backups you exported before setting the password stay as they were, readable
  by anyone; delete any you no longer want. Unprotected automatic backups in
  the folder are replaced with a protected one.
- The password protects the files once they leave your device. It does not
  encrypt the notebook on the device itself, and it does not encrypt the
  `friendbutlr-sync.json` file used for two devices (below).
- You can change or remove it later with **Change password** or **Remove
  password**.

## Moving to a new phone

1. On your old phone, open **Settings**, **Your data** and tap **Export
   backup**. If the file will pass through email or a cloud drive, consider
   setting a backup password first.
2. Get the file onto the new phone: through your cloud drive, email or a
   computer.
3. Install FriendButlr on the new phone and open it. On the first screen,
   **Restore a backup in Settings** takes you straight there.
4. Tap **Import backup** or **Restore from backup** and choose the file. On a
   new phone with nothing in it yet, either brings your whole notebook across.
5. Set up reminders, the app lock and a backup folder again, since those belong
   to each device.

The same steps work for moving between any two devices, for example from a
browser to the Android app.

**The difference between the two buttons.** **Import backup** merges the file
into what is already on the device: for each record the more recent change is
kept, and anything you deleted here stays deleted. **Restore from backup** also
brings back what you have deleted since the backup was made, so it is the one
to use if you deleted something by mistake. Neither removes anything you added
since.

**Android's own backup.** If you have turned on your phone's backup to your
Google account, Android may include FriendButlr's data and copy it to a new
phone. That copy is made by Android under Google's terms, not by FriendButlr,
and it has not been tested, so don't rely on it: export a backup as well.

## Using two devices

To keep the same notebook on, say, your phone and your computer, FriendButlr
passes one file, `friendbutlr-sync.json`, between them through a folder that
your own cloud drive keeps in sync (OneDrive, Google Drive, Dropbox).
FriendButlr signs in to nothing and uploads nothing; your drive's app moves the
file.

**In the Windows app, and in Chrome or Edge on a computer:**

1. Open **Settings** and go to **Phone and computer**.
2. Tap **Choose folder** and pick a folder your cloud drive syncs. You only do
   this once.
3. Tap **Sync with folder** whenever you want to bring the two devices
   together. It reads the file your other device left there, merges it in and
   writes the result back.

**In the Android app, and other browsers:**

1. Open **Settings** and go to **Phone and computer**.
2. Tap **Open from cloud drive** and choose the `friendbutlr-sync.json` file
   your other device saved, so its changes are merged in.
3. Tap **Send to cloud drive** and save this device's copy back to the same
   folder.

**It is not automatic.** Nothing moves until you do it, on each device. You can
edit on both in between: for each person, note or date the most recent change
is kept, and things you deleted stay deleted. Deletions are remembered for a
year, so a device left unsynced for longer than that can bring deleted things
back.

The sync file is not encrypted, even if you have set a backup password, and
your cloud drive holds a copy under its own terms. Syncing is not a backup on
its own: keep exporting backups too.

## If development stops

Your notebook would keep working.

- The Android and Windows apps run without any server, so they carry on as
  they are.
- A copy installed from a browser keeps opening offline for as long as the
  browser keeps its files. If you rely on one, export a backup.

You can export everything at any time, with no account and no server involved.
The backup is a plain JSON file, and its format is written down in full on the
[backup file format](../backup-format/) page, so your notebook can be read
without FriendButlr.
