import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # GeoJSON

    **GeoJSON** is JSON for map features. A `FeatureCollection` holds `Feature`s; each has a
    `geometry` and its `properties`. The standard fixes the coordinates as longitude and
    latitude in WGS 84 (EPSG:4326), longitude first. shapely turns a GeoJSON geometry into a
    shape with `shape()`, and back with `mapping()`. Edit the parcels and watch the table.
    """)
    return


@app.cell
def _(mo):
    try:
        import json

        import shapely
        from pyproj import Geod
        from shapely.geometry import mapping, shape
        from shapely.geometry.polygon import orient
    except ImportError:
        shapely = None
    mo.stop(
        shapely is None,
        mo.callout(
            mo.md(
                "This notebook needs the GIS extra. In Python Assist's folder, run "
                '`uv tool install --editable ".[gis]" --force`, then open it again.'
            ),
            kind="warn",
        ),
    )
    return Geod, json, mapping, orient, shape, shapely


@app.cell
def _(mo):
    text = mo.ui.text_area(
        value="""{
  "type": "FeatureCollection",
  "features": [
    {"type": "Feature",
     "properties": {"parcel_id": "P-0012", "zoning": "R-2"},
     "geometry": {"type": "Polygon", "coordinates": [[
        [-74.7430, 40.2205], [-74.7420, 40.2205], [-74.7420, 40.2212],
        [-74.7430, 40.2212], [-74.7430, 40.2205]]]}},
    {"type": "Feature",
     "properties": {"parcel_id": "P-0013", "zoning": "R-1"},
     "geometry": {"type": "Polygon", "coordinates": [[
        [-74.7420, 40.2205], [-74.7408, 40.2205], [-74.7408, 40.2214],
        [-74.7420, 40.2214], [-74.7420, 40.2205]]]}}
  ]
}""",
        label="GeoJSON",
        full_width=True,
        rows=16,
    )
    text
    return (text,)


@app.cell
def _(Geod, json, mo, shape, text):
    _geod = Geod(ellps="WGS84")
    try:
        collection = json.loads(text.value)
        _rows = []
        for _feature in collection["features"]:
            _shape = shape(_feature["geometry"])
            _rows.append(
                {
                    **_feature["properties"],
                    "area in degrees²": f"{_shape.area:.10f}",
                    "true area, acres": round(
                        abs(_geod.geometry_area_perimeter(_shape)[0]) / 4046.8564, 3
                    ),
                }
            )
        _shown = mo.ui.table(_rows, selection=None)
    except (ValueError, KeyError, TypeError) as _error:
        collection = {"features": []}
        _shown = mo.callout(mo.md(f"Not GeoJSON that can be read: `{_error}`"), kind="warn")
    _shown
    return (collection,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The "area in degrees²" column is what `shape.area` gives for longitude and latitude: a
    meaningless number. Measure on the Earth with `Geod`, as the last column does, or
    reproject to a CRS in feet or metres first.

    ## Writing GeoJSON

    `mapping(shape)` gives the geometry back as a dictionary that `json.dumps` can write.
    Two habits keep files small and standard: round coordinates to 6 decimals, about 10 cm,
    and draw outer rings counter-clockwise (the "right-hand rule"), which `orient` does.
    """)
    return


@app.cell
def _(collection, json, mapping, mo, orient, shape, shapely):
    _shown = mo.md("No features to write.")
    if collection["features"]:
        _first = orient(shape(collection["features"][0]["geometry"]), sign=1.0)
        _rounded = shapely.set_precision(_first, 0.000001)
        _shown = mo.md(f"```json\n{json.dumps(mapping(_rounded))}\n```")
    _shown
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    Finish `to_feature` so it returns a GeoJSON Feature, as a dictionary, for a parcel id,
    a zoning and a shapely shape: `"type": "Feature"`, the geometry from `mapping`, and the
    two values under `properties`.
    """)
    return


@app.cell
def _():
    def to_feature(parcel_id: str, zoning: str, geometry) -> dict:
        """A GeoJSON Feature for one parcel."""
        return {}

    return (to_feature,)


@app.cell
def _(json, mo, shape, shapely, to_feature):
    _square = shapely.box(-74.743, 40.2205, -74.742, 40.2212)
    _feature = to_feature("P-0020", "C-1", _square)
    try:
        _back = json.loads(json.dumps(_feature))
        _ok = (
            _back["type"] == "Feature"
            and _back["properties"] == {"parcel_id": "P-0020", "zoning": "C-1"}
            and shape(_back["geometry"]).equals(_square)
        )
    except (KeyError, TypeError, ValueError, AttributeError):
        _ok = False
    if _ok:
        _message = mo.callout(
            mo.md("Right: a Feature that survives a trip through JSON."), kind="success"
        )
    else:
        _message = mo.callout(mo.md(f"`to_feature` gives `{_feature}` so far."), kind="info")
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - GeoJSON suits small layers and web maps. For big data, a GeoPackage is faster and keeps
      any CRS (`pyassist explore geopackage`).
    - QGIS reads and writes GeoJSON directly, and so does `ogr2ogr`.
    - Never assume a GeoJSON file follows the standard: old files may be in another CRS, with
      a `crs` member the standard has since dropped.
    """)
    return


if __name__ == "__main__":
    app.run()
