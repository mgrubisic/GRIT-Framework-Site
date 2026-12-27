"""Sphinx configuration of framework.grit.hr."""

project = "GRIT Framework"
author = "Marin Grubišić"
copyright = "GRIT Engineering — Marin Grubišić"
language = "en"

extensions = ["myst_parser", "sphinx_design", "sphinx_sitemap"]
myst_enable_extensions = ["colon_fence", "deflist", "attrs_block"]
exclude_patterns = ["_build"]
templates_path = ["_templates"]

html_theme = "shibuya"
html_title = "GRIT Framework"
html_baseurl = "https://framework.grit.hr/"
sitemap_url_scheme = "{link}"
html_static_path = ["_static"]
html_extra_path = ["_extra"]
html_favicon = "_static/grit/grit-favicon.png"
html_css_files = ["grit.css"]
html_copy_source = False
html_show_sourcelink = False
html_theme_options = {
    "accent_color": "indigo",
    "color_mode": "light",
    "light_logo": "_static/grit/grit-mark.png",
    "dark_logo": "_static/grit/grit-mark.png",
    "nav_links": [
        {"title": "Home", "url": "index"},
        {"title": "Architecture", "url": "architecture"},
        {"title": "Modules", "url": "modules/index"},
        {"title": "Roadmap", "url": "roadmap"},
        {"title": "Publications", "url": "publications"},
        {"title": "OpenSeesPy docs", "url": "https://opensees.grit.hr", "external": True},
    ],
}
html_context = {
    "site_description": (
        "GRIT Framework: a Python framework for the analysis of structures under multiple "
        "natural hazards, with damage carried from one event to the next."
    ),
}
