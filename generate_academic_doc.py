import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = docx.Document()

# base style
normal = doc.styles['Normal']
normal.font.name = 'Calibri'
normal.font.size = Pt(11)

def set_cell_bg(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hexcolor)
    tcPr.append(shd)

def add_heading(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x1a,0x1d,0x26)
    return h

def para(text, bold=False, italic=False, size=11, space_after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    return p

def bullet(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    if level: p.paragraph_format.left_indent = Inches(0.5+0.25*level)
    r = p.add_run(text); r.font.size = Pt(11)
    return p

def numbered(text):
    p = doc.add_paragraph(style='List Number')
    r = p.add_run(text); r.font.size = Pt(11)
    return p

def code(text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.font.name = 'Consolas'
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x22,0x22,0x22)
    # light grey shading
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),'F2F2F2')
    pPr.append(shd)
    return p

def table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i,h in enumerate(headers):
        hdr[i].text = ''
        r = hdr[i].paragraphs[0].add_run(h)
        r.bold = True; r.font.size = Pt(10)
        set_cell_bg(hdr[i], 'D9E2F3')
    for row in rows:
        cells = t.add_row().cells
        for i,val in enumerate(row):
            cells[i].text = ''
            r = cells[i].paragraphs[0].add_run(str(val))
            r.font.size = Pt(10)
    if widths:
        for i,w in enumerate(widths):
            for row in t.rows:
                row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

# ---------- Title ----------
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run('Override Zone — Codex & Reader')
r.bold = True; r.font.size = Pt(22); r.font.color.rgb = RGBColor(0x1a,0x1d,0x26)
sub = doc.add_paragraph(); sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run('Academic Evaluation Document')
r.font.size = Pt(14); r.italic = True; r.font.color.rgb = RGBColor(0x5a,0x62,0x72)
doc.add_paragraph()

meta = [
    ('Project', 'Override Zone — Codex & Reader (interactive novel codex & online reader)'),
    ('Author', 'Muhammad Nader'),
    ('Type', 'College IT project — static frontend with AI integration'),
    ('Date', 'November 2026'),
    ('Repository', 'https://github.com/muhammodnader-design/override-codex'),
    ('Live (Vercel)', 'https://override-codex.vercel.app'),
    ('Live (GitHub Pages)', 'https://muhammodnader-design.github.io/override-codex/'),
    ('Evaluation mode', 'Written document only — no oral presentation'),
]
t = doc.add_table(rows=0, cols=2); t.style='Table Grid'
for k,v in meta:
    cells = t.add_row().cells
    cells[0].text=''; rr=cells[0].paragraphs[0].add_run(k); rr.bold=True; rr.font.size=Pt(10)
    set_cell_bg(cells[0],'F2F2F2')
    cells[1].text=''; rr=cells[1].paragraphs[0].add_run(v); rr.font.size=Pt(10)
    cells[0].width=Inches(1.7); cells[1].width=Inches(4.8)
doc.add_page_break()

# ---------- 1. Abstract ----------
add_heading('1. Abstract', 1)
para('Override Zone — Codex & Reader is a static, single-page web application that presents an original fictional universe ("Override Zone") as an interactive codex and online novel reader. The project demonstrates frontend engineering skills (HTML5, CSS3, vanilla JavaScript), data-driven rendering from structured JSON, hash-based client-side routing, local-storage persistence, and integration with a free large-language-model (LLM) endpoint to enable in-character chat with fictional personas. No backend, database, or build toolchain is required; the site deploys to any static host.')
para('The application ships 72 unique characters (with biographies, aliases, quotes, and portraits), 4 full novels (readable online with progress tracking, search, bookmarks, and font controls), a 44-image illustration gallery, and a deep lore section (30 factions, 70 concepts, 58 locations, 85 events with a searchable timeline, power rankings, 75 relationships, and 110 iconic quotes). An "Ask the Codex" feature lets users chat with any character via a free, keyless AI endpoint.')

# ---------- 2. Project overview ----------
add_heading('2. Project Overview', 1)
add_heading('2.1 Problem statement', 2)
para('Students and readers of long-form fiction lack a lightweight, offline-capable, searchable companion that ties characters, lore, novels, and art together. Existing solutions require accounts, backends, or heavy frameworks.')
add_heading('2.2 Goals', 2)
bullet('Provide a fast, dependency-free web experience (no build step, no framework).')
bullet('Make a large fictional universe navigable: search, filter, deep links.')
bullet('Let users read the full novels online with reading aids (progress, search, bookmarks, font size).')
bullet('Showcase AI integration responsibly (persona chat, free endpoint, no key).')
bullet('Demonstrate code quality, modularity, and understanding suitable for academic evaluation.')
add_heading('2.3 Scope', 2)
para('In scope: static frontend, JSON data layer, client-side routing, localStorage, optional AI chat, deployment to GitHub Pages and Vercel. Out of scope: backend, authentication, database, content management, image optimization pipeline.')

