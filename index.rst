Building Generator
==================

**Building Generator** is a plugin for the `Godot Engine <https://godotengine.org/>`_
that procedurally assembles buildings inside the editor, from modular facade
pieces. Instead of placing every window, balcony and wall segment by hand,
you add a **Building** node, attach **Facade** children to it, and pick
styles and models from the inspector — the plugin tiles the facade meshes
into a floor/column grid, chains facades corner-to-corner, and can bake the
result into an optimized static node for export.

The plugin ships with an art-déco model set (Brazilian style) and is
extensible with your own country/style/model libraries.

.. image:: https://img.shields.io/badge/Godot-4.x-blue
   :alt: Godot 4.x

Features
--------

* Procedural floor/column facade grid, driven entirely from the inspector
* Multiple architectural styles organized as *country → style → model*
* Optional ground-floor models (entrances, shops, garages) below floor 1
* Per-surface material overrides per facade
* Toggleable misc items (shutters, air conditioners) on supported models
* Automatic corner-to-corner facade chaining, rotation-aware
* One-click export to ``MultiMeshInstance3D`` nodes with LOD box,
  visibility range fading and a ``StaticBody3D`` collision shape

.. toctree::
   :maxdepth: 2
   :caption: Contents:

   installation
   quickstart
   concepts
   inspector_reference
   styles_and_models
   exporting
   contributing_models
   faq
