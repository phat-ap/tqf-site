# Sphinx configuration for www.tqf.or.th. Pages are markdown (MyST); the theme is
# PyData, the one scikit-learn uses: top bar, section sidebar, light and dark mode.

project = "TQF"
author = "Thailand Association of Quantitative Analysts and Financial Engineers"
copyright = "สมาคมนักวิเคราะห์เชิงปริมาณและวิศวกรการเงินไทย (TQF)"
language = "th"

extensions = [
    "myst_parser",
    "sphinx.ext.githubpages",  # writes .nojekyll and the CNAME file from html_baseurl
]
source_suffix = {".md": "markdown"}
exclude_patterns = ["_build"]
myst_heading_anchors = 3

html_baseurl = "https://www.tqf.or.th/"
html_title = "TQF"
html_theme = "pydata_sphinx_theme"
html_static_path = ["_static"]
html_css_files = [
    "https://fonts.googleapis.com/css2?family=Sarabun:wght@400;600;700&display=swap",
    "custom.css",
]
html_favicon = "_static/favicon.ico"
html_show_sourcelink = False
html_copy_source = False
html_last_updated_fmt = None

html_theme_options = {
    "logo": {
        "image_light": "_static/tqf-mark.png",
        "image_dark": "_static/tqf-mark-dark.png",
        "text": "TQF",
        "alt_text": "TQF",
    },
    "navbar_start": ["navbar-logo"],
    "navbar_center": ["navbar-nav"],
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    "navbar_persistent": ["search-button"],
    "header_links_before_dropdown": 6,
    "icon_links": [
        {
            "name": "Facebook",
            "url": "https://www.facebook.com/profile.php?id=61578789130423",
            "icon": "fa-brands fa-facebook",
        },
    ],
    "secondary_sidebar_items": ["page-toc"],
    "show_prev_next": False,
    "footer_start": ["copyright"],
    "footer_center": [],
    "footer_end": [],
}

# Only the blog has sub-pages, so the single pages drop the left section sidebar.
html_sidebars = {page: [] for page in ["index", "about", "quant-pathway", "contact", "search", "genindex"]}