# ---------- 3. Architecture ----------
add_heading('3. Architecture & Design', 1)
para('The application is a single-page application (SPA) with hash-based routing. All data is loaded once at startup from static JSON files and held in memory. Rendering is performed by vanilla JavaScript writing into a single #app container.')
add_heading('3.1 Request flow', 2)
numbered('Browser requests index.html from the static host.')
numbered('index.html loads css/style.css and js/app.js.')
numbered('app.js calls loadAll(), fetching data/characters.json, data/novels.json, data/lore.json, data/gallery.json in parallel.')
numbered('The router reads location.hash and renders the matching view into #app.')
numbered('User interactions (search, filters, bookmarks) update state and re-render or mutate the DOM.')
add_heading('3.2 Module layout', 2)
code('''override-codex/
  index.html          # shell, nav, search overlay, footer
  css/style.css       # theme variables, layout, components
  js/app.js           # state, router, all views, AI client
  data/               # characters.json, novels.json, novel_*.json,
                      # lore.json, gallery.json
  assets/
    illustrations/    # 44 images (cast/, 12weavers/, root)
    novels/           # original .docx files for download
  build_data.py       # generates data/*.json from .docx + character_lines.txt
  README.md, LICENSE, .gitignore''')

# ---------- 4. Technologies ----------
add_heading('4. Technologies Used', 1)
table(
  ['Technology', 'Role', 'Version/Notes'],
  [
    ['HTML5', 'Structure, semantics, accessibility attributes', 'Standard'],
    ['CSS3', 'Theming via custom properties, responsive grid, animations', 'Standard'],
    ['JavaScript (ES2020)', 'State, routing, rendering, fetch, localStorage', 'Vanilla, no framework'],
    ['JSON', 'Data layer (characters, novels, lore, gallery)', 'Static files'],
    ['Python 3', 'Build script: parse .docx, generate JSON, copy images', 'python-docx'],
    ['Pollinations API', 'Free, keyless LLM endpoint (OpenAI-compatible)', 'Runtime dependency'],
    ['Git / GitHub', 'Version control and hosting', 'GitHub Pages'],
    ['Vercel', 'Static deployment with CDN', 'Production URL'],
  ],
  widths=[1.5, 3.2, 1.8]
)

# ---------- 5. Per-language sections ----------
add_heading('5. Per-Language / Technology Detailed Sections', 1)

add_heading('5.1 HTML5 (index.html)', 2)
para('The HTML shell is intentionally minimal: a sticky top bar with navigation, a search overlay, a single #app mount point, and a footer. All view markup is generated by JavaScript, keeping the document small and the routing client-side.')
bullet('Semantic elements: header, nav, main, footer, section, article (via classes).')
bullet('Accessibility: aria-label on icon buttons, role="application" on the calculator-style components, alt text on images.')
bullet('Meta tags: charset, viewport, description, preconnect to Google Fonts.')
bullet('No inline scripts except the module entry point.')

add_heading('5.2 CSS3 (css/style.css)', 2)
para('Styling is driven by CSS custom properties for theming, enabling instant dark/light switching without reloading.')
bullet('Theme variables: --bg, --card, --text, --accent, etc.; toggled via data-theme attribute on <html>.')
bullet('Responsive grid: grid-template-columns: repeat(auto-fill, minmax(...)) adapts to screen size.')
bullet('Components: .card, .btn, .modal, .reader, .gallery-img, .faction-card.')
bullet('Sticky elements: top bar and reader toolbar.')
bullet('Progress bar, scene breaks, modal backdrop, search overlay.')

