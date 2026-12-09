# Configuration file for the Sphinx documentation builder.
import os
import sys
from datetime import date

#
# ============================================================================
# GUIDE SETTINGS — edit these to configure your guide
# ============================================================================

## Guide name and metadata
guide_name = 'advISO Guide Series'
author = 'Cardiff University, Public Health Wales, Wellcome Sanger Institute & University of the Western Cape'
copyright = f'{date.today().year}, {author}'
release = '0.1'
version = '0.1.0'

## Set under_development to True to display the "under development" banner.
under_development = True

## Guide subtitle that appears on the logo (e.g. "Validation Guide", "SOP Guide").
guide_subtitle = 'Guide Series'

## Series sidebar colour, shared by every advISO guide (do not change).
sidebar_color = '#22324A'

## The series site has no guide colour of its own: it uses the light "ISO"
## blue of the advISO wordmark, and the six guide colours in the stripe.
guide_color = '#82B1E0'
guide_color_deep = '#2F5F8F'

## GitHub repository URL.
github_repo = 'https://github.com/advISO-project/advISO_guide_series'

## Path to the sidebar logo image.
html_logo = '_static/images/logo.png'


# ============================================================================
# Everything below here is Sphinx plumbing — you shouldn't need to change it.
# ============================================================================

project = guide_name

exclude_patterns = [
    '_build',
    '_scripts',
    'source',
]

# -- Extensions --------------------------------------------------------------

extensions = [
    'myst_parser',
    'sphinx.ext.duration',
    'sphinx.ext.doctest',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.intersphinx',
    'sphinx.ext.ifconfig',
    'sphinx_design',
    'sphinx_tabs.tabs',
]

# -- MyST (Markdown) configuration ------------------------------------------

myst_enable_extensions = [
    'colon_fence',
    'substitution',
]

today_fmt = "%Y-%m-%d"

myst_substitutions = {
    'guide_name': guide_name,
    'guide_subtitle': guide_subtitle,
    'sidebar_color': sidebar_color,

    'release': release,
    'version': version,
    'github_repo': github_repo,
    'github_issues_link': f'[GitHub repository]({github_repo}/issues)',
    'today_date': date.today().strftime(today_fmt),
}

# -- RST configuration (for .rst content pages) -----------------------------

numfig = True

rst_epilog = f"""

.. |release| replace:: {release}
.. |version| replace:: {version}
"""

# -- Intersphinx -------------------------------------------------------------

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}
intersphinx_disabled_domains = ['std']

# -- HTML output -------------------------------------------------------------

html_theme = 'sphinx_rtd_theme'

html_static_path = ['_static']
templates_path = ['_templates']

# Footer: links, release date and no default "Built with Sphinx" line (the footer template adds its own)
html_show_sphinx = False
html_context = {
    'guide_color': guide_color,
    'guide_color_deep': guide_color_deep,
    'github_repo': github_repo,
    'github_branch': 'main',
    'release_date_long': f"{date.today().day} {date.today():%B %Y}",
}

html_css_files = [
    'custom.css',
    'extra.css',
]

html_theme_options = {
    'logo_only': True,
    'display_version': False,
    'collapse_navigation': True,
    'navigation_depth': 3,
}

# -- EPUB output -------------------------------------------------------------

epub_show_urls = 'footnote'

# -- Build-time asset generation ---------------------------------------------

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '_scripts'))
from generate_logo import generate_logo
generate_logo(guide_subtitle, guide_color)

# -- Cache busting: version stamp on our stylesheets ----------------------------
# Browsers keep old copies of CSS files. A short hash of each file's contents is
# added to its link, so an updated stylesheet is always fetched after a change.
import hashlib as _hashlib


def _stamp(name):
    path = os.path.join(os.path.dirname(__file__), '_static', name)
    if '?' in name or not os.path.exists(path):
        return name
    with open(path, 'rb') as _fh:
        return f"{name}?v={_hashlib.md5(_fh.read()).hexdigest()[:8]}"


html_css_files = [_stamp(f) for f in html_css_files]

# -- Custom config values ----------------------------------------------------

def setup(app):
    app.add_config_value('under_development', False, 'env')
