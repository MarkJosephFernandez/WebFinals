# Mark Joseph Fernandez — Portfolio

A responsive four-page portfolio built with HTML, CSS, and JavaScript. No build step or package installation is needed.

Open `index.html` in a browser, or serve this folder locally:

```sh
python -m http.server 4173 --bind 127.0.0.1
```

Then visit `http://127.0.0.1:4173`.

- `portfolio/Home.html`: introduction, portfolio overview, counted project filters, keyboard-accessible image gallery, expandable project descriptions, and certificate cards.
- `portfolio/about.html`: portrait introduction, section navigation, background, development toolkit, education, and certificates.
- `portfolio/blog.html`: searchable coursework notes with topic shortcuts that reset the active search.
- `portfolio/contact.html`: LinkedIn, GitHub, Instagram, and Facebook.
- `css/style.css`: core layout, accessibility, and responsive styles.
- `css/refinements.css`: the shared editorial design, with warm neutrals, terracotta accents, serif highlights, portrait treatments, and responsive project and certificate galleries.
- `script/script.js`: shared navigation, filters, gallery, search, and reduced-motion-aware entrances.

Update the HTML files to change content. The gallery uses optimized WebP images; the original images remain in `images/`. Fonts load from Google Fonts with local fallbacks. Navigation, project descriptions, and reading content remain usable without JavaScript. Animations respect reduced-motion preferences.

Certificate cards appear at `portfolio/Home.html#certificates` and `portfolio/about.html#certificates`. Both pages list the existing Java (Basic), MySQL, and Software Engineering credentials, with verification links that open HackerRank in a new tab. HackerRank is not embedded. Python and JavaScript appear separately as future learning milestones on the About page. Add further earned certificates using the instructions in `certificates/README.md`.

Click a project image to open its gallery. Use the Previous/Next buttons or left/right arrow keys to move through the images in the selected project category. Escape closes the gallery and returns keyboard focus to the image that opened it.
