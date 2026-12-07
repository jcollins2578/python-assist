+++
id = "gis-05"
track = "gis"
title = "A QGIS plugin you can test"
minutes = 45
+++

A QGIS plugin is a folder of Python that QGIS loads at start-up: a `metadata.txt`, an
`__init__.py` with a `classFactory` function, and the code that adds menus and does the
work. The `qgis-plugin` pattern adds one to a project, split so that pytest can check
everything except the few lines that need QGIS itself.

## Try it

In `parcel-tools`, the project from Track 3:

1. `pyassist add qgis-plugin` adds `qgis_plugin/parcel_tools_plugin/`: the metadata, a
   thin `plugin.py` that talks to QGIS, and `logic.py`, which does the work with no QGIS
   imports. It also adds tests.
2. `uv run pytest`: the tests read the metadata, check that every file parses as Python
   3.12, and test the logic, all without QGIS.
3. Show QGIS the plugin without copying it: in your own terminal, link the folder into your
   QGIS profile's plugins folder (the command is in the pattern's notes). Restart QGIS, then
   turn the plugin on in Plugins > Manage and Install Plugins.
4. Select a layer and choose the plugin's menu item.
5. Change `logic.py`, run the tests, and reload the plugin with the Plugin Reloader plugin
   instead of restarting QGIS.

## Key ideas

- `metadata.txt` names the plugin, its version and the QGIS versions it supports; QGIS reads
  it before loading any code.
- `classFactory(iface)` is the one function QGIS calls; `initGui` adds the menus and
  `unload` removes them again.
- Keep `plugin.py` thin and `logic.py` plain: the logic gets tests, and survives a move to a
  new QGIS version.
- QGIS's Python cannot `uv add` packages. Stay with the standard library and what QGIS
  ships, or bundle what you need.
- To share a plugin, zip its folder. Publishing on plugins.qgis.org needs an OSGeo account,
  and the repository and tracker links in `metadata.txt`.

## Check yourself

1. Which function does QGIS call to load a plugin?
2. Why does the logic live in a file with no QGIS imports?
