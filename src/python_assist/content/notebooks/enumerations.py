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
    # Enums

    When a value must be one of a fixed set, such as a zoning code, plain text invites
    typos: `"R1"`, `"r-1"`, `"R-1 "`. An **enum** names each allowed value once. Anything
    else is refused the moment it comes in, not three functions later.
    """)
    return


@app.cell
def _():
    from enum import Enum, StrEnum, auto

    class Zoning(StrEnum):
        """The zoning codes this county uses."""

        RESIDENTIAL_1 = "R-1"
        RESIDENTIAL_2 = "R-2"
        COMMERCIAL = "C-1"
        AGRICULTURAL = "AG"

    class Status(Enum):
        """Where a parcel is in review. auto() numbers the members for you."""

        NEW = auto()
        IN_REVIEW = auto()
        APPROVED = auto()

    return Enum, Status, StrEnum, Zoning, auto


@app.cell
def _(mo):
    typed = mo.ui.text(value="R-2", label="Zoning code as typed")
    typed
    return (typed,)


@app.cell
def _(Zoning, mo, typed):
    try:
        _zoning = Zoning(typed.value)
        _shown = mo.callout(
            mo.md(
                f"`Zoning({typed.value!r})` is `{_zoning!r}`: name `{_zoning.name}`, value "
                f"`{_zoning.value}`. As a `StrEnum` it is also plain text: "
                f"`{_zoning + ' zone'}`."
            ),
            kind="success",
        )
    except ValueError as _error:
        _shown = mo.callout(mo.md(f"Refused: `ValueError: {_error}`"), kind="warn")
    _shown
    return


@app.cell
def _(Status, Zoning, mo):
    _all = ", ".join(f"`{_z.value}`" for _z in Zoning)
    mo.md(
        f"Loop over an enum to list every choice: {_all}. Members compare by identity: "
        f"`Status.NEW is Status.NEW` is `{Status.NEW is Status.NEW}`, and `Status.NEW.value` "
        f"is `{Status.NEW.value}`. `Zoning['AGRICULTURAL']` looks a member up by its name."
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Deciding with match

    `match` compares a value against cases in turn, and reads well with enums.
    """)
    return


@app.cell
def _(Zoning):
    def lot_rule(zoning: Zoning) -> str:
        match zoning:
            case Zoning.RESIDENTIAL_1 | Zoning.RESIDENTIAL_2:
                return "houses, with setbacks"
            case Zoning.COMMERCIAL:
                return "shops and offices"
            case _:
                return "farming and open land"

    return (lot_rule,)


@app.cell
def _(Zoning, lot_rule, mo):
    mo.md("\n".join(f"- `{_z.value}`: {lot_rule(_z)}" for _z in Zoning))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Try this

    The county adds an industrial zone. Add `INDUSTRIAL = "I-1"` to `Zoning` at the top,
    and give `lot_rule` its own case for it: `"factories and warehouses"`.
    """)
    return


@app.cell
def _(Zoning, lot_rule, mo):
    _industrial = getattr(Zoning, "INDUSTRIAL", None)
    if _industrial is not None and lot_rule(_industrial) == "factories and warehouses":
        _message = mo.callout(mo.md("Right: `I-1` is a zone, with its own rule."), kind="success")
    elif _industrial is not None:
        _message = mo.callout(
            mo.md("`I-1` is in the enum; now give it a case in `lot_rule`."), kind="info"
        )
    else:
        _message = mo.callout(mo.md('Add `INDUSTRIAL = "I-1"` to `Zoning`.'), kind="info")
    _message
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Use it in a project

    - Convert text to an enum where it comes in, from a file or the command line, so the
      rest of the code never sees a bad value.
    - Use `StrEnum` when the values are text that you save or show; it saves and prints as
      its value.
    - Store the value (`"R-1"`) in files and databases, not the name.
    """)
    return


if __name__ == "__main__":
    app.run()
