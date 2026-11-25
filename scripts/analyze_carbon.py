"""Compare annual NOAA global temperature anomalies with carbon indicators."""

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
from netCDF4 import Dataset, num2date
import numpy as np
from openpyxl import load_workbook

from plot_global_contours import SOURCE, annual_average, area_weights


CARBON = Path("data/raw/carbon")
OUTPUT = Path("outputs")
COLUMNS = (
    ("annual_co2_gt", "Annual CO₂ emissions (GtCO₂/year)"),
    ("cumulative_co2_gt", "Cumulative CO₂ emissions since 1850 (GtCO₂)"),
    ("atmospheric_co2_ppm", "Atmospheric CO₂ (ppm)"),
)


def emissions():
    book = load_workbook(CARBON / "gcb2025.xlsx", read_only=True, data_only=True)
    try:
        rows = iter(book["Historical Budget"].values)
        header = next(row for row in rows if row[0] == "Year")
        fossil = header.index("fossil emissions excluding carbonation")
        land = header.index("land-use change emissions")
        rates = {
            row[0]: (row[fossil] + row[land]) * 3.664
            for row in rows if isinstance(row[0], int) and row[0] >= 1850
        }
    finally:
        book.close()
    years = sorted(rates)
    if years != list(range(1850, max(years) + 1)):
        raise ValueError("The emissions record must be continuous since 1850.")
    cumulative = dict(zip(years, np.cumsum([rates[year] for year in years])))
    return rates, cumulative


def detrend(years, values):
    return values - np.polyval(np.polyfit(years, values, 1), years)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--years", nargs=2, type=int, default=(1980, 2024),
                        metavar=("FIRST", "LAST"))
    parser.add_argument("--temperature", type=Path, default=SOURCE)
    args = parser.parse_args()
    first, last = args.years
    if last - first < 3:
        parser.error("select at least four consecutive years")
    years = np.arange(first, last + 1)
    rates, cumulative = emissions()
    with (CARBON / "co2_annmean_gl.csv").open(newline="", encoding="utf-8-sig") as stream:
        co2 = {int(row["year"]): float(row["mean"]) for row in
               csv.DictReader(line for line in stream if not line.startswith("#"))}
    if missing := set(years) - (rates.keys() & co2.keys()):
        parser.error(f"carbon data unavailable for years {sorted(missing)}")

    with Dataset(args.temperature) as source:
        time = source["time"]
        dates = num2date(time[:], time.units, time.calendar)
        lat = np.asarray(source["lat"][:])
        shape = (lat.size, source["lon"].size)
        weights = area_weights(lat, shape)
        anomalies = np.array([
            np.ma.average(annual_average(source, dates, year), weights=weights)
            for year in years.tolist()
        ])
    predictors = [[series[year] for year in years] for series in (rates, cumulative, co2)]
    if not np.isfinite([anomalies, *predictors]).all():
        raise ValueError("The selected years must have finite values for every series.")

    for folder in ("tables", "figures"):
        (OUTPUT / folder).mkdir(parents=True, exist_ok=True)
    suffix = f"{first}_{last}"
    with (OUTPUT / "tables" / f"carbon_temperature_{suffix}.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.writer(stream)
        writer.writerow(["year", "temperature_anomaly_c", *(key for key, _ in COLUMNS)])
        writer.writerows(zip(years, anomalies, *predictors))

    fig, axes = plt.subplots(len(COLUMNS), 2, figsize=(11, 10), layout="constrained")
    fig.suptitle(f"Global CO₂ and temperature | {first}–{last}", fontsize=18, weight="bold")
    residual_temperature = detrend(years, anomalies)
    results = []
    for (key, label), values, (left, right) in zip(COLUMNS, predictors, axes):
        residual_carbon = detrend(years, values)
        results.append([key, len(years), np.corrcoef(values, anomalies)[0, 1],
                        np.corrcoef(residual_carbon, residual_temperature)[0, 1]])
        for ax, x, y, name, coefficient in (
            (left, values, anomalies, "Raw", results[-1][2]),
            (right, residual_carbon, residual_temperature, "Detrended", results[-1][3]),
        ):
            ax.scatter(x, y, c=years, cmap="viridis", s=24)
            ax.set(title=f"{name} | Pearson r = {coefficient:+.3f}",
                   xlabel=label if ax is left else f"{label} residual",
                   ylabel="Temperature anomaly (°C)" if ax is left else "Temperature residual (°C)")
            ax.grid(alpha=0.2)
    fig.savefig(OUTPUT / "figures" / f"carbon_temperature_{suffix}.png", dpi=165)
    plt.close(fig)
    with (OUTPUT / "tables" / f"carbon_correlations_{suffix}.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.writer(stream)
        writer.writerow(["series", "years", "raw_pearson_r", "linear_detrended_pearson_r"])
        writer.writerows(results)
    for key, count, raw, adjusted in results:
        print(f"{key} (n={count}): raw r={raw:+.3f}, detrended r={adjusted:+.3f}")


if __name__ == "__main__":
    main()
