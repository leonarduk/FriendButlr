---
title: Setting up an AI assistant
permalink: /mcp/
description: "How to let an AI assistant such as Claude Desktop read your FriendButlr notebook through its sync folder: download, setup and what it can and can't do."
---

# Setting up an AI assistant

FriendButlr has an optional helper, its **MCP server**, that lets an AI
assistant such as Claude Desktop or Claude Code read your notebook and, if you
let it, add and change things. MCP is the Model Context Protocol, the way these
assistants talk to tools on your computer. This page shows how to set it up
without building anything yourself.

You don't need this to use FriendButlr. Skip it unless you want to ask an
assistant things like "who haven't I seen in a while?" or "log that I had lunch
with Sam and Priya today".

## How it works

FriendButlr keeps your notebook on each of your devices. The server doesn't
reach into the app: it works on your **sync folder**, the folder you chose in
the app under Settings, "Phone and computer". So:

1. In the app, sync with the folder first, so it holds your latest notebook.
2. The assistant reads the folder through the server.
3. Any change the assistant makes is written as a new file in the folder. It
   reaches the app the next time you sync with the folder (Sync with folder, in
   the Windows app or a desktop browser), and your phone after that, as usual.

The server runs on your computer, only while your assistant is open. It sends
nothing anywhere itself. Read [Privacy](#privacy) before you start: what the
assistant reads is sent to the company that runs the assistant.

## What you need

- A computer (Windows, macOS or Linux) with your sync folder on it, for example
  in OneDrive, Google Drive, Dropbox or iCloud Drive.
- An assistant that speaks MCP, such as Claude Desktop or Claude Code.
- **Node.js 20 or later**, which runs the server. Nothing else needs installing.
- The server file, `FriendButlr-<version>-mcp.mjs`.

## Step 1: Install Node.js

Download the "LTS" version from [nodejs.org](https://nodejs.org) and install it
with the default options. To check it worked, open a terminal (on Windows,
Command Prompt or PowerShell; on a Mac, Terminal) and type:

```
node --version
```

It should print `v20` or a higher number. If it says the command isn't found,
restart the computer and try again.

## Step 2: Download the server

The server is a single file named `FriendButlr-<version>-mcp.mjs`, such as
`FriendButlr-0.2.2-mcp.mjs`. Download it from the **Assets** list of the
[latest FriendButlr release](https://github.com/leonarduk/FriendButlr/releases/latest)
(all versions are on the
[releases page](https://github.com/leonarduk/FriendButlr/releases)). It is
free, and the whole server, with everything it needs inside. It does nothing on its own: it reads
the sync folder of the FriendButlr app, which you get from the app stores.

Save it somewhere it can stay, under any name. This guide uses:

- Windows: `C:\Tools\friendbutlr-mcp.mjs`
- macOS: `/Users/you/Tools/friendbutlr-mcp.mjs`
- Linux: `/home/you/tools/friendbutlr-mcp.mjs`

Next to it is `FriendButlr-<version>-mcp.mjs.sha256`, if you'd like to check
the file wasn't changed on the way.

When a new release comes out, download the new file and save it over the old
one; nothing else changes.

## Step 3: Find your sync folder's path

You need the full path of the folder the app syncs with, such as:

- Windows: `C:\Users\you\OneDrive\FriendButlr`
- macOS: `/Users/you/Library/CloudStorage/OneDrive-Personal/FriendButlr`
- Linux: `/home/you/Dropbox/FriendButlr`

It is the folder that holds `friendbutlr-sync.json`.

## Step 4: Connect Claude Desktop

In Claude Desktop, open "Settings", then "Developer", then "Edit Config". These
are the names in Claude's English interface; if you use Claude in another
language, the same items are there under their translated names. This opens
the folder holding `claude_desktop_config.json`. Open that file in a text
editor. It is usually here:

- Windows: `%APPDATA%\Claude\claude_desktop_config.json`
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Linux: `~/.config/Claude/claude_desktop_config.json`

Put this in it, with your own paths. If the file already has an `mcpServers`
section, add the `friendbutlr` entry inside it rather than adding a second
section.

**Windows** (every `\` in a path is written twice):

```json
{
  "mcpServers": {
    "friendbutlr": {
      "command": "node",
      "args": [
        "C:\\Tools\\friendbutlr-mcp.mjs",
        "--sync-dir", "C:\\Users\\you\\OneDrive\\FriendButlr",
        "--read-only"
      ]
    }
  }
}
```

**macOS**:

```json
{
  "mcpServers": {
    "friendbutlr": {
      "command": "node",
      "args": [
        "/Users/you/Tools/friendbutlr-mcp.mjs",
        "--sync-dir", "/Users/you/Library/CloudStorage/OneDrive-Personal/FriendButlr",
        "--read-only"
      ]
    }
  }
}
```

**Linux**:

```json
{
  "mcpServers": {
    "friendbutlr": {
      "command": "node",
      "args": [
        "/home/you/tools/friendbutlr-mcp.mjs",
        "--sync-dir", "/home/you/Dropbox/FriendButlr",
        "--read-only"
      ]
    }
  }
}
```

Save the file, then quit Claude Desktop completely and open it again. Ask it
"Who is due a catch-up in FriendButlr?" to check it works.

`--read-only` lets the assistant read but not change anything. Start with it.
When you are happy to let it make changes, take out the `"--read-only"` line
(and the comma before it), and restart Claude Desktop.

If Claude Desktop says it can't start the server or can't find `node`, put
Node's full path as `"command"` instead, such as
`"C:\\Program Files\\nodejs\\node.exe"` on Windows or `"/usr/local/bin/node"`
on a Mac. In a terminal, `where node` (Windows) or `which node` (macOS, Linux)
prints it.

## Other assistants

**Claude Code**: run this once, with your own paths:

```
claude mcp add friendbutlr -- node /path/to/friendbutlr-mcp.mjs --sync-dir /path/to/sync-folder --read-only
```

**Other MCP clients** (Cursor, VS Code, Zed and so on) ask for the same things
in their own settings: a "stdio" server whose command is `node` and whose
arguments are the file, `--sync-dir`, your sync folder and, if you want,
`--read-only`.

## If the sync file is encrypted

If you turned on "Encrypt the sync file" in the app (Settings, "Phone and
computer"), the server needs that password to read the folder. Give it as the
environment variable `FRIENDBUTLR_SYNC_PASSWORD`. In Claude Desktop, add an
`env` section next to `args`:

```json
{
  "mcpServers": {
    "friendbutlr": {
      "command": "node",
      "args": ["C:\\Tools\\friendbutlr-mcp.mjs", "--sync-dir", "C:\\Users\\you\\OneDrive\\FriendButlr"],
      "env": { "FRIENDBUTLR_SYNC_PASSWORD": "your sync file password" }
    }
  }
}
```

The changes the server writes are then encrypted with the same password, so
the app merges them without asking. Without the password the server reads
nothing and says why.

The password sits in that file as plain text, so anyone who can open your
account's files can read it. Keep the file to yourself.

## Settings

| Setting | Command-line form | What it does |
| --- | --- | --- |
| `FRIENDBUTLR_SYNC_DIR` | `--sync-dir <folder>` | The sync folder. One of the two is needed. |
| `FRIENDBUTLR_READ_ONLY=1` | `--read-only` | Offers the reading tools only. |
| `FRIENDBUTLR_SYNC_PASSWORD` | (none) | The sync file's password, when the app encrypts it. |

`FRIENDBUTLR_BACKUP_PASSWORD`, the name used before, still works for now, but
the server prints a note asking you to rename it to `FRIENDBUTLR_SYNC_PASSWORD`.

## What the assistant can do

**Read** (always):

- find people by name, tag, group, closeness, or words in their notes, About,
  address, pinned facts and recommendations;
- show everything about one person: details, dates, pinned facts,
  recommendations, links, plans, reminders and recent notes, including who
  else was there for an entry logged with others;
- list who is due a catch-up, by the app's own rules (pauses, snoozes and
  planned meet-ups count);
- list what's coming up: birthdays and other dates, plans, reminders and
  catch-ups.

**Change** (only without `--read-only`):

- add, change and delete people, and change many people at once (closeness,
  catch-up interval, group, tags, pausing);
- log contact, on its own or with others who were there, as the app's "With
  others" does: each person gets their own entry, and people not linked yet
  are linked as knowing each other unless you say not to;
- add notes and dates; add and remove links between people;
- add and change planned meet-ups, and mark one as happened;
- add and change reminders to arrange a meet-up, and general reminders.

**Prompts** (offered with `--read-only` too, if your assistant lists MCP prompts):

- `prepare_for_meeting` (who): their pinned facts, recent notes and things to ask;
- `weekly_catch_up_plan`: who to contact this week, from who is due and what is coming up;
- `log_a_call` (who, what was said): after you confirm, logs the call and a note. This
  needs the changing tools, so it does nothing with `--read-only`;
- `draft_message` (who, occasion): a short draft from what is recorded about them. The
  assistant can't send anything.

Every change can be tried first as a dry run, which says what would change and
writes nothing. Deleting a person, and changing many people at once, also need
the assistant to confirm.

**How the assistant is told about each tool.** Every tool carries a title and
the standard MCP hints, so a client such as Claude can decide when to ask you
first: the reading tools are marked read-only; the changing tools are not. Deleting a
person, removing a link and changing many people at once are marked destructive;
adding things and editing one person are not. None of them reach beyond your
sync folder (the open-world hint is off).

## What it can't do

- It can't see or change anything that isn't in the sync folder, such as the
  app's settings, and it can't send you notifications.
- It never changes `friendbutlr-sync.json` itself. Its changes wait as their own
  files, `friendbutlr-sync-ai-<time>-<random>.json`, until the app next syncs.
- Changes don't show in the app straight away, only after you next sync with the
  folder. The assistant sees its own changes at once.
- It works on whole records, as the app does: when it changes a person, the
  most recent change to that person wins when the app merges. So **sync your
  devices with the folder before a session with the assistant, and again
  after it**, or an edit made on a device that hasn't synced yet can be
  overwritten.
- It writes nothing while the sync file can't be read, for example while it is
  still arriving from another device.

## Privacy

FriendButlr itself still sends nothing anywhere, and neither does the server:
it only reads and writes files in your sync folder, on your computer.

But **whatever the assistant reads through the server is sent to the company
that runs the assistant**: names, notes, dates and everything else about the
people it looks up. That company's terms apply to it, not FriendButlr's. See
the [privacy policy](../privacy/) for everything else FriendButlr does and
doesn't do with your data.

- Use `--read-only` unless you want the assistant to make changes.
- To stop, remove the `friendbutlr` entry from your assistant's settings and
  restart it. You can delete the server file too. Nothing else is left behind.
