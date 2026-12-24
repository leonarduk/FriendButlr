---
title: Backup file format
permalink: /backup-format/
description: "The FriendButlr backup file format: one JSON file holding the whole notebook, described so it can be read without the app."
---

**English** · [Deutsch](../de/backup-format/) · [Español](../es/backup-format/) · [Français](../fr/backup-format/) · [Português](../pt/backup-format/)

# FriendButlr backup file format

A FriendButlr backup is one JSON file holding everything in the notebook. This
page describes it so the data can be read without FriendButlr, by a person or by
another program. It describes format version 1, which is what FriendButlr 0.1.0
writes.

## The file

- **Name**: `friendbutlr-backup-YYYY-MM-DD.json` for a backup you export. The
  automatic backups saved to a folder (Settings, Backups) are
  `friendbutlr-auto-backup-YYYY-MM-DDTHH-MM-SSZ.json`, with the time in UTC. The
  name is not checked on import.
  The file passed between a phone and a computer (Settings, Phone and
  computer) is the same format under the fixed name `friendbutlr-sync.json`.
  Copies named `friendbutlr-sync` followed by anything and `.json` are merged
  too. The MCP server (`mcp/`) writes its changes as such copies,
  `friendbutlr-sync-ai-<time>-<random>.json`, holding only the records it
  changed and its tombstones.
- **Encoding**: UTF-8 JSON, indented with two spaces.
- **Not encrypted, unless you set a backup password** (Settings, Backups):
  then the file is the envelope described under "Password-protected
  backups", and the content below is what is inside it. Without a password
  anyone who can open the file can read it. The `friendbutlr-sync.json` file
  (and its copies) does not follow the backup password: it is encrypted only
  when Encrypt the sync file is on, with its own password, described under
  "Encrypted sync files".
- **Complete**: every person, date, note, recommendation, pinned fact,
  link between people, photo, tag and contact type you changed or added
  is in the file.
  Settings held by the device, such as whether notifications are allowed,
  are not.

## Top level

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

- `app`: always `"friendbutlr"`.
- `version`: the format version, the number `1`. FriendButlr refuses a file with
  any other value.
- `exportedAt`: when the file was written, as an ISO 8601 time in UTC.
- `people`, `dates`, `notes`, `recs`: arrays of the records described below.
  All four must be present. Any of them may be empty.
- `facts`, `links`: arrays of the pinned facts and links described below.
  Files written before these existed leave them out, and FriendButlr reads such
  a file as having none.
- `photos`: an array of the photos described below. Files written before
  photos existed leave it out, and FriendButlr reads such a file as having none.
- `tags`, `personTags`: arrays of the tags, and of which person carries
  which tag, described below. Files written before tags existed leave them
  out, and are read as having none.
- `contactTypes`: the contact types described below. Files written before
  these existed leave it out, and FriendButlr reads such a file as having the
  built-in types only.
- `checkDismissals`: the checks under Check details that the user said do
  not apply to someone, described below. Files written before these existed
  leave it out, and are read as having none.
- `plans`: the planned meet-ups described below. Files written before these
  existed leave it out, and are read as having none. A version that does not
  know plans ignores the key: it neither imports nor deletes them.
- `arrangeReminders`: the reminders to arrange a meet-up described below.
  Files written before these existed leave it out, and are read as having
  none. A version that does not know them ignores the key, as with plans.

- `tombstones`: records of deletions, described below. Files written before
  these existed leave it out, and FriendButlr reads such a file as having none.

Every record has an `id`, a string that is unique within its array. FriendButlr
generates a random UUID. Dates, notes, recommendations and pinned facts
point at their person with `personId`.

Fields marked optional are left out of the record when they have no value.

Every record in every array can also carry `updatedAt`: when it was last
changed on any device, as an ISO 8601 time in UTC, for example
`"2026-12-18T09:30:00.000Z"`. FriendButlr sets it on every change. It is left out
of the examples below. A record without one, as in files written before it
existed, counts as older than any record that has one.

## People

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

- `name`: text, required, not empty. The full name as shown. It stays the
  authoritative name: versions before first and last names read only this,
  and a reader that does not know the fields below can ignore them.
