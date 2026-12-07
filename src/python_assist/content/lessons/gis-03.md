+++
id = "gis-03"
track = "gis"
title = "GeoPackages and spatial indexes"
minutes = 45
notebooks = ["geopackage", "spatial-index"]
exercise = "gis-03"
commands = ["gdal-ogrinfo"]
+++

A **GeoPackage** is one file that holds many layers, each with its own CRS, and it is
QGIS's default format. Inside, it is a SQLite database with a few standard tables, so
Python's `sqlite3` can open it. Seeing what is inside makes the tools that read it for you,
and the problems they sometimes hit, much less mysterious.

## Explore

```text
pyassist explore geopackage
pyassist explore spatial-index
```

- Build a small GeoPackage, list its tables, and decode one geometry byte by byte.
- Put thousands of points in parcels, with and without an index, and compare the times.

## Try it

GDAL's `ogrinfo` comes with QGIS and describes any vector file. In PowerShell, with the
version folder of your own QGIS:

```powershell
& "C:\Program Files\QGIS 3.44.10\bin\ogrinfo.exe" -so parcels.gpkg parcels
```

`-so` prints a summary: the geometry type, the number of features, the extent and the CRS.

## Key ideas

- `gpkg_contents` lists the layers, `gpkg_geometry_columns` says which column holds each
  layer's shapes, and `gpkg_spatial_ref_sys` defines the CRSs.
- A stored geometry is a short header (`GP`, flags, the CRS id, an optional envelope)
  followed by WKB, the standard binary form of a shape.
- Attributes are ordinary columns: plain SQL counts and filters them.
- A spatial index (an R-tree) finds the few shapes near a point without reading them all.
  shapely's is `STRtree`; GeoPackages keep one in `rtree_` tables that QGIS and GDAL make.
- For real work, let a library read and write: QGIS, `ogr2ogr`, or `pyogrio` and
  `geopandas` in Python.

## Practice

```text
pyassist practice gis-03
```

Read a GeoPackage with `sqlite3` and shapely alone: list its layers, find each one's CRS,
decode its geometries, and read a whole layer.

## Check yourself

1. Which table tells you the CRS of a layer?
2. Why is a spatial index faster than testing every shape?
