Installation
============

Requirements
------------

* Godot Engine **4.x** (the plugin uses ``@tool`` scripts and editor
  plugins; it was developed against Godot 4)

Steps
-----

1. Copy (or clone) the ``addons/building_generator`` folder into your
   project's ``addons/`` directory::

      your_project/
      └── addons/
          └── building_generator/
              ├── plugin.cfg
              ├── plugin.gd
              ├── scripts/
              ├── models/
              └── ...

2. Open your project in the Godot editor.

3. Go to **Project → Project Settings → Plugins** and enable
   **building_generator**.

4. Two new node types become available in the *Create New Node* dialog:
   **Building** and **Facade**.

Verification
------------

After enabling the plugin, add a ``Building`` node to a 3D scene and then a
``Facade`` as its child. If a wall segment appears in the viewport, the
plugin is working.

.. note::
   A ``Facade`` that is not a child of a ``Building`` shows a configuration
   warning and does not generate any geometry.