- `firstName`, `lastName`: optional text, the name in two parts. Written
  together with `name`, which is then always the two joined with one space
  (`"Ada" + "Example"` is `"Ada Example"`; either part may be absent, as for
  `"Cher"`). Records from older versions have neither. An older version that
  renames someone changes `name` and leaves the parts as they were, so a
  reader must check that the parts, trimmed and joined, still equal `name`
  (ignoring runs of spaces); when they do not, `name` wins and the parts are
  ignored. Writers must never write parts that do not make up `name`. A
  record without usable parts is not rewritten on reading: the app offers a
  suggested split (Split names) and saves it only when the user does.
- `group`: one of `"friends"`, `"family"`, `"colleagues"`, `"other"`. The
  person's main group: it sets the colour of their circle and is the only
  group an older version reads.
- `extraGroups`: optional list of the other groups the person is also in,
  from the same four values, in the order above. It never holds `group`
  itself and has no repeats; a person in one group has no `extraGroups` key.
  A person is in a group when it is `group` or listed here. Reading is
  forgiving: a value that is not a list counts as absent, and an unknown
  group, a repeat or `group` itself is dropped rather than refusing the
  file. Files written before people could be in several groups have none. A
  version that does not know the key keeps it when it merges or edits the
  record (records are merged whole and an edit changes only the fields it
  sets) but does not show it; such a version can set `group` to a group
  already listed here, which a reader drops from the list as above. Merging
  two people with an older version's Find duplicates keeps only the kept
  person's `extraGroups`.
- `phone`, `email`, `about`: optional text, stored as typed.
- `address`: optional home address, an object whose parts `line1`, `line2`,
  `city`, `region` (county, state or province), `postcode` and `country`
  are each optional text. Empty parts are left out, and a person with no
  address has no `address` key. A file whose `address` is not an object, or
  has one of these parts as anything but text, is refused as damaged. Other
  keys inside it are kept and ignored. Files written before addresses
  existed have none, and a version that does not know addresses keeps the
  key when it merges the record but does not show it.
- `timeZone`: optional text, the time zone where the person lives, as an
  IANA name such as `"Europe/London"` or `"America/New_York"`. The app
  offers the zones the device knows and shows the person's local time from
  it; it never looks a zone up online. A person with no zone has no
  `timeZone` key. A value that is not text, or is empty, is read as absent
  rather than refusing the file. A name this device does not know, as from
  a newer device, is kept but no local time is shown for it. Files written
  before time zones existed have none, and a version that does not know the
  key keeps it when it merges or edits the record but does not show it.
- `cadenceDays`: optional whole number, the days the user wants between
  catch-ups. Absent means no catch-up reminder.
- `snoozedUntil`: optional local calendar date, `YYYY-MM-DD`. The catch-up
  reminder was snoozed and does not fall due before this date. It has no
  effect once the reminder would fall due later anyway. Logging contact
  clears it.
- `closeness`: optional, how close the user is to the person, one of
  `"inner"`, `"close"`, `"regular"`, `"wider"`, closest first. Absent means
  not set. It is a label the user chose, not a score, and it does not change
  `cadenceDays`. A reader that meets a value it does not know should treat
  it as not set.
- `pausedSince`: optional local calendar date, `YYYY-MM-DD`. Present while
  the user has paused reminders for this person: no catch-up reminder is
  shown or notified, whatever `cadenceDays` and `snoozedUntil` say. Anything
  that is not a date counts as not paused.
- `pauseSilencesDates`: optional, `true` or absent. While paused, the
  person's dates (birthdays and the like) are not shown or notified either.
  Ignored when the person is not paused.
- `resumedOn`: optional local calendar date, `YYYY-MM-DD`, the day reminders
  were last resumed after a pause. The catch-up interval counts from this
  day when it is later than the last contact, so resuming does not make the
  person overdue.
- `createdAt`: when the person was added, as an ISO 8601 time in UTC.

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

- `label`: text, required, for example "Birthday".
- `month`: whole number, 1 to 12.
- `day`: whole number, 1 to 31.
- `year`: optional whole number. Left out when the year is not known.
- `acknowledgedOn`: optional local calendar date, `YYYY-MM-DD`: the day of
  the occurrence that was acknowledged on Upcoming. While it equals the day
  the date next falls on, that occurrence is not listed on Upcoming; the next
  year's occurrence no longer matches, so it is listed again. Reminders, the
  widget and Print dates ignore it. A value that is not a real calendar day as
  `YYYY-MM-DD` is dropped on import rather than failing the file.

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

