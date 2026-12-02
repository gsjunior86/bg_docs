Concepts
========

Building and Facade
-------------------

The plugin revolves around two custom node types:

``Building``
    The root of a generated building. It owns the **Floors** property and,
    through an inspector plugin, the **Export** button. All floors of a
    building are managed here: changing ``floors`` adds or removes floors
    on every child facade at once.

``Facade``
    A single wall face of the building, tiled as a grid of **columns**
    (horizontal, along the facade's local Z axis) by **floors** (vertical,
    given by the parent Building). Each grid cell is a ``MeshInstance3D``
    child named ``column_<i>_floor_<j>``.

.. code-block:: text

    Building (floors = 4)
    ├── Facade  (columns = 3, model = window_01)
    │   ├── column_0_floor_1   (MeshInstance3D)
    │   ├── column_1_floor_1
    │   └── ...
    ├── Facade1 (columns = 2, model = balcony_02)
    └── ...

Model libraries: country → style → model
----------------------------------------

Facade meshes live under
``addons/building_generator/models/<Country>/<Style>/<model>/<model>.res``.
The Facade inspector builds its dropdowns directly from this directory
tree, so adding content is a matter of dropping folders in (see
:doc:`contributing_models`).

A style may contain a special ``_ground`` subfolder with models used
exclusively for the ground floor (floor 0) — entrances, shops, garages.
The ground floor sits at Y = 0 and the regular floors stack on top of its
height.

Mesh ownership and materials
----------------------------

When a facade selects a model, the mesh resource is **deep-duplicated** —
including every surface material — so overriding a material on one facade
never leaks into other facades using the same source model. Overrides are
matched by *surface name* and exposed as dynamic
``mesh_materials/<surface>`` (and ``floor_materials/<surface>`` for the
ground mesh) inspector slots.

Misc items
----------

Some models support toggleable attachments (e.g. shutters, air
conditioners), declared in ``config/misc.json`` with fixed local positions
per model. When a misc item is toggled on in the inspector, a copy is added
as a child of **every** column instance of the facade; toggling it off
removes them.

Facade chaining
---------------

Facades under the same Building form a chain:

* A **newly added** facade is placed corner-to-corner after the previous
  one, in the direction the previous facade faces. Rotated facades (corner
  turns) are anchored at the outer wall edge, chosen by turn direction.
* When a facade **grows or shrinks** (columns changed, model swapped for a
  wider/narrower one), every facade after it is translated by the amount
  the end corner moved. Manual adjustments (e.g. vertex-snapped corners)
  are preserved because followers are only ever translated, never
  re-positioned from scratch.

Instance metadata
-----------------

Every generated ``MeshInstance3D`` carries a ``model`` metadata entry with
its source path (e.g. ``Brazil/art_deco/window_01``). ``export_mesh()``
uses it to group identical pieces into ``MultiMeshInstance3D`` nodes.