add_heading('5.3 JavaScript (js/app.js)', 2)
para('Approximately 600 lines of vanilla JavaScript implementing state management, routing, data loading, rendering, search, filtering, bookmarks, and the AI client.')
add_heading('State & routing', 3)
code('''const state = {
  characters: [], novels: [], novelCache: {},
  lore: null, gallery: [], favorites: new Set(...),
  theme: localStorage.getItem('oz_theme') || 'dark',
  reader: { font: 18, pos: {} },
  chat: { charSlug: null, messages: [] }
};''')
para('Routing is hash-based: window.addEventListener("hashchange", route). The route() function splits location.hash and dispatches to render* functions (renderHome, renderCharacters, renderCharacter, renderNovels, renderReader, renderGallery, renderLore, renderChat, renderAbout).')
add_heading('Data loading', 3)
code('''async function loadAll() {
  const [chars, novels, lore, gallery] = await Promise.all([
    fetch('data/characters.json').then(r=>r.json()),
    fetch('data/novels.json').then(r=>r.json()),
    fetch('data/lore.json').then(r=>r.json()),
    fetch('data/gallery.json').then(r=>r.json()),
  ]);
  state.characters = chars; /* ... */
}''')
add_heading('Rendering pattern', 3)
para('Each view builds an HTML string from data and assigns it to $app().innerHTML, then attaches event listeners. This keeps rendering declarative and avoids a framework.')
add_heading('Search', 3)
para('Global search (Ctrl+K) filters characters (name, faction, quotes), novels (title), and gallery (filename, folder). Per-view search filters the relevant list.')
add_heading('Reader', 3)
bullet('Renders paragraphs; empty string becomes a scene-break divider.')
bullet('Scroll progress bar computed from document scroll position.')
bullet('Font size controls (14–26px) and bookmark save/restore via localStorage.')
bullet('In-text search with <mark> highlighting and match count.')
add_heading('AI client (Ask the Codex)', 3)
code('''const res = await fetch('https://text.pollinations.ai/openai', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    model: 'openai',
    messages: [{role:'system', content: sys}, ...history],
    temperature: 0.8, max_tokens: 200
  })
});
const data = await res.json();
const reply = data?.choices?.[0]?.message?.content;''')
para('The system prompt injects the selected character\'s name, title, faction, bio, and quotes to keep replies in character. Conversation history is kept in memory (state.chat.messages).')

add_heading('5.4 JSON data layer', 2)
para('All content lives in static JSON files under data/, generated by build_data.py. This decouples content from presentation and makes the site fully static.')
table(
  ['File', 'Records', 'Purpose'],
  [
    ['characters.json', '72', 'Character bios, aliases, quotes, images, novels'],
    ['novels.json', '4', 'Novel metadata (title, paragraph count, file)'],
    ['novel_1..4.json', '1432/359/1485/1047 paragraphs', 'Full novel text'],
    ['lore.json', '30 factions, 70 concepts, 58 locations, 85 events, 110 quotes, 75 relationships', 'World-building data'],
    ['gallery.json', '44', 'Illustration index (path, name, folder)'],
  ],
  widths=[1.6, 2.6, 2.3]
)

add_heading('5.5 Python (build_data.py)', 2)
para('A build script (not required at runtime) that reads the source .docx novels and character_lines.txt and produces the JSON data plus copies illustrations.')
bullet('Uses python-docx to extract paragraphs from 4 novels and 9 side documents.')
bullet('Parses character_lines.txt into structured character entries.')
bullet('Maps characters to portrait images by normalized name matching.')
bullet('Generates lore.json with factions, concepts, rankings, relationships, trust clusters, and dossiers.')
bullet('Copies 44 illustrations into assets/illustrations/ preserving folder structure.')
para('A separate merge step (run once) enriched characters with bios extracted by subagents from the novels, and deduplicated entries (79 → 72).')

add_heading('5.6 Markdown / documentation', 2)
para('README.md documents features, tech stack, run instructions, project structure, and data regeneration. LICENSE is MIT. .gitignore excludes OS/editor artifacts, Python caches, and build intermediates.')

# ---------- 6. Features ----------
add_heading('6. Functional Requirements', 1)
table(
  ['#', 'Feature', 'Status'],
  [
    ['1', 'Home page with stats and faction preview', 'Done'],
    ['2', 'Character gallery with search and faction filter', 'Done'],
    ['3', 'Character detail: title, role, aliases, bio, quotes, portrait, favorites, prev/next, random', 'Done'],
    ['4', 'Novels list with read + download', 'Done'],
    ['5', 'Online reader: progress bar, font size, search-in-text, bookmarks, scene breaks', 'Done'],
    ['6', 'Illustration gallery with folder filter, lightbox, download', 'Done'],
    ['7', 'Lore: factions, concepts, locations, events timeline, rankings, relationships, quotes, dossiers, disclaimer', 'Done'],
    ['8', 'Events timeline: grouped by novel, collapsible, searchable, click-for-details', 'Done'],
    ['9', 'Ask the Codex: AI chat with character personas (free endpoint)', 'Done'],
    ['10', 'Dark/light theme toggle (persisted)', 'Done'],
    ['11', 'Global search (Ctrl+K) across characters, novels, images', 'Done'],
    ['12', 'Favorites persisted in localStorage', 'Done'],
    ['13', 'Deep links via URL hash (shareable character/novel URLs)', 'Done'],
    ['14', 'Responsive layout (mobile + desktop)', 'Done'],
    ['15', 'Deployment to GitHub Pages and Vercel', 'Done'],
  ],
  widths=[0.4, 4.6, 1.5]
)

