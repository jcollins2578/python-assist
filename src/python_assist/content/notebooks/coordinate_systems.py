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
    # Coordinate systems with pyproj

    A coordinate is two numbers. The **coordinate reference system** (CRS) says what they
    mean: degrees of longitude and latitude, or metres or feet on a flat projection of one
    part of the Earth. Each common CRS has an **EPSG** code. **pyproj** describes them and
    converts coordinates between them.
    """)
    return


@app.cell
def _(mo):
    try:
        import shapely
        from pyproj import CRS, Geod, Transformer
        from shapely.geometry import box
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
    TRENTON = (-74.7429, 40.2206)  # longitude, latitude: the order pyproj uses with always_xy
    return CRS, Geod, TRENTON, Transformer, box, shapely


@app.cell
def _(mo):
    code = mo.ui.dropdown(
        options={
            "EPSG:4326, WGS 84 (GPS degrees)": "EPSG:4326",
            "EPSG:3857, Web Mercator (web maps)": "EPSG:3857",
            "EPSG:32618, UTM zone 18N (metres)": "EPSG:32618",
            "EPSG:3424, New Jersey State Plane (US feet)": "EPSG:3424",
        },
        value="EPSG:3424, New Jersey State Plane (US feet)",
        label="Coordinate system",
    )
    code
    return (code,)


@app.cell
def _(CRS, TRENTON, Transformer, code, mo):
    _crs = CRS(code.value)
    _x, _y = Transformer.from_crs("EPSG:4326", _crs, always_xy=True).transform(*TRENTON)
    _units = ", ".join(sorted({axis.unit_name for axis in _crs.axis_info}))
    _rows = [
        ("Name", _crs.name),
        ("Kind", "geographic: degrees" if _crs.is_geographic else "projected: a flat grid"),
        ("Units", _units),
        ("Made for", _crs.area_of_use.name if _crs.area_of_use else "anywhere"),
        ("Trenton City Hall", f"x = {_x:,.4f}, y = {_y:,.4f}"),
    ]
    mo.md("| | |\n| --- | --- |\n" + "\n".join(f"| {_k} | {_v} |" for _k, _v in _rows))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The order trap

    The official definition of EPSG:4326 puts **latitude first**. Many tools, and every
    web map, put **longitude first**. Pass `always_xy=True` to `Transformer.from_crs` and
    pyproj always takes x, then y: longitude, then latitude. Without it:
    """)
    return


@app.cell
def _(TRENTON, Transformer, mo):
    _careful = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
    _strict = Transformer.from_crs("EPSG:4326", "EPSG:3857")
    _good = _careful.transform(*TRENTON)
    _swapped = _strict.transform(*TRENTON)
    mo.md(
        f"- With `always_xy=True`: `{_good[0]:,.0f}, {_good[1]:,.0f}`, which is Trenton.\n"
        f"- Without it, the same two numbers are read as latitude {TRENTON[0]} and longitude "
        f"{TRENTON[1]}: `{_swapped[0]:,.0f}, {_swapped[1]:,.0f}`, a point in Antarctica."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Web Mercator stretches areas

    Web Mercator keeps shapes looking right on screen, and pays for it in size: the farther
    from the equator, the larger everything looks. Measure the same small square at two
    latitudes, flat in EPSG:3857 and on the real Earth with `Geod`.
    """)
    return


@app.cell
def _(mo):
    latitude = mo.ui.slider(0, 80, step=5, value=60, label="Latitude")
    latitude
    return (latitude,)


@app.cell
def _(Geod, Transformer, box, latitude, mo, shapely):
    _square = box(0, latitude.value, 0.01, latitude.value + 0.01)
    _mercator = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
    _flat = shapely.transform(_square, _mercator.transform, interleaved=False).area
    _true = abs(Geod(ellps="WGS84").geometry_area_perimeter(_square)[0])
    mo.md(
        f"A square 0.01° on a side at {latitude.value}°: **{_true:,.0f} m²** on the Earth, "
        f"**{_flat:,.0f} m²** measured in Web Mercator, {_flat / _true:.1f} times too big."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Distances on the Earth

    `Geod` measures along the Earth's curved surface, straight from longitude and latitude,
    with no projection at all.

    ## Try this

    Survey data in New Jersey usually uses State Plane feet, on the NAD83 datum. Set
    `state_plane` to Trenton's position in EPSG:3424, converted **from EPSG:4269**
    (NAD83 degrees), with `always_xy=True`.
    """)
    return


@app.cell
def _(Geod, TRENTON, mo):
    _philadelphia = (-75.1652, 39.9526)
    _metres = Geod(ellps="WGS84").inv(*TRENTON, *_philadelphia)[2]
    mo.md(f"Trenton City Hall to Philadelphia City Hall: **{_metres / 1000:.2f} km**.")
    return


@app.cell
def _():
    state_plane = (0.0, 0.0)
    return (state_plane,)


@app.cell
def _(mo, state_plane):
    if abs(state_plane[0] - 424_299.6) < 1 and abs(state_plane[1] - 505_363.0) < 1:
        _message = mo.callout(mo.md(f"Right: `{state_plane}`, in US feet."), kind="success")
    else:
        _message = mo.callout(
            mo.md(
                'Not yet: `Transformer.from_crs("EPSG:4269", "EPSG:3424", always_xy=True)'
                ".transform(*TRENTON)`."
            ),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Write down the CRS of every file you make, and check it on every file you receive.
    - Measure areas and distances in a projected CRS made for the area (State Plane, UTM), or
      on the ellipsoid with `Geod`; never in Web Mercator or in degrees.
    - Make a `Transformer` once and reuse it: building one is the slow part.
    """)
    return


if __name__ == "__main__":
    app.run()
