# Configuration file for the Sphinx documentation builder.

project = 'pss-corpus'
copyright = '2026, Matthew Ballance'
author = 'Matthew Ballance'

# `pss` listings are highlighted by pygments-pss, which registers itself.
extensions = ['myst_parser']
myst_heading_anchors = 3

# `examples` holds the files the pages include, not pages.
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', 'examples']

html_theme = 'furo'
html_baseurl = 'https://psstools.github.io/pss-corpus/'