# ---------- 7. Code quality ----------
add_heading('7. Code Quality & Practices', 1)
bullet('Modular views: each route has its own render function; no global DOM queries beyond mount point.')
bullet('Single source of truth: state object; localStorage for persistence.')
bullet('No frameworks or build tools: zero runtime dependencies, works offline after first load.')
bullet('Input validation on AI chat: empty-message guard, error fallback, no crash on API failure.')
bullet('Security: no eval, no innerHTML from user input without escaping (escapeHtml used for novel text and quotes).')
bullet('Accessibility: alt text, aria-labels, keyboard shortcuts (Enter to send, Esc to close search).')
bullet('Performance: parallel data loading (Promise.all), lazy image loading (loading="lazy").')

# ---------- 8. Testing ----------
add_heading('8. Testing & Verification', 1)
bullet('Manual browser testing: home, characters, character detail, novels, reader, gallery, lore, chat.')
bullet('Console check: zero JavaScript errors on all routes.')
bullet('Data validation: JSON files parse; character count 72; event count 85; quote count 110.')
bullet('AI endpoint tested live: in-character reply received from Niro Hart persona.')
bullet('Deployment verified: GitHub Pages and Vercel both serve the site and data files.')
bullet('Reader verified: progress bar, font controls, search highlighting, bookmarks.')

# ---------- 9. Limitations ----------
add_heading('9. Limitations & Future Work', 1)
bullet('Images: 44 large PNGs (~103 MB) — could be compressed/converted to WebP for faster loads.')
bullet('Search: substring match only; no ranking or fuzzy matching.')
bullet('AI: free public endpoint; replies can drift/hallucinate; no moderation or guardrails.')
bullet('Accessibility: basic ARIA only; not fully screen-reader optimized.')
bullet('No backend: favorites/bookmarks are per-browser (localStorage), not synced.')
bullet('No automated tests: verification was manual.')

# ---------- 10. Conclusion ----------
add_heading('10. Conclusion', 1)
para('Override Zone — Codex & Reader demonstrates a complete, self-contained frontend project: data modeling, client-side routing, state management, responsive design, content search, and responsible AI integration. The codebase is small enough to be fully understood (≈600 lines of JavaScript plus a Python build script) yet rich enough to present a 72-character, 4-novel universe. It is deployable to any static host and requires no backend, making it robust for academic demonstration.')

doc.add_page_break()
add_heading('Appendix A — File Tree', 1)
code('''override-codex/
  index.html
  css/style.css
  js/app.js
  data/characters.json  (72 records)
  data/novels.json      (4 records)
  data/novel_1.json .. novel_4.json
  data/lore.json
  data/gallery.json     (44 records)
  assets/illustrations/ (44 files)
  assets/novels/        (10 .docx)
  build_data.py
  README.md
  LICENSE
  .gitignore''')

add_heading('Appendix B — Key Code Snippets', 1)
para('Hash router:', bold=True)
code('''window.addEventListener('hashchange', route);
function route() {
  const parts = (location.hash || '#/').replace(/^#\\/?/, '').split('/').filter(Boolean);
  const [page, ...rest] = parts;
  switch (page) {
    case '': case 'home': renderHome(); break;
    case 'characters': renderCharacters(); break;
    case 'character': renderCharacter(rest.join('/')); break;
    case 'novels': renderNovels(); break;
    case 'read': renderReader(rest.join('/')); break;
    case 'gallery': renderGallery(); break;
    case 'lore': renderLore(); break;
    case 'chat': renderChat(rest); break;
    case 'about': renderAbout(); break;
    default: renderHome();
  }
}''')
para('Character detail rendering (excerpt):', bold=True)
code('''$app().innerHTML = `
  <h2>${c.name}</h2>
  ${c.title ? `<div>${c.title}</div>` : ''}
  <div>${c.faction}${c.role ? ' · '+c.role : ''}</div>
  ${c.aliases?.length ? `<div>Aliases: ${c.aliases.join(', ')}</div>` : ''}
  ${c.bio ? `<p>${c.bio}</p>` : ''}
  <ul>${c.quotes.map(q=>`<li>"${q}"</li>`).join('')}</ul>
`;''')

add_heading('Appendix C — Deployment', 1)
bullet('GitHub Pages: Settings → Pages → deploy from main branch.')
bullet('Vercel: `vercel --prod` from the project folder (CLI authenticated).')
bullet('Production URLs: https://override-codex.vercel.app and https://muhammodnader-design.github.io/override-codex/')

out = r"D:\develop\override-codex\academic_evaluation.docx"
doc.save(out)
print("saved", out)
