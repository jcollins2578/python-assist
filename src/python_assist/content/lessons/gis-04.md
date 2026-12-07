+++
id = "gis-04"
track = "gis"
title = "PyQGIS: QGIS's own Python"
minutes = 40
commands = ["qgis-process"]
+++

QGIS can be driven from Python, through **PyQGIS**. But QGIS brings its own Python, 3.12
in QGIS 3.40 and 3.44, with the `qgis` modules built for it. Your uv projects run a
different Python and cannot `import qgis`. So PyQGIS code runs inside QGIS, or through
QGIS's command-line tool, and the logic worth testing lives in plain Python next to it.

## Try it

1. In QGIS, open a project with a vector layer and select the layer. Open the Python
   Console with `Ctrl+Alt+P`.
2. Ask about the layer:

   ```python
   layer = iface.activeLayer()
   print(layer.name(), layer.featureCount(), layer.crs().authid())
   for feature in layer.getFeatures():
       print(feature.id(), feature.geometry().area())
       break
   ```

3. Run a Processing tool from Python, and add its result to the map:

   ```python
   import processing

   result = processing.run(
       "native:buffer",
       {"INPUT": layer, "DISTANCE": 10, "OUTPUT": "TEMPORARY_OUTPUT"},
   )
   QgsProject.instance().addMapLayer(result["OUTPUT"])
   ```

4. Run the same tool without opening QGIS, from PowerShell, using the `bin` folder of your
   QGIS version. `--skip-loading-plugins` starts it faster:

   ```powershell
   & "C:\Program Files\QGIS 3.44.10\bin\qgis_process-qgis-ltr.bat" --skip-loading-plugins run native:buffer -- INPUT=parcels.gpkg DISTANCE=10 OUTPUT=buffered.gpkg
   ```

5. Find which Python a `python3` command would run: `Get-Command python3`. On many
   computers with QGIS it is QGIS's own. Keep using `uv run` for your projects.

## Key ideas

- `iface` is the running QGIS: its layers, its map, its menus. `QgsProject.instance()` is
  the open project.
- Areas and lengths from `feature.geometry()` are in the layer's CRS units.
- Every Processing tool has an id such as `native:buffer`; `processing.run` and
  `qgis_process run` both take it, with the same parameter names.
- Keep calculations in plain functions that take ordinary values; the QGIS code then only
  reads layers, calls them, and shows results. That is what makes it testable.
- Code meant for QGIS must stay within Python 3.12, and within the packages QGIS's Python
  has.

## Check yourself

1. Why can't your uv project `import qgis`?
2. What does `qgis_process` let you do that the Python Console does not?
