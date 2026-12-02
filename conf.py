import os
import sys

project = "Building Generator"
author = "Geraldo de Souza Junior"
release = "0.1-alpha"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", ".venv"]

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
html_title = "Building Generator"

# The plugin is written in GDScript, so there is nothing to autodoc from
# Python; the tools/ scripts can be documented if desired.
sys.path.insert(0, os.path.abspath("../building_generator/addons/building_generator/tools"))
