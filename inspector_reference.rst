Inspector Reference
===================

Building
--------

Floors
~~~~~~

``floors: int`` (default ``1``, minimum ``1``)
    Number of floors. Increasing it adds floors to every child Facade;
    decreasing it removes floors from the top.

Visibility Range
~~~~~~~~~~~~~~~~

``begin`` / ``begin_margin`` (default ``150`` / ``5``)
    Distance at which the exported LOD box starts to appear, with a fade
    margin. Used by :ref:`exporting`.

``end`` / ``end_margin`` (default ``150`` / ``5``)
    Distance at which the exported MultiMesh instances stop being
    rendered, with a fade margin.

Export button
~~~~~~~~~~~~~

An **Export** button is injected at the top of the Building inspector by an
editor inspector plugin. It calls ``export_mesh()``. See :doc:`exporting`.

Facade
------

General Properties
~~~~~~~~~~~~~~~~~~

``columns: int`` (default ``1``, minimum ``1``)
    Number of grid columns. Widening a facade shifts the following facades
    so the chain stays flush.

``country: String`` (enum: ``Brazil``, ``Russia``, ``Germany``)
    Selects the model library root. Changing it resets ``style``.

Dynamic properties
~~~~~~~~~~~~~~~~~~

These appear conditionally, built from the model library on disk:

``style``
    Enum of the style folders inside the selected country
    (e.g. ``art_deco``).

``model``
    Enum of the model folders inside the style (e.g. ``window_01``).
    Setting it loads the model's ``.res`` mesh and retiles the grid.

``mesh`` (read-only)
    Preview of the loaded (and deep-duplicated) ``ArrayMesh``.

``mesh_materials/<surface>``
    One material slot per named mesh surface. Assigning a material
    overrides that surface for **all** instances of this facade; clearing
    the slot reloads the original material.

``ground_model``
    Enum of the style's ``_ground`` folder contents, plus ``Nothing``.
    Shown only when the style has a ``_ground`` folder. Selecting a model
    adds a ground floor (floor 0) below floor 1.

``ground_mesh`` (read-only)
    Preview of the loaded ground-floor mesh.

``floor_materials/<surface>``
    Material overrides for the ground mesh, analogous to
    ``mesh_materials/<surface>``.

``misc_items/<name>``
    One checkbox per misc item the selected model supports (declared in
    ``config/misc.json``). Toggling adds/removes the item on every column
    instance.
