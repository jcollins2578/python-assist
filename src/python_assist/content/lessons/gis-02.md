+++
id = "gis-02"
track = "gis"
title = "Coordinate systems with pyproj"
minutes = 40
notebooks = ["crs"]
exercise = "gis-02"
+++

Two numbers mean nothing until you know the **coordinate reference system** (CRS) they
belong to. Most mistakes with spatial data are CRS mistakes: a layer that lands off the
coast of Africa, an area that is four times too big, a pair of numbers read the wrong way
round. pyproj, built on the same PROJ library QGIS uses, names CRSs and converts between
them.

## Explore

```text
pyassist explore crs
```

- Pick a CRS and read its units and where it is meant to be used.
- Swap the order of longitude and latitude and see where Trenton lands.
- Move the latitude slider and watch Web Mercator stretch areas.

## Key ideas

- An **EPSG** code names a CRS: 4326 is longitude and latitude on WGS 84, 3857 is Web
  Mercator, 326xx are UTM zones in metres, and State Plane codes such as 3424 are in feet.
- A geographic CRS is in degrees; a projected one is a flat grid in metres or feet. Measure
  only in a projected CRS made for the area, or on the ellipsoid with `Geod`.
- Always pass `always_xy=True` to `Transformer.from_crs`, so x is longitude and y latitude
  whatever the official axis order says.
- Web Mercator keeps shapes and ruins sizes: at 60° north an area looks four times bigger
  than it is.
- A **datum** fixes the CRS to the Earth. NAD83 and WGS 84 differ by a metre or two; going
  between them can need correction grids, so check the result when accuracy matters.
- Make a `Transformer` once and reuse it.

## Practice

```text
pyassist practice gis-02
```

Convert to Web Mercator, find a point's UTM zone, measure along the Earth, and reproject a
shape.

## Check yourself

1. Why does `always_xy=True` matter for EPSG:4326?
2. In which CRS would you measure the area of a parcel in New Jersey?
