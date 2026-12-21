# tqf-site

TQF's website (www.tqf.or.th), built with [Sphinx](https://www.sphinx-doc.org/) and the [PyData theme](https://pydata-sphinx-theme.readthedocs.io/) (the one scikit-learn uses), and hosted on GitHub Pages.

- Pages are markdown files in `docs/`, read by MyST. The top bar lists the pages in the toctree at the end of `docs/index.md`; a new top-level page must be added there.
- Settings are in `docs/conf.py`; colours and fonts in `docs/_static/custom.css`; the logos (light and dark versions) and favicon in `docs/_static/`.
- Light and dark mode come with the theme; the switch is in the top bar.
- Preview locally: `pip install -r requirements.txt sphinx-autobuild`, then `python -m sphinx_autobuild docs _build/html --port 8000` and open http://127.0.0.1:8000. It rebuilds on every save.
- Publishing: every push to `main` builds the site and pushes it to the `gh-pages` branch (`.github/workflows/deploy.yml`). The build fails on any Sphinx warning. The `CNAME` file for www.tqf.or.th is written from `html_baseurl` in `conf.py`.

## Blog posts

The pages in `docs/blog/` are generated from the TQF example posts in the vault (`my-vault/03_Areas/tqf-posting/07-examples/`), so edit the vault note, not the page. To add a post:

1. Make sure its vault note has `date:` and `post-link:` filled.
2. Save the post's picture as `docs/blog/images/<slug>.jpg`.
3. Add a row to `POSTS` in `tools/build_blog.py`, newest first. If the post has sections, list them under its slug in `HEADINGS`: the start of each section line and its level (2 for a section, 3 for a numbered point inside one). The script stops if a listed line isn't found.
4. Run `python tools/build_blog.py` from the repo root. It rewrites the post pages and the blog index, whose hidden toctree lists the posts in the blog's left sidebar. It expects the vault beside this repo; pass its path otherwise.

The script drops Facebook-only lines (follow and comment requests, the sign-off), turns the listed section lines into headings with their emoji removed, fixes the typos listed in `TYPOS` (website only), and adds the date, author, picture and a link back to Facebook.
