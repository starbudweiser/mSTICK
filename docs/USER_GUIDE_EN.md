# mSTICK user guide

Version 1.1.5. [Version française](GUIDE_UTILISATEUR.md)

mSTICK puts notes on your Mac desktop. They are encrypted on disk, they stack, and you can call them up from the keyboard. It needs macOS 14 or later on an Apple Silicon Mac.

## Install

Download `mSTICK.zip` from the repository's Releases page, unzip it and drag `mSTICK.app` into Applications. The app lives in the menu bar, with no Dock icon. Its menu offers New note, Fan, Peek, Library, Hide all notes, Settings, Check for updates, About and Quit.

## Write a note

- ⌥⌘N creates a note from any app.
- A new note opens ready for typing. A note with text opens as a preview: click it, or the pencil, to edit. The eye goes back to the preview.
- Drag the title bar to move the note, drag its edges to resize it, double-click the title to rename it.
- The close button closes the window and keeps the note. A note left empty is deleted.

![A shopping note](img/note-en.png)

While editing, the “Aa” button (on hover) opens the formatting toolbar. The text stays plain Markdown: headings, bold, italic, underline, strikethrough, code, quotes, lists, checkboxes, links and tables. A click ticks a checkbox or opens a link (⌥-click to put the cursor in the link). Return continues a list.

![Editing with the formatting toolbar](img/edition-en.png)

## “/” commands

Type “/” at the start of a line or after a space, then confirm with Return or Tab. The commands are checklist, bullets, numbers, heading, quote, table, divider, code, date, time, link, reminder, float, glue, desktops, color, archive, delete, close, new, library and settings.

## Note options

The “⋯” button sets the color and font, floats the note above other windows, glues it to the desktop, shows it on all desktops, archives it or deletes it (with 10 seconds to undo).

## Stacks

Drop the title bar of one note onto another: they stack and move together. Click a bar to open that note. The “⋯” menu colors the stack as a spectrum, with unique colors or with one color, and lets you remove a note, unstack or close the stack. Auto Stack can be turned off in Settings.

![A stack of three notes](img/pile-en.png)

## Fan and Peek

**Fan** (⌥F) spreads your active notes like cards. Flip with the arrows or the trackpad, open with Return or a click, close with Esc. Typing creates a note.

**Peek** (⌥`, shown as ⌥< on a French keyboard) brings the last note above everything. Press again to put it away.

![The Fan](img/fan-en.png)

## Smart Calc

```
price = $129
discount = 27%
sale price = price - discount
```

The result (`$94.17`) appears to the right of the line while you edit, and your text is not changed. `567+45 =` followed by Return writes the result into the note. It reads + − * / (or × ÷ x), parentheses, percentages and the $ £ € symbols.

![Smart Calc](img/calc-en.png)

## Reminders

At the start of a line, write `remind me tomorrow at 8pm to pick up lunch`, then press Return. The line becomes “🔔 tomorrow · 8:00 PM · pick up lunch”.

- Times: `at 8pm`, `at 8:15`. A time that has passed means the next day.
- Delays: `in 10 min`, `in 2 hours`, `in 3 days`.
- Days: `today`, `tomorrow`, `Friday`. With no time, 9 am.
- French (`rappelle-moi`), Spanish (`recuérdame`) and Italian (`ricordami`) work too.

When it is due, a sound plays, the note opens and 🔔 becomes ✅. mSTICK must be running. Deleting the line cancels the reminder.

## Library

Press ⌥⌘L, or open mSTICK again from Finder. You can search titles and text and filter by All, Active or Archived. ⌘-click and ⇧-click select several notes, and a double-click opens one.

![The library](img/bibliotheque-en.png)

**Export** offers Markdown, plain text, a single file or a `.stickies` archive. With nothing selected, every listed note is exported. **Import** reads a `.stickies` archive back. **Delete** asks for confirmation, then gives you 10 seconds to undo.

## Data, sync and privacy

Notes are encrypted with AES-GCM in `~/Library/Application Support/mSTICK`, with a key kept in this Mac's Keychain. There is no account, no server and no telemetry.

The Data tab has two options:

- sync between Macs through a folder (iCloud Drive by default), one `.hmnote` file per note, newest version wins;
- a `.md` copy of each note in a folder, for example an Obsidian vault. Only files created by mSTICK are changed.

Sync files, Markdown copies and exports are not encrypted.

![The Data tab](img/donnees-en.png)

## Settings

Dark, light or automatic theme; note font and size; custom colors; highly legible font; text up to 150% and interface from 90 to 150% (⌥+, ⌥−, ⌥0 outside text); 8 close button styles, left or right; Auto Stack, Smart Calc, “/” commands and reminders; show over full-screen apps; menu bar icon; start at login. The Updates tab controls the daily check on GitHub. With the box ticked, a new version installs by itself when mSTICK is not in the foreground, and the app relaunches without taking focus; if you are using it, the version is offered in a window.

![Settings](img/reglages-en.png)

## Shortcuts

| Anywhere | Action |
| --- | --- |
| ⌥⌘N | New note |
| ⌥F | Fan |
| ⌥` | Peek |
| ⌥⌘L | Library |
| ⌃⌥⌘H | Hide or show all notes |

| In a note | Action |
| --- | --- |
| Esc (while editing) | Close |
| ⌘W | Close |
| ⌘N | New note |
| ⌘], ⌘[ (⌘$, ⌘^ on a French keyboard) | Next, previous active note (opened if needed) |
| ⌘B, ⌘I, ⌘U | Bold, italic, underline |
| ⌘F | Find in the note |
| ⌘. | Next color |
| ⌘, | Settings |
| ⇧⌘⌫ | Delete |

Global shortcuts can be changed in the Keyboard tab and need no Accessibility permission.

![The Keyboard tab](img/clavier-en.png)

## Limits

No images inside notes, no recurring reminders, no folders, no Touch ID lock.

## License

MIT License, © 2026 Starbudweiser. Provided as is, without warranty. mSTICK is part of the DESKTOP MAC TOOLKIT and is inspired by Hold My Notes, with no affiliation to its authors.
