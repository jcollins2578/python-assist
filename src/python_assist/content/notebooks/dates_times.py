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
    # Dates and times

    The `datetime` module has `date` for a day, `datetime` for a moment, and `timedelta` for
    a length of time. Turn text into dates as soon as you read it, do the arithmetic on real
    dates, and turn them back into text only to show or save them.
    """)
    return


@app.cell
def _():
    from datetime import UTC, date, datetime, timedelta, timezone

    return UTC, date, datetime, timedelta, timezone


@app.cell
def _(mo):
    deadline = mo.ui.date(value="2027-04-15", label="Deadline")
    today_is = mo.ui.date(value="2026-12-07", label="Today")
    mo.hstack([today_is, deadline], justify="start")
    return deadline, today_is


@app.cell
def _(deadline, mo, timedelta, today_is):
    _left = deadline.value - today_is.value
    _reminder = deadline.value - timedelta(weeks=2)
    mo.md(
        f"`deadline - today` is a `timedelta` of **{_left.days} days**. "
        f"Two weeks before the deadline is `{_reminder.isoformat()}`, a "
        f"{_reminder.strftime('%A')}."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## From text to dates, and back

    `date.fromisoformat` reads the ISO form, `2026-12-07`. For anything else, `strptime` takes
    a format, where `%d` is the day, `%m` the month as a number, `%b` its short name and `%Y`
    the four-digit year. `strftime` uses the same codes to write a date out.
    """)
    return


@app.cell
def _(mo):
    text = mo.ui.text(value="07/12/2026", label="Date as text")
    layout = mo.ui.dropdown(
        options={
            "day/month/year": "%d/%m/%Y",
            "month/day/year": "%m/%d/%Y",
            "7 Dec 2026": "%d %b %Y",
        },
        value="day/month/year",
        label="Written as",
    )
    mo.hstack([text, layout], justify="start")
    return layout, text


@app.cell
def _(datetime, layout, mo, text):
    try:
        _day = datetime.strptime(text.value, layout.value).date()
        _shown = mo.md(
            f"Read as `{_day!r}`: ISO `{_day.isoformat()}`, written out "
            f"`{_day.strftime('%A %d %B %Y')}`."
        )
    except ValueError as _error:
        _shown = mo.callout(mo.md(f"`strptime` could not read it: `{_error}`"), kind="warn")
    _shown
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The same text, `07/12/2026`, is 7 December in most of the world and July 12 in the
    United States. Store dates as ISO text, `2026-12-07`, and the question never comes up.

    ## Time zones

    A `datetime` without a time zone is **naive**: Python cannot tell which moment it is.
    Give saved timestamps a zone, and use UTC to store them.
    """)
    return


@app.cell
def _(UTC, datetime, mo, timedelta, timezone):
    _eastern_winter = timezone(timedelta(hours=-5), "EST")
    _meeting = datetime(2026, 12, 7, 9, 30, tzinfo=_eastern_winter)
    mo.md(
        f"9:30 in New York in winter is `{_meeting.astimezone(UTC).isoformat()}` in UTC. "
        f"A naive `datetime.now()` has `tzinfo` of `{datetime.now().tzinfo}`. "
        "For real places, with summer time, use `zoneinfo.ZoneInfo('America/New_York')`; "
        "on Windows that needs the `tzdata` package (`uv add tzdata`)."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    Finish `days_between` so it gives the number of days from one ISO date text to another,
    such as `days_between("2026-12-07", "2027-01-01")`, which is 25.
    """)
    return


@app.cell
def _():
    def days_between(start: str, end: str) -> int:
        """Days from start to end, both ISO dates such as "2026-12-07"."""
        return 0

    return (days_between,)


@app.cell
def _(days_between, mo):
    if days_between("2026-12-07", "2027-01-01") == 25:
        _message = mo.callout(mo.md("Right: 25 days."), kind="success")
    else:
        _message = mo.callout(
            mo.md("Not yet. Read both with `date.fromisoformat`, subtract, and use `.days`."),
            kind="info",
        )
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Save dates as ISO text, `2026-12-07`, and timestamps in UTC, `2026-12-07T14:30:00+00:00`.
    - Convert to local time only to show a time to a person.
    - Changelogs date each release the ISO way: `## 0.2.0 (2026-12-07)`.
    """)
    return


if __name__ == "__main__":
    app.run()
