FAQ & Troubleshooting
=====================

The Facade shows a warning and no geometry
------------------------------------------

*"This node must be a child of a Building node."* — Facades only work
under a Building; reparent it.

"Mesh not found at: ..." warning
--------------------------------

The selected model folder has no ``<model>.res`` file, or its name doesn't
match the folder. See :doc:`contributing_models` for the naming rules.

Changing the Country cleared my Style/Model
-------------------------------------------

Intended behavior: switching country resets the style, because styles are
scanned per country directory.

My material override disappeared / affects the wrong facade
-----------------------------------------------------------

Overrides are stored per facade and applied to that facade's
deep-duplicated mesh, matched by surface name. If you swap models, an
override whose surface name doesn't exist in the new mesh is silently
ignored. Clearing a material slot reloads the mesh and restores the
original material.

Facades drift apart after reloading the scene
---------------------------------------------

They shouldn't: only *freshly added* facades get auto-positioned; facades
loaded from a saved scene keep their saved transform. If you see offsets
accumulating, make sure you're not re-adding facades on load in your own
code.

The ground floor option vanished
--------------------------------

``ground_model`` only appears when the selected style actually contains a
``_ground`` folder. If you switch to a style without one, the selection is
cleared automatically.

The exported building is missing pieces
---------------------------------------

Export groups instances by their ``model`` metadata. If you added custom
children to facades that aren't ``MeshInstance3D`` with the ``model`` meta
key, they won't be baked. Export again after any facade change — exports
are snapshots.
