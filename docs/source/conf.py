import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[2] / "app/src"))

project = 'Testing'
copyright = '2025, Dennis'
author = 'Dennis'

extensions = [
    'sphinx.ext.duration',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary'
]

#autosummary_generate = True
autodoc_typehints = "description"

templates_path = ['_templates']
exclude_patterns = []

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
