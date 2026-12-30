"""Sphinx configuration. autodoc imports the package, so install it first:

    pip install . -r docs/requirements.txt
    sphinx-build -W docs/source docs/build/html
"""
from importlib.metadata import version as _version

project = 'scikit-build-template'
author = 'Tooru Oonuma'
copyright = '2020, Tooru Oonuma.'
release = version = _version('scikit-build-template')

extensions = ['sphinx.ext.autodoc']

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
html_style = 'css/modified_theme.css'
