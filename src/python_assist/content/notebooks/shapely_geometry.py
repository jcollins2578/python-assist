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
    # Geometry with shapely

    **shapely** works with points, lines and polygons on a flat plane: measure them, grow and
    shrink them, ask how they relate, and combine them. To shapely a coordinate is just a
    number. What a unit means, feet or metres or degrees, comes from the coordinate system
    (next notebook: `pyassist explore crs`). Here every shape is in feet.
    """)
    return


@app.cell
def _(mo):
    try:
        import shapely
        from shapely.geometry import LineString, Point, Polygon, box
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
    return LineString, Point, Polygon, box, shapely


@app.cell
def _(mo, shapely):
    def draw(*shapes, size: int = 320):
        """Draw (geometry, colour) pairs as one picture, with north at the top."""
        geometries = [geometry for geometry, _ in shapes if not geometry.is_empty]
        minx, miny, maxx, maxy = shapely.GeometryCollection(geometries).bounds
        width, height = (maxx - minx) or 1, (maxy - miny) or 1
        pad = max(width, height) * 0.08
        scale = max(width, height) / 120
        parts = []
        for geometry, colour in shapes:
            if geometry.is_empty:
                continue
            try:
                parts.append(geometry.svg(scale, fill_color=colour, opacity=0.6))
            except TypeError:
                parts.append(geometry.svg(scale, stroke_color=colour, opacity=0.9))
        view = f"{minx - pad} {miny - pad} {width + 2 * pad} {height + 2 * pad}"
        flip = f"matrix(1,0,0,-1,0,{miny + maxy})"
        return mo.Html(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
            f'viewBox="{view}"><g transform="{flip}">{"".join(parts)}</g></svg>'
        )

    return (draw,)


@app.cell
def _(LineString, Point, Polygon):
    parcel = Polygon([(0, 0), (260, 0), (260, 180), (120, 240), (0, 200)])
    road = LineString([(-40, -30), (320, -30)])
    well = Point(200, 60)
    return parcel, road, well


@app.cell
def _(mo, parcel, road, well):
    _rows = [
        ("parcel.area", f"{parcel.area:,.0f} square feet, {parcel.area / 43_560:.3f} acres"),
        ("parcel.length", f"{parcel.length:,.1f} feet of boundary"),
        ("parcel.centroid", parcel.centroid.wkt),
        ("parcel.bounds", f"{parcel.bounds}"),
        ("road.length", f"{road.length:,.0f} feet"),
        ("well.distance(road)", f"{well.distance(road):,.0f} feet"),
        ("parcel.is_valid", f"{parcel.is_valid}"),
    ]
    mo.md(
        "| Expression | Result |\n| --- | --- |\n"
        + "\n".join(f"| `{_e}` | {_r} |" for _e, _r in _rows)
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Buffers: grow and shrink

    `buffer(distance)` grows a shape by a distance, and a negative distance shrinks it: the
    area left after a setback from every boundary. `join_style="mitre"` keeps the corners
    square, as a surveyor would. Move the slider.
    """)
    return


@app.cell
def _(mo):
    setback = mo.ui.slider(0, 100, step=5, value=25, label="Setback, feet")
    setback
    return (setback,)


@app.cell
def _(draw, mo, parcel, road, setback, well):
    buildable = parcel.buffer(-setback.value, join_style="mitre")
    mo.hstack(
        [
            draw((parcel, "#9ecae1"), (buildable, "#3182bd"), (road, "#636363"), (well, "#e6550d")),
            mo.md(
                f"Buildable after a {setback.value} ft setback: **{buildable.area:,.0f}** square "
                f"feet, {buildable.area / parcel.area:.0%} of the parcel. "
                f"Is the well inside it? `buildable.contains(well)` is `{buildable.contains(well)}`."
            ),
        ],
        align="center",
    )
    return (buildable,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## How shapes relate

    | Question | Method | True when |
    | --- | --- | --- |
    | Do they meet at all? | `a.intersects(b)` | they share any point |
    | Is b inside a? | `a.contains(b)` | b lies inside a, not just on its edge |
    | Do they only touch? | `a.touches(b)` | they share boundary but no inside; a shared corner counts |
    | Is a inside b? | `a.within(b)` | the reverse of contains |

    And to combine them: `a.union(b)`, `a.intersection(b)`, `a.difference(b)`.

    ## Broken shapes

    A polygon whose boundary crosses itself is **invalid**, and its area cannot be trusted.
    `shapely.make_valid` repairs it, here into two triangles.
    """)
    return


@app.cell
def _(Polygon, draw, mo, shapely):
    _bowtie = Polygon([(0, 0), (10, 10), (10, 0), (0, 10)])
    _fixed = shapely.make_valid(_bowtie)
    mo.hstack(
        [
            draw((_fixed, "#31a354")),
            mo.md(
                f"`bowtie.is_valid` is `{_bowtie.is_valid}`, and its `area` claims "
                f"{_bowtie.area}. `make_valid` gives a `{_fixed.geom_type}` of area {_fixed.area}."
            ),
        ],
        align="center",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    A county rule says no building within 50 feet of the road. Work out
    `near_road`: the part of the parcel within 50 feet of the road. Buffer the road, then
    take its intersection with the parcel.
    """)
    return


@app.cell
def _(Polygon):
    near_road = Polygon()
    return (near_road,)


@app.cell
def _(mo, near_road, parcel, road):
    _expected = parcel.intersection(road.buffer(50)).area
    if near_road.area and abs(near_road.area - _expected) < 1:
        _message = mo.callout(
            mo.md(f"Right: {near_road.area:,.0f} square feet lie within 50 feet of the road."),
            kind="success",
        )
    else:
        _message = mo.callout(
            mo.md("`near_road` is empty so far: try `parcel.intersection(road.buffer(50))`."),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Measure only in a projected coordinate system with known units, never in degrees.
    - Check `is_valid` on shapes you did not draw yourself, and repair with `make_valid`.
    - Shapes read and written as text use WKT: `parcel.wkt`, and `shapely.from_wkt(text)`.
    - QGIS uses the same engine underneath (GEOS), so the answers match.
    """)
    return


if __name__ == "__main__":
    app.run()
