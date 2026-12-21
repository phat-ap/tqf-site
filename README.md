# tqf-site

TQF's website, built with [MkDocs](https://www.mkdocs.org/) and hosted on GitHub Pages.

- Pages are markdown files in `docs/`. The sidebar order is the `nav:` list in `mkdocs.yml`; a new page must be added there.
- Preview locally: `pip install -r requirements.txt`, then `mkdocs serve` and open http://127.0.0.1:8000.
- Publishing: every push to `main` rebuilds the site and pushes it to the `gh-pages` branch (`.github/workflows/deploy.yml`).
