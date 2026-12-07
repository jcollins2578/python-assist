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
    # A small web API

    An **API** is a set of URLs that other programs call. Each one pairs a **method** with a
    path: `GET /parcels` lists parcels, `POST /parcels` adds one, `DELETE /parcels/P-0012`
    removes one. Below is a whole parcel API in the standard library, running on this
    computer, and a form to call it.
    """)
    return


@app.cell
def _():
    import json
    import threading
    import urllib.error
    import urllib.request
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    return BaseHTTPRequestHandler, ThreadingHTTPServer, json, threading, urllib


@app.cell
def _(BaseHTTPRequestHandler, json):
    parcels: dict[str, dict] = {
        "P-0012": {"parcel_id": "P-0012", "acres": 3.75, "zoning": "R-2"},
        "P-0013": {"parcel_id": "P-0013", "acres": 0.4, "zoning": "R-1"},
    }

    class ParcelAPI(BaseHTTPRequestHandler):
        """GET, POST and DELETE on /parcels."""

        def do_GET(self) -> None:
            if self.path == "/parcels":
                self.reply(200, list(parcels.values()))
            elif self.path.removeprefix("/parcels/") in parcels:
                self.reply(200, parcels[self.path.removeprefix("/parcels/")])
            else:
                self.reply(404, {"error": f"nothing at {self.path}"})

        def do_POST(self) -> None:
            if self.path != "/parcels":
                return self.reply(404, {"error": f"cannot add at {self.path}"})
            length = int(self.headers.get("Content-Length", 0))
            try:
                new = json.loads(self.rfile.read(length) or b"null")
                parcel = {
                    "parcel_id": str(new["parcel_id"]),
                    "acres": float(new["acres"]),
                    "zoning": str(new.get("zoning", "unzoned")),
                }
            except (ValueError, TypeError, KeyError) as error:
                return self.reply(400, {"error": f"send parcel_id and acres as JSON ({error!r})"})
            if parcel["parcel_id"] in parcels:
                return self.reply(409, {"error": f"{parcel['parcel_id']} is already there"})
            parcels[parcel["parcel_id"]] = parcel
            self.reply(201, parcel)

        def do_DELETE(self) -> None:
            removed = parcels.pop(self.path.removeprefix("/parcels/"), None)
            if removed is None:
                return self.reply(404, {"error": f"nothing at {self.path}"})
            self.reply(204, None)

        def reply(self, status: int, data: object) -> None:
            body = b"" if status == 204 else json.dumps(data).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args) -> None:
            """Stay quiet."""

    return ParcelAPI, parcels


@app.cell
def _(ParcelAPI, ThreadingHTTPServer, json, threading, urllib):
    server = ThreadingHTTPServer(("127.0.0.1", 0), ParcelAPI)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    BASE = f"http://127.0.0.1:{server.server_address[1]}"
    # Straight to this computer: no proxy in between.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def call(method: str, path: str, body: str = "") -> tuple[int, object]:
        """Send one request to the API and give back the status and the JSON reply."""
        request = urllib.request.Request(
            BASE + path,
            data=body.encode("utf-8") if body else None,
            method=method,
            headers={"Content-Type": "application/json"},
        )
        try:
            with opener.open(request, timeout=5) as response:
                text = response.read().decode("utf-8")
                return response.status, json.loads(text) if text else None
        except urllib.error.HTTPError as error:
            with error:
                return error.code, json.loads(error.read() or b"null")

    return BASE, call, opener, server


@app.cell
def _(mo):
    method = mo.ui.dropdown(options=["GET", "POST", "DELETE"], value="POST", label="Method")
    path = mo.ui.text(value="/parcels", label="Path")
    body = mo.ui.text_area(
        value='{"parcel_id": "P-0020", "acres": 1.2, "zoning": "C-1"}', label="JSON body (POST)"
    )
    send = mo.ui.run_button(label="Send")
    mo.vstack([mo.hstack([method, path, send], justify="start"), body])
    return body, method, path, send


@app.cell
def _(body, call, json, method, mo, path, send):
    if send.value:
        _status, _data = call(
            method.value, path.value, body.value if method.value == "POST" else ""
        )
        _shown = mo.md(
            f"`{method.value} {path.value}` gave status **{_status}**\n\n"
            f"```json\n{json.dumps(_data, indent=2)}\n```"
        )
    else:
        _status, _data = call("GET", "/parcels")
        _shown = mo.md(
            f"Press **Send** to call the API. `GET /parcels` now gives status {_status}:\n\n"
            f"```json\n{json.dumps(_data, indent=2)}\n```"
        )
    _shown
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The status codes an API answers with

    | Code | Means | Here |
    | --- | --- | --- |
    | 200 OK | here is what you asked for | `GET` |
    | 201 Created | added; the body is the new item | `POST` |
    | 204 No Content | done, nothing to send back | `DELETE` |
    | 400 Bad Request | the request itself is wrong | `POST` without acres |
    | 404 Not Found | no such path or item | `GET /parcels/P-9999` |
    | 409 Conflict | it clashes with what is there | `POST` an id twice |

    Try each one: send the same `POST` twice, leave out `acres`, delete a parcel and then
    get it.

    ## Try this

    Add a route to `ParcelAPI`: `GET /zonings` gives the number of parcels with each zoning,
    such as `{"R-1": 1, "R-2": 1}`.
    """)
    return


@app.cell
def _(call, mo, parcels):
    _status, _data = call("GET", "/zonings")
    _expected: dict[str, int] = {}
    for _parcel in parcels.values():
        _expected[_parcel["zoning"]] = _expected.get(_parcel["zoning"], 0) + 1
    if _status == 200 and _data == _expected:
        _message = mo.callout(mo.md(f"Right: `GET /zonings` gives `{_data}`."), kind="success")
    else:
        _message = mo.callout(
            mo.md(f"`GET /zonings` gives status {_status}. Add the route to `do_GET`."), kind="info"
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    The standard library's server is for learning and small tools on your own computer.
    For a real service, use a framework that does the routing, the JSON and the checking for
    you, such as FastAPI:

    ```python
    from fastapi import FastAPI

    app = FastAPI()


    @app.get("/parcels/{parcel_id}")
    def get_parcel(parcel_id: str) -> dict:
        return {"parcel_id": parcel_id}
    ```

    `uv add fastapi uvicorn`, then `uv run uvicorn module:app --reload`. Its type hints become
    the API's checks and its documentation page.
    """)
    return


if __name__ == "__main__":
    app.run()
