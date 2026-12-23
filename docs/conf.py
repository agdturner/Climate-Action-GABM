# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# set of options see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

import os
import sys
import importlib.util
# Always prioritize the local src directory for imports
src_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../src'))
if src_path not in sys.path:
	sys.path.insert(0, src_path)

# -- Project information -----------------------------------------------------

project = 'Climate-Action-GABM'
copyright = '2026, Climate-Action-GABM contributors, University of Leeds'
author = 'Andy Turner'

# -- General configuration ---------------------------------------------------

extensions = ['sphinx.ext.autodoc', 'sphinx.ext.autosummary', 'myst_parser']
autosummary_generate = True
myst_heading_anchors = 6
suppress_warnings = [
	'autodoc.import_object',
	# Historical analysis/report markdown includes many links to local run artefacts
	# outside docs/ that are intentionally non-resolvable in Sphinx.
	'myst.xref_missing',
]
HAS_API_DOC_DEPS = all(
	importlib.util.find_spec(module_name) is not None
	for module_name in ('pandas', 'gabm')
)
if HAS_API_DOC_DEPS:
	tags.add('api_doc_deps')

# Ensure full API details in autodoc
autodoc_default_options = {
	'members': True,
	'undoc-members': True,
	'show-inheritance': True,
}
autodoc_member_order = 'bysource'

templates_path = ['_templates']
exclude_patterns = [
	'_build',
	'Thumbs.db',
	'.DS_Store',
	'_autosummary/modules.rst',
	'_autosummary/cag.rst',
	'_extra',
	'README.md',
]

# -- Options for HTML output -------------------------------------------------

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
html_extra_path = ['_extra']
