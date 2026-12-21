# Capstone: econbase

`econbase` is a small open-source app you build during Track 3, in place of the
`parcel-tools` practice project. It shows which industries a US county specializes in, using
free data from the Bureau of Labor Statistics (BLS). Any learner can build it, or use this
plan as a model for an app of their own.

You write the code; Claude Code explains it and reviews it. Its built-in Learning output
style suits this: it leaves `TODO(human)` parts for you to write.

## What v0.1.0 does

```text
PS> econbase profile 29095 --year 2023

County 29095, 2023: 371,718 jobs

  Sector                               Jobs     LQ
  Finance and insurance              22,035   1.44
  Professional services              35,840   1.38
  Arts, recreation                    7,116   1.18
  ...
  Transportation, warehousing         8,956   0.57
  Farming, forestry, fishing            532   0.18
  Mining, oil and gas                    23   0.02
```

The location quotient (LQ) compares a sector's share of the county's jobs with its share of
the nation's: (county sector jobs ÷ all county jobs) ÷ (US sector jobs ÷ all US jobs). Above
1, the county has more than its share of that industry, often because it sells to customers
elsewhere.

- `--csv out.csv` saves the table.
- Sectors that BLS withholds to protect a company's figures are listed as withheld, never
  shown as zero.
- Each BLS file is downloaded once and kept in `%USERPROFILE%\.econbase`, outside AppData.

Not in v0.1.0: charts, maps, a web page, or every county at once.

## The data

BLS's Quarterly Census of Employment and Wages (QCEW), with no key or sign-up:

- `https://data.bls.gov/cew/data/api/<year>/a/area/<area>.csv`, once for the county and once
  for the nation, `US000`. A county's area is its 5-digit FIPS code: two digits for the state
  and three for the county. 2025 is the newest full year.
- Each row is one industry and owner. You need two kinds of row:

| Rows | `own_code` | `industry_code` | `agglvl_code`, county / nation |
| --- | --- | --- | --- |
| All covered jobs, one row | `0` | `10` | `70` / `10` |
| Private sectors | `5` | a sector, such as `52` or `31-33` | `74` / `14` |

- `annual_avg_emplvl` is the number of jobs, and a `disclosure_code` of `N` means it was
  withheld.
- `lq_annual_avg_emplvl` is BLS's own location quotient: your answer key. Both totals must
  count all covered jobs; with private jobs only, the results don't match.
- The files have no sector names, so the app needs a small dictionary of them.

BLS describes the [files](https://www.bls.gov/cew/additional-resources/open-data/csv-data-slices.htm),
their [columns](https://www.bls.gov/cew/about-data/downloadable-file-layouts/annual/naics-based-annual-layout.htm)
and the [aggregation levels](https://www.bls.gov/cew/classifications/aggregation/agg-level-titles.htm).

## Build it through Track 3

Track 1 teaches what the first version needs: files (py-08), tests (py-11) and a command-line
tool (py-12).

| Lesson | In `econbase` |
| --- | --- |
| oss-01 | `pyassist new econbase`, then the lesson's steps. |
| oss-02 | The lesson's steps. v0.1.0 needs no packages, so finish with `uv remove rich`. |
| oss-03 | The lesson's steps. Then write `location_quotient` with two tests: an example worked out by hand, and a few sectors checked against BLS's figures. Then print the table from a small sample of the files. |
| oss-04, oss-05 | The license and the README. Its first sentence says what `econbase` shows, and for whom. |
| oss-06 | The changelog. The first release stays 0.1.0, so run the version bump with `--dry-run` only. |
| oss-07 | A private repository on GitHub, and CI. |
| oss-08 | An issue for each idea under **Later**. Then, on a branch, list withheld sectors, with a test row marked `N`, and merge it through a pull request. |
| oss-09 | `pyassist add http` and `pyassist add cli`: `profile` downloads both files, keeps them, and saves a CSV with `--csv`. |
| oss-10 | Package and tag v0.1.0. Check the history, make the repository public, publish the release, and install it from GitHub. |

For the sample in oss-03, open both 2023 files in a browser and save them. A few lines with
the `csv` module keep the rows you need in `tests\data`, so the tests never go online.

## v0.1.0 is done when

- `econbase profile 29095 --year 2023` (Jackson County, Missouri) prints the table above, and
  all 19 sectors match BLS's location quotients
- `econbase profile 29019 --year 2023` (Boone County, Missouri) shows 14 sectors and lists the
  5 BLS withholds: farming, mining, utilities, wholesale trade, and transportation and
  warehousing
- `--csv` saves the table, and a second run downloads nothing
- The tests pass without a network connection, ruff is clean, and CI is green
- v0.1.0 is tagged and released, and in a new folder
  `uv tool install git+https://github.com/<you>/econbase` works

## Later

- `econbase change 29095 2019 2023`: shift-share, which splits a county's job growth into the
  nation's growth, its mix of industries, and its own competitiveness
- Government jobs as lines of their own
- An Excel report, with the `spreadsheets` pattern
- A state or metro area to compare with instead of the nation, and counties by name
