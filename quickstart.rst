Quick Start
===========

This page walks you through generating your first building in about two
minutes.

1. Create the building
----------------------

Add a **Building** node to your 3D scene
(*Create New Node → Building*). It is a plain ``Node3D``; position it where
the building should stand.

2. Add a facade
---------------

Add a **Facade** node as a child of the Building. A default wall segment
(one column, one floor) appears immediately.

3. Pick a style and model
-------------------------

Select the Facade and look at the inspector:

* **Country** — e.g. ``Brazil``
* **Style** — e.g. ``art_deco``
* **Model** — e.g. ``window_01``, ``balcony_01``, ``short_wall`` ...

The facade updates in real time as you change the model.

4. Grow the building
--------------------

* Increase the Facade's **Columns** to widen it.
* Increase the Building's **Floors** to add floors — the change propagates
  to every child facade automatically.

5. Add a ground floor
---------------------

Styles that provide ground-floor pieces expose a **Ground Model** enum on
the facade (e.g. ``entrance_01``, ``shop_01``, ``garage_01``). Picking one
inserts an extra floor below floor 1; selecting ``Nothing`` removes it
again.

6. Chain more facades
---------------------

Add a second Facade to the same Building. It is automatically placed
corner-to-corner after the previous one. Rotate it (e.g. 90° around Y) to
turn a corner — the seam is anchored at the outer wall edge, so corners
stay flush. Resizing a facade shifts all following facades so the chain
never breaks.

7. Export (optional)
--------------------

Select the Building and press the **Export** button at the top of the
inspector. A static copy of the building — MultiMesh instances, LOD box and
collision — is added next to it, ready to be saved as its own scene. See
:doc:`exporting`.

Next steps
----------

* :doc:`concepts` — how the grid, facades and chaining work
* :doc:`inspector_reference` — every property explained
* :doc:`styles_and_models` — what ships with the plugin
