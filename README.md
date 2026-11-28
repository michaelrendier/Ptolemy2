# Ptolemy2 — historic archive

> **This is historic work. It is not intended to be run.** Ptolemy2 is the skeleton that **Ptolemy 3** started from:
> the last version of Ptolemy before Cody began building with Claude. It is kept as the record of where the design came
> from: the module names, the database, the interface ideas. Expect Python 2 and Python 3 code side by side, absolute paths
> from older machines (`/home/rendier/Ptolemy/…`, `/home/rendier/JARVIS/…`; JARVIS was an earlier name of the project),
> and services that no longer exist.

**Author:** Cody Michael Allison (Michael Rendier, [@michaelrendier](https://github.com/michaelrendier)). Licence: see `LICENSE`.

## What is here
Entry point `Ptolemy2.py` (a PyQt5 desktop shell). The top-level modules carry the Library-of-Alexandria names used ever since:

| module | what the archived code does |
|---|---|
| `Pharos/` | the interface: main window, menu, dialogs, system tray, `Philadelphos` command input |
| `Callimachus/` | the database layer (MySQL `PTOLdb`, test database `TESTdb`) and its control panel |
| `Mouseion/` | the Library (`Library.py`: books shown with page flipping in a QtWebView), WikiGroup, and the web sites: TheWanderingGod (TWG, Flask), Django and CherryPy experiments |
| `Phaleron/` | tools: APISniff / CodeBrowser, ImageReader (EAST text detection), TreasureHunt, Notepad, webkit2png |
| `Archimedes/` | neural-network experiments |
| `Kryptos/` | cipher tools (TheCodeBook) with word-list dictionaries |
| `Anaximander/`, `Alexandria/`, `Tesla/` (PtolDroid, Android), `Jupyter/`, `working/`, `installation/` | navigation, notebooks, the Android side, work in progress, installers |
| `include/` | the display layer the programs load: the flipbook skeleton (`skeletonindex.html`, `skeletoncss.css`), pdf.js, CKEditor, gauge and keyboard widgets |

## What was changed or left out for the archive (2026-11-28)
- **Credentials removed.** Every password, database password, Django `SECRET_KEY` and API key in the code was emptied; each spot is
  marked inline `[credential removed 2026-11-28 for the historic archive: …]`.
- **Kept because the code uses it.** Anything a script touches is in the repository: a scan of every code file (paths,
  `src`/`href`, imports) decided what the programs load, and the media the database points to were traced the same way.
- **Left out (stays on the author's disk), listed in `.gitignore` with the reason for each:**
  - other people's software copied in to build from (`technical/sourcebuilds`, `technical/examples`), build output and caches;
  - trained models and datasets that are re-downloadable (Mask-RCNN, Gutenberg);
  - **copyright**: turn.js 4 (the page-flip engine, turnjs.com licence), books and documents by other authors (every PDF, and the
    flipbook books except the public-domain ones: *Paradise Lost*, the Apollo 11 source code, two US patents), saved copies of
    Wikipedia and news pages and their images, and the database **data** dumps (they hold scraped articles; the schema
    `TESTdb-struct.sql` is kept);
  - **personal data**: the website database dumps (they hold site users' e-mail addresses and password hashes) and uploads.
- So the Library opens without its page-flip engine and most of its books, and the database is empty: as intended for an archive
  that documents the skeleton rather than runs it.
