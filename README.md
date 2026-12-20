# FriendButlr

Public website for FriendButlr, served with GitHub Pages:
<https://leonarduk.github.io/FriendButlr/>

## Download the MCP server

The FriendButlr MCP server lets an AI assistant such as Claude Desktop read
(and, if you allow it, update) your FriendButlr notebook through its sync
folder. It is free.

- **Download:** `FriendButlr-<version>-mcp.mjs` from the Assets of the
  [latest release](https://github.com/leonarduk/FriendButlr/releases/latest),
  with its `.sha256` checksum.
- **Set it up:** [AI assistant guide](https://leonarduk.github.io/FriendButlr/mcp/).

The app itself comes from Google Play and the Microsoft Store; it is not
downloaded from here.

## This repository

- `privacy.md` is published from `docs/privacy-policy.md` in FriendButlr-DEV, the app's (private)
  source repository, with links adjusted for this site.
- `backup-format.md` is published from `docs/backup-format.md` there.
- `assets/icons/` holds the favicon, Apple touch icon and link preview image. They are made from
  the app's icon (`icon-512.png`, copied from `public/icon-512.png` there) by
  `python3 tools/make-images.py`.

`privacy.md` and `backup-format.md` are generated in the source repository and
arrive here as a pull request from a `sync-docs` branch. Don't edit them here:
change them in the source repository, and the next sync brings the change
across.
