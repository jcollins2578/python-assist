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
    # Spatial indexes

    Which parcel is each address point in? Testing every point against every parcel takes
    points times parcels tests: a million points and a hundred thousand parcels is a hundred
    billion. A **spatial index** (an R-tree) first finds the few parcels whose bounding boxes
    could hold the point, and tests only those. shapely's is `STRtree`.
    """)
    return


@app.cell
def _(mo):
    try:
        import numpy
        import shapely
        from shapely import STRtree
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
    return STRtree, numpy, shapely


@app.cell
def _(mo):
    side = mo.ui.slider(10, 60, step=10, value=20, label="Parcels per side of the grid")
    points = mo.ui.slider(1000, 20000, step=1000, value=4000, label="Address points")
    mo.hstack([side, points], justify="start")
    return points, side


@app.cell
def _(numpy, points, shapely, side):
    import time

    parcels = shapely.box(
        *numpy.meshgrid(numpy.arange(side.value), numpy.arange(side.value)),
        *numpy.meshgrid(numpy.arange(1, side.value + 1), numpy.arange(1, side.value + 1)),
    ).ravel()
    _random = numpy.random.default_rng(7)
    addresses = shapely.points(_random.uniform(0, side.value, size=(points.value, 2)))
    return addresses, parcels, time


@app.cell
def _(STRtree, addresses, mo, numpy, parcels, shapely, time):
    _start = time.perf_counter()
    _every = numpy.array([shapely.contains(_parcel, addresses).sum() for _parcel in parcels])
    _slow = time.perf_counter() - _start

    _start = time.perf_counter()
    tree = STRtree(parcels)
    _point_index, _parcel_index = tree.query(addresses, predicate="within")
    _indexed = numpy.bincount(_parcel_index, minlength=len(parcels))
    _fast = time.perf_counter() - _start

    mo.md(
        f"{len(addresses):,} points in {len(parcels):,} parcels.\n\n"
        f"- Every point against every parcel: **{_slow * 1000:.0f} ms**, "
        f"{len(addresses) * len(parcels):,} tests.\n"
        f"- With an `STRtree`, building it included: **{_fast * 1000:.0f} ms**.\n\n"
        f"Same answer both ways: `{bool((_every == _indexed).all())}`. The busiest parcel has "
        f"{_indexed.max()} points."
    )
    return (tree,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## What the tree answers

    - `tree.query(geometry)` gives the indexes of the shapes whose bounding boxes meet it:
      fast, but only candidates.
    - `tree.query(geometry, predicate="intersects")` tests the candidates for real.
    - Pass many geometries at once, as above, and it returns two arrays: which input, and
      which shape in the tree.
    - `tree.nearest(geometry)` gives the index of the closest shape.

    ## Try this

    A new address falls outside every parcel, at x = 25.3, y = 12.7 on a grid of 20. Set
    `closest` to the index of the nearest parcel, using `tree.nearest`.
    """)
    return


@app.cell
def _():
    closest = -1
    return (closest,)


@app.cell
def _(closest, mo, parcels, shapely, side):
    _point = shapely.Point(25.3, 12.7)
    _distances = shapely.distance(parcels, _point)
    _expected = int(_distances.argmin())
    if side.value != 20:
        _message = mo.callout(
            mo.md("Set the grid back to 20 parcels per side for this task."), kind="info"
        )
    elif closest == _expected:
        _message = mo.callout(
            mo.md(f"Right: parcel {closest}, {_distances[_expected]:.1f} units away."),
            kind="success",
        )
    else:
        _message = mo.callout(
            mo.md("Not yet: `closest = int(tree.nearest(shapely.Point(25.3, 12.7)))`."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Build the tree once and query it many times; building is the slow part.
    - QGIS and GeoPackages use the same idea: a layer with a spatial index answers "what is
      here?" without reading the whole file.
    - In SQL databases with PostGIS, the same job is done by a GiST index on the geometry
      column.
    """)
    return


if __name__ == "__main__":
    app.run()
