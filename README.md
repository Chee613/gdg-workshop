# GDG Workshops

Slides and materials from workshops run with GDG on Campus Universiti Malaya. Each workshop lives in its own folder, and every folder is published to GitHub Pages at its own address.

**All slides:** https://chee613.github.io/gdg-workshop/

| Workshop | Folder | Slides |
| --- | --- | --- |
| Beyond the Prompt: Build Your AI Agent Workshop (Dec 2026) | [`beyond-the-prompt/`](beyond-the-prompt/) | [/beyond-the-prompt/](https://chee613.github.io/gdg-workshop/beyond-the-prompt/) |
| Let Him Cook: From Chatbot to AI Agent Workshop (Nov 2026) | [`let-him-cook/`](let-him-cook/) | [/let-him-cook/](https://chee613.github.io/gdg-workshop/let-him-cook/) |
| ReZero Series: Hackathon Masterclass & Project Sharing (Oct 2026) | [`rezero-hackathon-masterclass/`](rezero-hackathon-masterclass/) | [/rezero-hackathon-masterclass/](https://chee613.github.io/gdg-workshop/rezero-hackathon-masterclass/) |
| Gesture Lamp & AI Hardware (Sep 2026) | [`agentic-hardware/`](agentic-hardware/) | [/agentic-hardware/](https://chee613.github.io/gdg-workshop/agentic-hardware/) |

## Folder layout

```
index.html            landing page with a card for each workshop
beyond-the-prompt/    copy of let-him-cook for the December run, with Raka's video and harness icons
let-him-cook/         decks, role-play cards, setup guides, UM Spec bot, downloads, venue plan
rezero-hackathon-masterclass/  slides, live idea-challenge server, build scripts
agentic-hardware/     gesture-lamp demo, slides, wiring, guides
.github/workflows/    publishes the slides to GitHub Pages
```

Each workshop folder keeps its own `index.html` (the page its address opens), an `assets/` folder and a `README.md`. See [`beyond-the-prompt/README.md`](beyond-the-prompt/README.md), [`let-him-cook/README.md`](let-him-cook/README.md), [`rezero-hackathon-masterclass/README.md`](rezero-hackathon-masterclass/README.md) and [`agentic-hardware/README.md`](agentic-hardware/README.md).

## Add a new workshop

1. Create a folder with a short, lowercase, hyphenated name, for example `cloud-run/`. The name becomes the address: `/cloud-run/`.
2. Put the main deck in it as `index.html`, with images and videos under `cloud-run/assets/`. Use relative paths such as `assets/cover.png`, never paths starting with `/`.
3. Add a card to the root `index.html` and a row to the table above.
4. Add the folder to the **Assemble site** step in `.github/workflows/pages.yml`.

## Publishing

Every push to `main` runs the Pages workflow, which publishes only the landing page and the workshop slides. Build tools, server code and the venue plan are left out. The old `/agentic-ai/` and `/hackathon/` addresses redirect to the renamed folders.

The Hackathon live board and submission form need a running server, so they stay on Railway. GitHub Pages serves static files only. See [`rezero-hackathon-masterclass/RAILWAY.md`](rezero-hackathon-masterclass/RAILWAY.md).

## Preview locally

From the repository root:

```powershell
python -m http.server 8000
```

Then open http://localhost:8000/. A local server is needed because the decks load videos and modules that browsers block when opened straight from a file.
