# tqf-site

TQF's website, built with [MkDocs](https://www.mkdocs.org/) and hosted on GitHub Pages.

- Pages are markdown files in `docs/`. The sidebar order is the `nav:` list in `mkdocs.yml`; a new page must be added there.
- Preview locally: `pip install -r requirements.txt`, then `mkdocs serve` and open http://127.0.0.1:8000.
- Publishing: every push to `main` rebuilds the site and pushes it to the `gh-pages` branch (`.github/workflows/deploy.yml`).

## Blog posts

The pages in `docs/blog/` are generated from the TQF example posts in the vault (`my-vault/03_Areas/tqf-posting/07-examples/`), so edit the vault note, not the page. To add a post:

1. Make sure its vault note has `date:` and `post-link:` filled.
2. Save the post's picture as `docs/blog/images/<slug>.jpg`.
3. Add a row to `POSTS` in `tools/build_blog.py`, newest first.
4. Run `python tools/build_blog.py` from the repo root. It rewrites the post pages, the blog index, and the บทความ list in `mkdocs.yml`. It expects the vault beside this repo; pass its path otherwise.

The script drops Facebook-only lines (follow and comment requests, the sign-off) and adds the date, author, picture and a link back to Facebook.