- `date`: the local calendar date of the conversation, as `YYYY-MM-DD`.
- `kind`: one of `"call"`, `"met"`, `"message"`, `"caughtup"`, `"note"`.
  `"caughtup"` is contact logged with the one-tap "Caught up today" button.
  Every kind except `"note"` counts as contact for catch-up reminders.
- `text`: text. May be empty.
- `withIds`: optional array of person ids: the other people who were there,
  when the entry was logged for several people at once (With others, or
  Log it on a planned meet-up). Each of them has their own note with its own
  `id`; this only lets the app show "With Anna and Ben". Deleting a person
  takes them out of it, but it may still name someone deleted on another
  device before a sync, who is then left out of what is shown. Left out when
  the entry was logged for one person.

## Recommendations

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

- `title`: text, required, not empty.
- `category`: text typed by the user, for example "Book". May be empty.
- `done`: `true` when the user has ticked it off, otherwise `false`.
- `createdAt`: when it was added, as an ISO 8601 time in UTC.

## Pinned facts

```
{
  "id": "e7d6c5b4-a392-4817-9f6e-5d4c3b2a1f05",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "label": "Partner",
  "text": "Sam",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `label`: text, required, not empty, typed by the user, for example
  "Partner" or "Gift ideas". One label is built in: a Facebook friends
  import writes `"Facebook friend since"`, always in English, and the app
  shows it in its own language.
- `text`: text. FriendButlr does not save a pinned fact with an empty `text`.
  For `"Facebook friend since"` it is the month as `YYYY-MM` (for example
  `"2014-05"`), shown as a month and year in the app's language; any other
  text under that label is shown as written.
- `createdAt`: when it was pinned, as an ISO 8601 time in UTC. Facts are
  shown in this order.

## Links

A link joins two people in the notebook. There is one record for the pair,
not one for each person.

```
{
  "id": "f8e7d6c5-b4a3-4928-8a7f-6e5d4c3b2a06",
  "fromId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "toId": "1c0a7d2f-5a6f-4d69-8e1f-3a2a6e2d8b12",
  "kind": "friend",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `fromId`, `toId`: the `id` of each person. They must differ.
- `kind`: one of `"family"`, `"friend"`, `"colleague"`, `"knows"`, the
  same four as the groups. These are fixed identifiers, never translated.
  Every kind is symmetric: the order of `fromId` and `toId` carries no
  meaning. `"family"` is any relative, `"friend"` a friend, `"colleague"`
  someone they work or worked with, and `"knows"` says only that the two
  people know each other.
- Older versions stored the family relation in more detail: `"partner"`,
  `"parent"`, `"sibling"`, `"grandparent"`, `"auntUncle"` and `"cousin"`
  (for `"parent"`, `"grandparent"` and `"auntUncle"`, `fromId` was the older
  person). This version reads each of them as `"family"` wherever links come
  in (an import, a restore, a merge, a sync folder and the MCP server), and
  rewrites the ones already on the device as `"family"` when it is first
  opened, with a new `updatedAt`. So the rewritten link wins the merge on a
  device still on an older version, which then shows it as other family. A
  file should not hold these kinds; they are never written again.
- A link of any other `kind` is left out on import, merge and sync, not
  rejected: it was made by a newer version, and the rest of the file is read
  as usual. The device that made it keeps it, because leaving a record out
  is not deleting it: only a tombstone deletes. A version that leaves a link
  out also leaves it out of the sync file it writes back, so the link is
  missing from that file until the newer device next syncs and writes it
  again, and the newer device, merging that file, keeps its own copy.
- `"friend"` is new in this version. Versions before it leave friend links
  out as above, so an older device in the same sync folder neither shows nor
  deletes them. Two cases do change one there: deleting a person on the
  older device deletes all their links, friend links included, as on any
  device; and linking the same two people again on the older device, which
  does not see the friend link, makes a second link for the pair, so the
  later of the two is kept (see Merging) and the friend link may be the one
  deleted. `"colleague"` and `"knows"` are known to older versions too, and
  `"family"` to every version that has Other family links; an older version
  without them leaves `"family"` links out in the same way.
- Version 0.1.0 has no links and ignores `links` altogether. Unreleased
  builds made between it and `"knows"`, which knew just `"partner"`,
  `"parent"` and `"sibling"`, reject a file holding any other kind as
  damaged and import nothing from it; syncing through a folder, such a build
  leaves the folder's file as it is rather than writing over it.
- `createdAt`: when the link was made, as an ISO 8601 time in UTC.

## Photos

A person's photo, at most one per person.

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "data": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD..."
}
```

- `id`: the `id` of the person. A photo's `id` is always its person's, so
  two devices that each add a photo for the same person keep one, not two.
- `personId`: the same value as `id`.
- `data`: the picture as a data URL (RFC 2397) holding base64. FriendButlr writes
  a square JPEG of at most 256 by 256 pixels at quality 0.8, typically about
  14 KB of picture and 19 KB of text, with no EXIF or other metadata.
  It reads `image/jpeg`, `image/png`, `image/gif` and `image/webp`, up to
  100 KB (102,400 bytes) of picture.

Photos have a list of their own rather than a field on the person so that a
photo added on one device and, say, a phone number changed on another both
survive a merge (records are merged whole, see below). A backup of 150
people that all have a photo is about 2.9 MB, against about 45 KB without.

## Tags

A tag is a name the user makes up, such as "Choir", put on any number of
people alongside their group. There is one record per tag in `tags`, and one
record per person carrying a tag in `personTags`.

```
{
  "id": "9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07",
  "name": "Choir",
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `name`: text, required, not empty. Two shown tags never have the same
  name, ignoring case and extra spaces. A name never contains a comma or a
  semicolon: import turns them into spaces, and a name left empty fails the
  file.
- `createdAt`: when the tag was made, as an ISO 8601 time in UTC.
- `mergedInto`: optional, the `id` of another tag. The tag was joined into
  that one (renamed to its name, or the same name made on two devices) and
  is no longer shown. It is kept so that a device that still tags people
  with it has those taggings moved to the other tag when the two merge.

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11|9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "tagId": "9a8b7c6d-5e4f-4a3b-8c2d-1e0f9a8b7c07"
}
```

- `personId`: the `id` of the person.
- `tagId`: the `id` of the tag.
- `id`: the `personId` and the `tagId` joined by `|`, so a person carries a
  tag at most once, on every device.

Renaming a tag changes only its record in `tags`. Deleting a tag deletes it,
its records in `personTags` and the tags joined into it, and deletes nobody.

## Contact types

The built-in types of entry need no record. A record appears only when the
user renames or hides a built-in type, or adds a type of their own, so a
notebook whose types were never changed has an empty `contactTypes`.

```
{
  "id": "type:9a4c2e71-3b5d-4f08-a6e2-1d7b8c0f5e33",
  "name": "Video call",
  "counts": true,
  "hidden": true,
  "createdAt": "2026-12-01T18:00:00.000Z"
}
```

- `id`: for a built-in type, its `kind` (for example `"call"`). For a type
  the user added, `"type:"` followed by a random UUID. The id never holds
  the name, so a renamed type's old name is not kept anywhere.
- `name`: the name shown, required, not empty, at most 40 characters. For a
  built-in type the user has not renamed (only hidden, say) it is the type's
  English name (`"Call"`, `"Met up"`, `"Message"`, `"Caught up"`, `"Note"`)
  whatever language the app is in; the app shows that in its own language.
- `counts`: `true` if an entry of this type counts as contact for catch-up
  reminders. For a built-in type it is ignored: those keep their usual
  answer.
- `hidden`: optional, `true` when the type is not offered when logging.
  Types are hidden rather than deleted, so entries that use one keep its
  name and its `counts`.
- `createdAt`: when the record was made, as an ISO 8601 time in UTC. Added
  types are listed in this order.

## Dismissed checks

Check details lists people with no birthday, no email, no phone number, no
home address or no link to anyone else. When the user says one of those does not apply to
someone (a grandparent who does not use email), it is kept as one record:

```
{
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11|email",
  "personId": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "check": "email"
}
```

- `personId`: the `id` of the person.
- `check`: which check, one of `"birthday"`, `"email"`, `"phone"`,
  `"address"` or `"links"`. A check this version does not know is kept and ignored.
- `id`: the `personId` and the `check` joined by `|`, so the same choice
  made on two devices is one record.

Undoing the choice deletes the record, which writes a tombstone. Merging two
people under Find duplicates moves the other person's records to the person
kept.

## Planned meet-ups

A meet-up the user plans to have with one or more people:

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

- `date`: the day, as `YYYY-MM-DD`.
- `time`: optional, the local time as `HH:MM`.
- `personIds`: the `id` of each person in the plan, at least one.
- `place`, `note`: optional text.
- `invites`: optional, the guest list, recorded by hand: each person's
  status by their `id`, one of `"invited"` (asked, no reply yet),
  `"coming"`, `"maybe"` or `"declined"` (can't come). Someone with no entry
  has not been asked yet. Only people in `personIds` appear. A plan without
  it, or where nobody has a status, is a plain plan. A status this version
  does not know, from a later one, is kept and read as none. Versions from
  before guest lists ignore the field.
- `createdAt`: when it was added, as an ISO 8601 time in UTC.
- `loggedAt`: optional. Set when the user said it happened, which logged a
  Met up note (kind `"met"`) on `date` for each person who came: everyone on
  a plain plan, and with a guest list those marked `"coming"`, plus those
  marked `"maybe"` if the user said they came too. A plan without it is
  still to come, or not yet asked about.

Deleting a person takes them out of every plan, and their entry out of its
`invites`, and deletes a plan left with nobody. A plan the user said did not
happen is deleted. Merging two people under Find duplicates puts the person
kept in the other person's plans, with the other person's status if the
person kept has none there.

## Reminders to arrange a meet-up, and general reminders

A reminder, from Remind me to arrange, to get in touch with one or more people
on a day to fix a meet-up whose date is not known yet, or, with `purpose`
`"general"`, a one-off reminder from Remind me to do something about them on a
day (Wish her merry Christmas):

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

- `personIds`: the `id` of each person in it, at least one.
- `remindOn`: the day of the reminder, as `YYYY-MM-DD`. Snooze a week moves it.
- `note`: optional text on a reminder to arrange; on a general one, what to do
  (required, and what it is titled with).
- `purpose`: `"general"` for a general reminder. Missing means a reminder to
  arrange, as in files written before general reminders existed; the app
  writes it only for a general one. Any other text is kept and read as a
  reminder to arrange, so a version that does not know general reminders
  shows one as a reminder to arrange (with its note) rather than losing it.
- `createdAt`: when it was added, as an ISO 8601 time in UTC.

A reminder to arrange holds its people's catch-up reminders until the day
after it; a general reminder does not. Done, and Plan the meet-up (which saves a plan in its place), delete it.
Deleting a person takes them out of every one, and deletes one left with
nobody; merging two people under Find duplicates puts the person kept in the
other person's.

## Tombstones

A tombstone records that a record was deleted, so that merging the file into
another device deletes it there too.

```
{
  "table": "people",
  "id": "0b9f6c1e-4f5e-4c58-9d0e-2f1f5d1c7a11",
  "deletedAt": "2026-12-18T09:30:00.000Z"
}
```

- `table`: the array the record was in: `"people"`, `"dates"`, `"notes"`,
  `"recs"`, `"facts"`, `"links"`, `"photos"`, `"tags"`, `"personTags"`,
  `"contactTypes"`, `"checkDismissals"`, `"plans"` or `"arrangeReminders"`.
- `id`: the `id` the record had.
- `deletedAt`: when it was deleted, as an ISO 8601 time in UTC.

Deleting a person writes a tombstone for the person and one for each of
their dates, notes, recommendations, pinned facts, links, photo, `personTags`
and `checkDismissals` records, and takes them out of their plans and
reminders to arrange (one left with nobody is deleted, with a tombstone). Removing a photo writes a tombstone for it. Tombstones
older than 365 days are left out of the file and forgotten by the device.

## What import checks

FriendButlr checks the whole file before it writes anything, and a file that
fails is rejected whole.

- `app` is `"friendbutlr"`, and `version` is `1`.
- `people`, `dates`, `notes` and `recs` are arrays of objects.
- Every person has a non-empty `id`, `name` and `createdAt`, and a known `group`.
- Every date has a non-empty `id`, `personId` and `label`, and whole-number
  `month` and `day`.
- Every note has a non-empty `id` and `personId`, a known `kind`, a `text`
  that is a string, a `withIds` that, if present, is an array of non-empty
  strings, and a `date` that is a real calendar day as
  `YYYY-MM-DD`. A full ISO 8601 time is accepted and read as the day it
  starts with (`2024-05-01T09:00:00Z` is `2024-05-01`); anything else, such
  as an empty string or 30 February, fails the file.
- Every recommendation has a non-empty `id`, `personId` and `title`, and a
  `done` that is `true` or `false`.
- `facts` and `links`, when present, are arrays of objects.
- Every pinned fact has a non-empty `id`, `personId`, `label` and
  `createdAt`, and a `text` that is a string.
- Every link has a non-empty `id`, `fromId`, `toId`, `kind` and `createdAt`,
  and a `fromId` that differs from its `toId`. A link whose `kind` is not one
  listed under Links is skipped, and the rest of the file is imported.
- `photos`, when present, is an array of objects. Every photo has a non-empty
  `id`, a `personId` equal to it, and a `data` that is a base64 data URL of
  one of the image types above, holding at most 100 KB of picture. A web
  address is refused: FriendButlr never fetches a picture.
- `tags` and `personTags`, when present, are arrays of objects. Every tag has
  a non-empty `id` and `name` (after commas and semicolons become spaces)
  and, if it has a `mergedInto`, a non-empty one; every `personTags` record
  a non-empty `id`, `personId` and `tagId`.
- `contactTypes`, when present, is an array of objects, each with a
  non-empty `id` and `name` and a `counts` that is `true` or `false`.
- `checkDismissals`, when present, is an array of objects, each with a
  non-empty `id`, `personId` and `check`.
- `plans`, when present, is an array of objects, each with a non-empty `id`
  and `createdAt`, a `date` that is a real calendar day as `YYYY-MM-DD`, a
  `personIds` that is a non-empty array of non-empty strings, a `time` that,
  if present, is `HH:MM`, a `place` and `note` that, if present, are strings,
  a non-empty `loggedAt` if present, and an `invites` that, if present, is
  an object whose values are strings.
- `arrangeReminders`, when present, is an array of objects, each with a
  non-empty `id` and `createdAt`, a `remindOn` that is a real calendar day as
  `YYYY-MM-DD`, a `personIds` that is a non-empty array of non-empty strings,
  a `note` that, if present, is a string, and a `purpose` that, if present, is
  a string; when it is `"general"`, `note` must be there and not blank.

- `tombstones`, when present, is an array of objects, each with a non-empty
  `table` and `id`.

An `updatedAt` or `deletedAt` that is not an ISO 8601 time does not fail the
file: the record counts as oldest, and the tombstone is ignored. One that is
later than the importing device's clock is read as the present time.

Import does not check that `month` and `day` are in range, that a `personId`,
`fromId` or `toId` matches a person in the file, or that optional fields have the right type.
Extra fields are kept as they are.

## How import merges

Import backup, and Phone and computer, merge the file into the device so
that both can have been edited since they last met. For each record:

- The copy with the later `updatedAt` is kept, whole. Fields are not merged
  one by one. On an exact tie the file's copy is kept.
- A record only one side has is kept.
- A tombstone deletes the record unless the record's `updatedAt` is later
  than the tombstone's `deletedAt`. In that case the record stays and the
  tombstone is dropped. Tombstones are kept after a merge, so an older file
  that still holds the record does not bring it back.
- A person who stays in that way also keeps the dates, notes,
  recommendations, pinned facts, links and photo deleted at the same time.
- A record that points at a person who has been deleted (by `personId`,
  `fromId` or `toId`) is deleted with them. A plan or a reminder to arrange
  is the exception: a deleted person is taken out of its `personIds`, and it
  is deleted only when nobody is left in it.
- Two people have at most one link. If each side has a link for the same two
  people under a different `id`, the one with the later `updatedAt` is kept,
  or the one whose `id` sorts first on a tie, and the other is deleted.
- Two shown tags with the same name (ignoring case and extra spaces) are one
  tag. Each side can make the same tag before they first merge, and a rename
  can land on a name the other side uses. The tag whose `id` sorts first is
  kept, and the other gets a `mergedInto` naming it, dated one millisecond
  after its own `updatedAt`.
- A `personTags` record on a tag with a `mergedInto` is moved to the tag at
  the end of that chain: deleted, and replaced by one for the same person
  and that tag. If two tags each name the other, the one whose `id` sorts
  first loses its `mergedInto`.
- A `personTags` record whose tag has been deleted is deleted with it, as a
  note goes with its person.
- Contact types follow the same rules, and then types with the same `name`
  (ignoring case and spacing) become one. A type the user added with the
  name of a built-in type folds into the built-in one; otherwise the added
  type whose `id` sorts first is kept and the others are deleted. Notes of a
  deleted type get the kept type's `id` as their `kind`. The kept type is
  shown if any of those folded into it was.

"Later" is by each device's own clock, so a device whose clock is wrong can
win or lose a conflict it should not.

## How restore differs

Restore from backup is for getting back something deleted by mistake, or
for a new or reset device. It ignores the file's `tombstones`, and a record
in the file that was deleted on the device since comes back with its
`updatedAt` set to the time of the restore, so that the next merge carries it
to the other device. Records still on the device are merged as above, and
nothing added since the backup is removed.

## Password-protected backups

With a backup password set, both the backups you export and the automatic
ones are written as an envelope: a JSON file that holds the ordinary backup
above, encrypted.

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

- `format`: always `"friendbutlr-encrypted-backup"`. A file with this value is
  an envelope, not a backup, and `version` is the envelope's own version,
  the number `1`, separate from the backup's.
- `kdf`: how the key is made from the password. `name` is `"PBKDF2"`, `hash`
  is `"SHA-256"`, `iterations` is the number of rounds (600000 as written,
  and a reader should use the file's value) and `salt` is 16 random bytes in
  base64. The password is taken as UTF-8 after Unicode NFKC normalisation,
  and the key is 256 bits.
- `cipher`: `name` is `"AES-GCM"` and `iv` is 12 random bytes in base64,
  new for every file.
- `data`: the encrypted backup in base64. It is the AES-256-GCM ciphertext
  with the 16-byte authentication tag appended, which is what WebCrypto
  returns. There is no additional authenticated data. Decrypted, it is the
  UTF-8 text of an ordinary backup, exactly as described on this page.
- Base64 is the standard alphabet with padding (RFC 4648, section 4).

The salt is made when the password is set and reused for every file written
under that password. The password itself is never stored; the device keeps
the derived key so that automatic backups can be encrypted without asking.

Because the tag authenticates the data, a wrong password and a file that has
been changed fail in the same way, and nothing is imported. FriendButlr refuses an
envelope with another `version`, `kdf.name`, `kdf.hash` or `cipher.name`, an
`iv` that is not 12 bytes, or `iterations` above 10,000,000.

Any PBKDF2 and AES-GCM implementation can open one.

## Encrypted sync files

With Encrypt the sync file on (Settings, Phone and computer), the sync file
`friendbutlr-sync.json`, and any copy of it a device writes or sends, is the
same envelope as a password-protected backup, made with the sync file's own
password rather than the backup password. It opens with Import backup and that
password like any protected backup, and decrypted it is an ordinary sync file.

What differs is the salt. Every device that syncs keeps the same key: the
first device to encrypt makes the salt, and a device that finds a file whose
`kdf.salt` and `kdf.iterations` it has no key for asks for the password once,
makes the key with that file's salt, and keeps it, writing every later file
with it. So the devices end up sharing one salt, and each opens the other's
file without asking. Changing the password makes a new salt; each other device
then asks for the new password once.

A reader must not write over `friendbutlr-sync.json` unless it has opened and
merged it first. FriendButlr writes nothing while the file is encrypted with a
password it does not have or was given wrongly, so a device without the
password leaves the file exactly as it is.

A device that encrypts does not merge an unencrypted sync file, or an
unencrypted `friendbutlr-sync-*.json` copy, on its own: anyone who can write
to the folder could have put it there, without needing the password. It asks
first (Merge it, or Leave it). Merge it merges the file and writes the sync
file encrypted again; Leave it merges nothing from those files, does not
remove them, and does not write over an unencrypted `friendbutlr-sync.json`.
Turning encryption off therefore means turning it off on each device.

The MCP server (`mcp/`), given the password, writes its
`friendbutlr-sync-ai-*.json` files as envelopes with the sync file's salt, so
the app opens them with the key it keeps.

## Planned changes

One piece of work in progress will extend this format. It will add its own
section to this page when it lands.

- An optional password on the backup file (issue 3).
