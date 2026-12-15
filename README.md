# Override Zone — Codex & Reader

> An interactive codex and online reader for an original novel universe — characters, factions, novels, events, and 48 illustrations — built as a static, dependency-free college project.

[![Live Demo](https://img.shields.io/badge/Live%20Demo-override--codex.vercel.app-blue?style=for-the-badge)](https://override-codex.vercel.app)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Static HTML](https://img.shields.io/badge/Build-No%20Build%20Step-lightgray?style=for-the-badge)](https://github.com/muhammodnader-design/override-codex)

---

## 📖 What is this?

**Override Zone** is an original fictional universe (four novels, 73 characters, 30+ factions, 58 locations, 85 events). This repo is its interactive codex and reader: a single-page web app that lets anyone browse characters, read the full novels online, view/download illustrations, explore deep lore, and chat with AI-powered character personas.

It was built to demonstrate frontend skills for a college evaluation — no framework, no build step, no backend. Just HTML, CSS, vanilla JavaScript, and JSON data generated from the source `.docx` manuscripts.

**Live demo:** https://override-codex.vercel.app  
**Academic report:** [`academic_evaluation.docx`](academic_evaluation.docx)

---

## ✨ Features

| Area | What it does |
|------|--------------|
| **🏠 Home** | Universe overview, live stats (characters, novels, illustrations, factions). |
| **👥 Characters** | 73 characters with portraits, bios, aliases, roles, quotes, and novel appearances. Searchable, filterable by faction, with favorites and prev/next navigation. |
| **📚 Novels** | All 5 novels readable online with progress bar, font-size controls, in-text search with highlighting, bookmarks, and `.docx` download. |
| **🖼️ Gallery** | 48 illustrations in a filterable grid with lightbox and per-image download. |
| **🌍 Lore** | Factions, concepts, locations, timeline/events (grouped & collapsible), power rankings, character relationships, iconic quotes, and dossiers. |
| **💬 Ask the Codex** | AI chat with character personas. Fast Groq replies via a serverless proxy when `GROQ_API_KEY` is configured, with a free fallback otherwise. Pick a character and converse in their voice. |
| **💅 UI/UX** | Dark/light theme, fully responsive, keyboard-friendly, deep links via URL hash (`#/character/niro-hart`), preferences saved in `localStorage`. |

---

## 🛠️ Tech Stack

**Frontend (zero dependencies)**
- HTML5 — semantic, no framework
- CSS3 — custom properties for theming, CSS Grid/Flexbox layout
- Vanilla JavaScript (ES2020) — hash-based router, fetch API, localStorage persistence
- No build step, no bundler, no npm install

**Data pipeline**
- Python 3 + `python-docx` — converts `.docx` manuscripts into structured JSON
- JSON — human-readable, version-controllable data layer

**AI**
- Groq (OpenAI-compatible) via `api/chat.js` serverless proxy — powers "Ask the Codex" when `GROQ_API_KEY` is set; free Pollinations fallback keeps GitHub Pages/local demos working with no key

### Enabling Groq (optional, recommended)

1. Create a key at https://console.groq.com/keys
2. **Vercel:** Project → Settings → Environment Variables → add `GROQ_API_KEY` (Production), then redeploy. The key is read server-side only and never shipped to the browser.
3. **Local:** copy `.env.example` to `.env.local`, fill in the key, and run with `vercel dev` (the Python static server cannot run `/api/chat`, so the free fallback is used there).

The repo never contains a real key — `.env*` is gitignored (except `.env.example`).

**Deployment**
- Any static host: GitHub Pages, Vercel, Netlify
- Currently hosted on Vercel

---

## 🚀 Quick Start

### Run locally
```bash
# Clone the repo
git clone https://github.com/muhammodnader-design/override-codex.git
cd override-codex

# Serve statically (Python 3)
python -m http.server 8000

# Open http://localhost:8000 in your browser
```

> `fetch()` requires HTTP, so use a local server rather than opening `index.html` directly from the file system.

### Deploy to GitHub Pages
1. Push to the `main` branch.
2. Go to **Settings → Pages**.
3. Set **Build and deployment → Branch** to `main` / `(root)`.
4. Your site is live at `https://muhammodnader-design.github.io/override-codex/`.

### Deploy to Vercel (one-click)
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/muhammodnader-design/override-codex)

Or via CLI:
```bash
vercel --prod
```

---

## 📊 Project Structure

```
override-codex/
├── index.html              # App shell, nav, search overlay, footer
├── css/
│   └── style.css           # Theming (CSS variables), layout, components
├── js/
│   └── app.js              # Router, state, renderers, AI chat (~700 lines)
├── api/
│   └── chat.js             # Vercel serverless proxy to Groq (key server-side only)
├── data/
│   ├── characters.json     # 74 characters (bio, quotes, images, aliases)
│   ├── novels.json         # Novel metadata
│   ├── novel_1..5.json     # Full novel paragraph arrays
│   ├── lore.json           # Factions, concepts, locations, events, rankings, quotes
│   └── gallery.json        # 48 illustration paths
├── assets/
│   ├── illustrations/      # 48 PNG portraits & scene art
│   └── novels/             # Original .docx manuscripts (downloadable)
├── build_data.py           # Python pipeline: .docx → JSON + image copy
├── academic_evaluation.docx# Written college evaluation report
├── LICENSE                 # MIT
└── README.md
```

---

## 🗺️ Roadmap

- [x] 5 novels readable online with progress & bookmarks
- [x] 74-character codex with search, filter, favorites
- [x] Illustration gallery with lightbox + download
- [x] Deep lore section (factions, timeline, rankings, relationships, dossiers)
- [x] AI character chat ("Ask the Codex")
- [ ] Image optimization (PNG → WebP) for faster loads
- [ ] Visual relationship graph (cytoscape.js)
- [ ] Fuzzy search instead of substring match

---

## 📄 License

Code is MIT-licensed.  
Text and illustrations are © Muhammad Nader (original universe). Fan use only.

See [`LICENSE`](LICENSE) for code terms.

---

## 👤 Author

**Muhammad Nader**  
Student · Original fiction & software projects  
GitHub: [@muhammodnader-design](https://github.com/muhammodnader-design)

---

*Built as a college project for academic evaluation. No oral presentation required — see `academic_evaluation.docx` for the written report with per-language breakdowns and annotated code snippets.*
