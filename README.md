# Climate Analysis

Read the [global temperature and carbon dioxide report](reports/global_temperature_and_carbon.md) for the figures, results, and methodology.

Set up the project from its root in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
```

## Global land-and-ocean contour maps

The [NOAA GlobalTemp v6.1 gridded product](https://www.ncei.noaa.gov/data/noaa-global-surface-temperature/v6.1/access/gridded/) provides monthly surface temperature anomalies on a 5-degree grid. The NetCDF snapshot in `data/raw/noaa-globaltemp/` covers January 1850 through October 2026.

```powershell
.\.venv\Scripts\python.exe scripts/plot_global_contours.py --years 1980 2024
```

The script uses a day-weighted mean of all 12 monthly anomalies for each grid
cell. It plots the later year's anomaly relative to 1991-2020 and the change
from the earlier year. The filled contours interpolate between grid centers.
Use `--input` to point to a different v6.1 NetCDF snapshot.

## Carbon emissions and temperature

Run from the project root:

```powershell
.\.venv\Scripts\python.exe -B scripts/analyze_carbon.py --years 1980 2024
```

The script uses the same NOAA GlobalTemp annual and area weighting as the
contour maps. It sums fossil emissions (excluding cement carbonation) and
land-use change emissions, converts GtC to GtCO2 using the workbook's factor
of 3.664, and accumulates annual totals starting in 1850. Carbon inputs:

- Global Carbon Project, Supplemental data of Global Carbon Budget 2025,
  Historical Budget sheet, [ICOS workbook](https://meta.icos-cp.eu/objects/qSjPBsV1drZnYdH-yCJMmkGn),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- [NOAA GML annual global marine surface CO2](https://gml.noaa.gov/ccgg/trends/gl_data.html).

Raw files are under `data/raw/carbon/`. The joined data and Pearson
coefficients go in `outputs/tables/`, and scatter plots go in
`outputs/figures/`. Detrended coefficients correlate residuals after
fitting a separate straight line against year to each variable.
These descriptive correlations can retain nonlinear trends and serial
dependence and do not establish attribution.

## Trailing 10-year analysis

Add `--window 10` to either script. For example, `--years 1980 2024`
compares 1971–1980 and 2015–2024 on the maps and calculates rolling carbon
correlations for all complete windows ending within the selected years.
Rolling outputs use the `_10yr` suffix. Missing atmospheric concentration
windows appear as blank CSV cells and are omitted from that correlation.

```powershell
.\.venv\Scripts\python.exe scripts/plot_global_contours.py --years 1980 2024 --window 10
.\.venv\Scripts\python.exe -B scripts/analyze_carbon.py --years 1980 2024 --window 10
```
