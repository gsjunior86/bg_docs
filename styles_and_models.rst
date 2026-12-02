Styles and Models
=================

Bundled library
---------------

The plugin ships with one style set, under
``addons/building_generator/models/Brazil/art_deco/``:

Regular-floor models
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Model
     - Purpose
   * - ``floor_wall``
     - Plain wall segment
   * - ``short_wall``
     - Shorter wall segment
   * - ``wall_side``
     - Side/edge wall piece
   * - ``window_01`` … ``window_04``
     - Windows; ``window_01``–``window_03`` support misc items
       (shutter, air conditioner, split air conditioner)
   * - ``window_corner_01`` / ``window_corner_02``
     - Corner window pieces
   * - ``balcony_01`` … ``balcony_05``
     - Balconies; ``balcony_01`` supports a split air conditioner misc item
   * - ``mezzanine_01``
     - Mezzanine piece
   * - ``reception_01`` / ``reception_02``
     - Reception fronts
   * - ``shop_01`` … ``shop_03``
     - Shop fronts
   * - ``garage_01``
     - Garage front

Ground-floor models (``_ground/``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* ``entrance_01`` … ``entrance_03`` — building entrances
* ``floor_window_01`` … ``floor_window_03`` — ground-floor windows

Misc items
----------

Defined in ``addons/building_generator/config/misc.json`` per
``country/style/model`` key, each with a list of local positions where the
item is instanced on every column:

* ``shutter``
* ``air_conditioner``
* ``split_air_conditioner``

Other style folders
-------------------

``Germany``, ``Russia`` and ``misc`` folders exist under ``models/`` and
are selectable in the ``country`` enum (``Brazil``, ``Russia``,
``Germany``), ready to receive content of their own.
