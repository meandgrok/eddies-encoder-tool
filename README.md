![EDDY'S ENCODER](header.png)

# EDDY'S ENCODER · Eddy's Encoder

**Early-stage production — runs.**

Eddy's Encoder is a small karaoke-stamp desk that mints **KVEN** codes by hand. A KVEN is a short `LLL-DDD` code (three letters, a dash, three digits), like `MAP-204`. You pull a strange code from the stamp machine, keep it or type your own, and bag it under a label. Each code gets its own paper slip: a YAML face that Eddy keeps in sync, with a body you can write on yourself.

Built by Dani and Grok · ALICE_BOX ([alicebox.io](https://alicebox.io), [dani@alicebox.io](mailto:dani@alicebox.io)), shared as part of [me & grok](https://github.com/meandgrok). Made at the Charlie's Toys desk.

![Eddy's Encoder with the karaoke stamp machine and the index of bagged KVEN cards](screenshot.png)

## What it does

- **PULL** stamps a strange new KVEN code onto the karaoke stamp machine. The letter pool is a small set of letters, so codes stay easy to read aloud.
- **USE** keeps the pulled code, or **OWN** lets you type a code of your own.
- **+ new creature** opens a blank slip. Each slip holds the KVEN, a label, alternate names, log spellings it matches, a type (person, object, event, place, other), notes, and first / last occurred.
- **BAG IT** stores the slip in the bag. The **INDEX** on the right lists every card, with a search box and a count.
- **Tape** links one KVEN to another with a kind of link (`relates_to`, `aka_of`, `from_log_as`, `saw_with`, `not_the_same_as`, or a kind you invent) and an optional note.

## Where your codes live

Everything is plain files in `prod/safe_box/`:

| File | Holds |
| --- | --- |
| `eddie.teehee` | The bag: the karaoke index of KVEN entries (label, alternates, matches) |
| `eddylinks.teehee` | The tape: links between KVEN codes |
| `paper/{KVEN}.md` | One master slip per KVEN: a YAML face that Eddy keeps, plus your own writing below it |
| `paper/index.md`, `paper/_shell.md` | The paper folder's index and shell |
| `eddie_prefs.json` | Small desk preferences |

Two sample slips, `MAP-204` (Treasure Map) and `LAM-317` (Lamp Keeper), are included so the desk is not empty on first run. Delete them whenever you like.

## Requirements

- Python 3.9 or newer (standard library only).
- A web browser for standalone mode.
- Optional: [ROM DECK](https://github.com/meandgrok/rom-deck-surface), which provides the Deck Host window runtime (`shell/deck_host.py`).

## Quick start (standalone, browser)

**Linux / macOS**

```
./run.sh
```

**Windows:** double-click `run-browser.bat`.

**Any system:**

```
python run-standalone.py
```

Then open http://127.0.0.1:43145/ . The server listens on loopback only. Stop it with Ctrl+C. Set `EDDIE_PORT` to use a different port. Nothing is written outside this folder, and no `.mypi/` folder is created.

## Deck Host window (optional)

Put this folder inside ROM DECK's `roms/` folder, or clone ROM DECK next to this folder. Then on Windows double-click `run.bat`, or run:

```
python prod/run-in-deck-host.py
```

The launcher looks for the Deck Host in this order: the `EDDIE_DECK_HOST` environment variable (full path to `deck_host.py`), a parent ROM DECK folder when this ROM sits in its `roms/` folder, then a sibling `rom-deck-surface` folder. If the Deck Host cannot be found, it says so and exits; use the standalone browser mode instead. The window opens at the toy desk size, 800×600.

## Files

| Path | Role |
| --- | --- |
| `run.sh` | Standalone browser launcher (Linux / macOS) |
| `run-browser.bat` | Standalone browser launcher (Windows) |
| `run-standalone.py` | Starts the server and opens it in your browser |
| `run.bat` | Deck Host launcher (Windows) |
| `prod/run-in-deck-host.py` | Finds the Deck Host and opens Eddy's Encoder inside it |
| `prod/run-eddie.bat` | Original Deck Host launcher kept from the source folder |
| `prod/box_sys/` | Local server (`server.py`) and the desk UI (`index.html`, `app.css`, `app.js`) |
| `prod/safe_box/` | Your bags, links, and paper slips |
| `rom.manifest` | Pocket ROM manifest (title, size, `run_script`) |
