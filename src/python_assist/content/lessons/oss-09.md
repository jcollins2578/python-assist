+++
id = "oss-09"
track = "open-source"
title = "Features from patterns: data and the web"
minutes = 40
notebooks = ["sqlite", "csv", "json"]
exercise = "oss-09"
+++

Most apps need the same few building blocks: somewhere to keep data, a way to read and write
spreadsheets, and a way to fetch from the web. Python Assist's patterns add each one to your
project as working, tested code, which you then shape to fit. You can also write patterns
of your own.

## Explore

```text
pyassist explore sqlite
pyassist explore csv
pyassist explore json
```

- Query a database live, and see why values go in as parameters.
- Read CSV text with quoted commas, and send values through JSON and back.

## Try it

In `parcel-tools`:

1. `pyassist add` lists every pattern. Add three: `pyassist add sqlite`,
   `pyassist add spreadsheets` and `pyassist add http`. Read each file before you confirm.
2. Run `uv run pytest`: every pattern's tests pass. The http tests run a small web server of
   their own, so they never go online.
3. Change the store's table to hold parcels, and update its tests to match.
4. Start a pattern of your own for a job you do often, such as reading GeoJSON:
   `pyassist patterns --new geojson-io`, then fill in its template and tests.

## Key ideas

- A pattern is a starting point, not a library: once added, the code is yours to change.
- SQLite suits data that one program keeps for itself; a CSV or Excel file suits data
  people open; JSON suits data exchanged with other programs.
- Always pass values to SQL as parameters, and open files with an explicit encoding.
- Code that talks to the network needs timeouts and retries, and tests that do not depend
  on the network being there.
- Each pattern names the packages it needs and adds them with uv: the spreadsheets pattern
  adds openpyxl.

## Practice

```text
pyassist practice oss-09
```

Keep parcels in a SQLite database: create the table, save rows all or nothing, and total
and count them with SQL.

## Check yourself

1. When would you keep data in SQLite rather than a CSV file?
2. Why do the http pattern's tests start their own web server?
