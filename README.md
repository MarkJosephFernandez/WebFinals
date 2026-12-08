# Mark Joseph Fernandez — Portfolio

A responsive four-page portfolio built with HTML, CSS, and JavaScript. No build step or package installation is needed.

Preview the website locally with the same clean paths and legacy redirects used on Vercel:

```sh
python script/serve.py
```

Then visit `http://127.0.0.1:4173`.

- `index.html`: introduction, portfolio overview, counted project filters, keyboard-accessible image gallery, expandable project descriptions, and certificate cards.
- `about.html`: portrait introduction, section navigation, background, development toolkit, education, and certificates.
- `notes.html`: searchable coursework notes with topic shortcuts that reset the active search.
- `contact.html`: LinkedIn, GitHub, Instagram, and Facebook.
- `css/style.css`: core layout, accessibility, and responsive styles.
- `css/refinements.css`: the shared editorial design, with warm neutrals, terracotta accents, serif highlights, portrait treatments, and responsive project and certificate galleries.
- `vercel.json`: extension-free URLs and permanent redirects for old portfolio links.
- `script/serve.py`: a local preview server for clean URLs; defaults to `127.0.0.1:4173`.
- `script/script.js`: shared navigation, filters, gallery, search, and reduced-motion-aware entrances.

Update the HTML files to change content. The gallery uses optimized WebP images; the original images remain in `images/`. Fonts load from Google Fonts with local fallbacks. Navigation, project descriptions, and reading content remain usable without JavaScript. Animations respect reduced-motion preferences.

Certificate cards appear at `/#certificates` and `/about#certificates`. Both pages list the existing Java (Basic), MySQL, and Software Engineering credentials, with verification links that open HackerRank in a new tab. HackerRank is not embedded. Python and JavaScript appear separately as future learning milestones on the About page. Add further earned certificates using the instructions in `certificates/README.md`.

Click a project image to open its gallery. Use the Previous/Next buttons or left/right arrow keys to move through the images in the selected project category. Escape closes the gallery and returns keyboard focus to the image that opened it.

The public routes are `/`, `/about`, `/notes`, and `/contact`. HTML source files live at the repository root. Vercel serves these pages without `.html` extensions and removes trailing slashes. Old `/portfolio/*.html` links redirect to their matching clean routes. Use the preview server above for local testing; a plain static server does not apply Vercel routing.
