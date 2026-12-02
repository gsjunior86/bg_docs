.. _exporting:

Exporting
=========

Generated buildings are editor-time node trees: hundreds of individual
``MeshInstance3D`` children. For shipping a game you will usually want a
baked, optimized copy — that is what the **Export** button produces.

What export creates
-------------------

Selecting a Building and pressing **Export** adds a new ``Node3D`` next to
it (same name, same transform) containing:

``Multimesh_<model>`` nodes
    One ``MultiMeshInstance3D`` **per distinct model** used anywhere in the
    building (including misc items). All instances of a model are baked
    into a single ``MultiMesh``, which drastically reduces draw calls.
    Each multimesh node gets:

    * ``visibility_range_end`` / ``end_margin`` from the Building's
      *Visibility Range* properties
    * ``visibility_range_fade_mode`` set to fade

``lod_box``
    A ``BoxMesh`` covering the building's combined bounding box. It
    *appears* at the ``begin`` visibility distance (with ``begin_margin``
    fade), exactly when the detailed multimeshes fade out — a cheap,
    automatic LOD.

``staticBody3d/collision``
    A ``StaticBody3D`` with a ``BoxShape3D`` covering the same bounding
    box, so the exported building is solid for physics out of the box.

In the editor, every generated node is owned by the edited scene root, so
the exported copy is saved with the scene like any other node.

Typical workflow
----------------

1. Design the building with Building/Facade nodes.
2. Tune *Visibility Range* on the Building to taste (defaults: detail up to
   150 m, LOD box from 150 m, both with 5 m fade margins).
3. Press **Export**.
4. Hide (or move to a separate "source" branch) the procedural Building
   node, and keep the exported copy for the game — e.g. save it as its own
   ``.tscn`` to instance it around the level.

.. note::
   Export is a snapshot: later edits to the source Building are not
   reflected in an already-exported copy. Export again after changes.

.. tip::
   The original Building/Facade nodes only make sense inside the editor.
   Consider stripping them (or the whole source branch) from exported
   scenes to keep the game build lean.
