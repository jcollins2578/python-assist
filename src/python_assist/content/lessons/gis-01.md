+++
id = "gis-01"
track = "gis"
title = "Geometry with shapely"
minutes = 45
notebooks = ["geometry", "geojson"]
exercise = "gis-01"
+++

The GIS pack applies what you have learned to spatial data: parcels, roads, wells, and the
coordinate systems they live in. **shapely** measures and combines shapes; **pyproj**
converts coordinates; both are free, and QGIS uses the same engines underneath.

## Set up the pack

The pack needs two more packages in Python Assist's own environment. In Python Assist's
folder, in your own terminal:

```powershell
uv tool install --editable ".[gis]" --force
```

`.[gis]` means "this project, with its `gis` extra": shapely and pyproj. In your own
projects, add them the usual way: `uv add shapely pyproj`.

## Explore

```text
pyassist explore geometry
pyassist explore geojson
```

- Move the setback slider and watch the buildable area shrink.
- Edit the GeoJSON parcels and compare the area in degrees with the true area.

## Key ideas

- shapely works on a flat plane, and its numbers carry no units. Area and length are in
  the units of the coordinate system: square feet for State Plane feet, meaningless for
  degrees.
- `buffer(distance)` grows a shape; a negative distance shrinks it, as a setback does.
  `join_style="mitre"` keeps corners square.
- `intersects`, `contains`, `touches` and `within` ask how two shapes relate. Two
  parcels that meet at a single corner `touch` too.
- A boundary that crosses itself makes a polygon invalid, and its area wrong. Check
  `is_valid`, and repair with `shapely.make_valid`.
- GeoJSON stores longitude and latitude in WGS 84; `shape()` and `mapping()` convert
  between GeoJSON geometries and shapely shapes.

## Practice

```text
pyassist practice gis-01
```

Measure parcels in acres, cut back a setback, find which parcels share an edge, and repair
a broken one.

## Check yourself

1. Why is `shape.area` meaningless for a polygon in longitude and latitude?
2. Two parcels meet at one corner. Do they `touch`? Are they neighbours along an edge?
