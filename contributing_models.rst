Contributing Models
===================

The model library is plain folders and resources — no registration step is
required. The Facade inspector builds its dropdowns by scanning
``addons/building_generator/models/`` at runtime.

Directory layout
----------------

.. code-block:: text

    models/
    └── <Country>/                     # e.g. Brazil, Russia, Germany
        └── <style>/                   # e.g. art_deco
            ├── <model>/               # one folder per model
            │   ├── <model>.glb        # source asset (+ .glb.import)
            │   └── <model>.res        # the ArrayMesh the plugin loads
            └── _ground/               # optional: ground-floor models
                └── <model>/
                    └── ...

Rules and conventions
---------------------

* **The folder name, the ``.res`` file and the ``.glb`` must share the
  model name** — the plugin resolves
  ``<country>/<style>/<model>/<model>.res``.
* The ``.res`` must contain an ``ArrayMesh``. A convenient way to produce
  one is to import the ``.glb`` in Godot and save the mesh resource next to
  it.
* **Column width comes from the mesh's Z size**, floor height from its Y
  size. Model pieces so that they tile seamlessly along Z.
* Folders starting with ``_`` are hidden from the regular model list;
  ``_ground`` is special-cased as the ground-floor library of its style.
* **Surface names matter**: material overrides are matched by surface name,
  so give meaningful names to your mesh surfaces in the DCC tool.
* Origin placement matters for corner chaining: facades are positioned
  using the mesh AABB's start/end, so keep the mesh origin at the wall's
  start edge.

Adding misc items
-----------------

1. Place the item's model under the ``misc`` library folder.
2. Add an entry to ``addons/building_generator/config/misc.json`` keyed by
   ``<Country>/<style>/<model>``, listing each attachment with the local
   positions at which it should be instanced on every column:

.. code-block:: json

    {
        "Brazil/art_deco/window_01": {
            "shutter": {
                "positions": [{ "x": 0, "y": 0, "z": 0 }]
            }
        }
    }

Each item then shows up as a ``misc_items/<name>`` checkbox in the Facade
inspector whenever that model is selected.

Helper tools
------------

The ``tools/`` folder contains Python utilities used when authoring
content, e.g. ``pano_to_atlas.py`` and ``render_apartment_pano.py`` for
turning interior panoramas into facade textures.
