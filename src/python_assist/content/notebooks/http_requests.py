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
    # HTTP requests

    Web services answer **requests**: you ask for a URL, and get back a status code, some
    headers, and a body, very often JSON. The standard library's `urllib.request` does it
    with nothing to install. So that this works offline, the notebook starts a small parcel
    service of its own on this computer and asks it questions.
    """)
    return


@app.cell
def _():
    import json
    import threading
    import time
    import urllib.error
    import urllib.parse
    import urllib.request
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    PARCELS = {
        "P-0012": {"parcel_id": "P-0012", "acres": 3.75, "zoning": "R-2"},
        "P-0013": {"parcel_id": "P-0013", "acres": 0.4, "zoning": "R-1"},
        "P-0014": {"parcel_id": "P-0014", "acres": 12.0, "zoning": "AG"},
        "P-0016": {"parcel_id": "P-0016", "acres": 2.25, "zoning": "R-2"},
    }

    class ParcelService(BaseHTTPRequestHandler):
        """A tiny web service: /parcels, /parcels?zoning=R-2, /parcels/<id>, and /slow."""

        def do_GET(self) -> None:
            url = urllib.parse.urlsplit(self.path)
            query = urllib.parse.parse_qs(url.query)
            parcel_id = url.path.removeprefix("/parcels/")
            if url.path == "/parcels":
                zoning = query.get("zoning", [None])[0]
                self.reply(200, [p for p in PARCELS.values() if zoning in (None, p["zoning"])])
            elif parcel_id in PARCELS:
                self.reply(200, PARCELS[parcel_id])
            elif url.path == "/slow":
                time.sleep(3)
                self.reply(200, {"finally": True})
            else:
                self.reply(404, {"error": f"nothing at {url.path}"})

        def reply(self, status: int, data: object) -> None:
            body = json.dumps(data).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args) -> None:
            """Stay quiet."""

    server = ThreadingHTTPServer(("127.0.0.1", 0), ParcelService)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    BASE = f"http://127.0.0.1:{server.server_address[1]}"
    # Straight to this computer: no proxy in between.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    return (
        BASE,
        BaseHTTPRequestHandler,
        PARCELS,
        ParcelService,
        ThreadingHTTPServer,
        json,
        opener,
        server,
        threading,
        time,
        urllib,
    )


@app.cell
def _(BASE, json, opener, urllib):
    def fetch(path: str, timeout: float = 5) -> tuple[int, str, object]:
        """Ask the service for path; give back the status, the content type and the JSON."""
        try:
            with opener.open(BASE + path, timeout=timeout) as response:
                return (
                    response.status,
                    response.headers["Content-Type"],
                    json.loads(response.read().decode("utf-8")),
                )
        except urllib.error.HTTPError as error:
            with error:
                return error.code, error.headers["Content-Type"], json.loads(error.read())

    return (fetch,)


@app.cell
def _(mo):
    path = mo.ui.dropdown(
        options=[
            "/parcels",
            "/parcels?zoning=R-2",
            "/parcels/P-0014",
            "/parcels/P-9999",
            "/slow",
        ],
        value="/parcels?zoning=R-2",
        label="GET",
    )
    path
    return (path,)


@app.cell
def _(BASE, fetch, json, mo, path, urllib):
    try:
        _status, _type, _data = fetch(path.value, timeout=1)
        _shown = mo.md(
            f"`GET {BASE}{path.value}`\n\nStatus **{_status}**, content type `{_type}`\n\n"
            f"```json\n{json.dumps(_data, indent=2)}\n```"
        )
    except (TimeoutError, urllib.error.URLError):
        _shown = mo.callout(
            mo.md("No answer within the 1-second timeout, so the request gave up."), kind="warn"
        )
    _shown
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Reading the answer

    - The **status** says how it went: 200 OK, 404 Not Found, 500 a problem on the server.
      `urllib` raises `HTTPError` for 400 and above; its body often explains the problem.
    - The **headers** describe the body: `Content-Type: application/json` means JSON.
    - **Query parameters**, the part after `?`, filter or page the results. Build them with
      `urllib.parse.urlencode({"zoning": "R-2"})`, which escapes spaces and symbols for you.
    - Always pass a `timeout`: without one, a request to a server that never answers waits
      forever. Choose `/slow` to see one give up.

    ## Try this

    Finish `parcels_in` so it asks for `/parcels` with the zoning as a query parameter,
    built with `urlencode`, and returns the ids of the parcels it gets back.
    """)
    return


@app.cell
def _(fetch, urllib):
    def parcels_in(zoning: str) -> list[str]:
        """The ids of the parcels with this zoning, asked of the service."""
        query = urllib.parse.urlencode({})  # put the zoning in this dictionary
        status, content_type, parcels = fetch(f"/parcels?{query}")
        return []  # give back the parcel_id of each parcel instead

    return (parcels_in,)


@app.cell
def _(mo, parcels_in):
    if parcels_in("R-2") == ["P-0012", "P-0016"] and parcels_in("AG") == ["P-0014"]:
        _message = mo.callout(mo.md("Right: the service did the filtering."), kind="success")
    else:
        _message = mo.callout(
            mo.md(
                f"`parcels_in('R-2')` gives `{parcels_in('R-2')}`; expected `['P-0012', 'P-0016']`."
            ),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - `pyassist add http` adds a tested `fetch_json` that retries when a server is busy.
    - For sessions, authentication or many requests, the third-party `httpx` package is
      friendlier: `uv add httpx`.
    - Read a service's terms and rate limits, send a `User-Agent` that names your program,
      and keep API keys in the environment (lesson pair-05).
    """)
    return


if __name__ == "__main__":
    app.run()
