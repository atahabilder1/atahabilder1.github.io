# Anik Tahabilder’s portfolio

A single-page academic and security research portfolio. The main website is static HTML, CSS, and JavaScript. GitHub Pages uses Jekyll to render the separate blog.

## Local preview

From the repository root, run:

```sh
python3 -m http.server 4173 --bind 127.0.0.1
```

Open http://127.0.0.1:4173/. This serves the prebuilt main page. The footer links to the hosted Jekyll blog.

## Editing the portfolio

- Edit `_portfolio/content.json` for research areas, news, publications, projects, contributions, experience, and credentials.
- Edit `_portfolio/page.html` for the page layout and introduction.
- Run `python3 _portfolio/build.py` to regenerate `index.html` and include it with any source edits. The generator uses the Python standard library.
- Styles and interactions live in `css/portfolio.css` and `js/portfolio.js`.
- The downloadable résumé and CV are in `documents/`. Their editable LaTeX files are `_portfolio/resume.tex` and `_portfolio/cv.tex`.

The site is licensed under [CC BY 4.0](LICENSE).
