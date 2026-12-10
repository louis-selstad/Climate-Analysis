"""Plot annual NOAA GlobalTemp land-ocean anomalies with Basemap."""

import argparse
from calendar import monthrange
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
from netCDF4 import Dataset, num2date
import numpy as np


SOURCE = Path("data/raw/noaa-globaltemp/NOAAGlobalTemp_v6.1.0_gridded_s185001_e202610_c20261109T114654.nc")
OUTPUT = Path("outputs/figures")


def annual_average(source, dates, year):
    indices = [i for i, date in enumerate(dates) if date.year == year]
    months = [dates[i].month for i in indices]
    if sorted(months) != list(range(1, 13)):
        raise ValueError(f"{year} does not have all 12 months in {source.filepath()}")
    months_data = np.ma.asarray(source["anom"][indices, 0, :, :], dtype=float)
    weights = [monthrange(year, month)[1] for month in months]
    mean = np.ma.average(months_data, axis=0, weights=weights)
    return np.ma.masked_where(np.ma.getmaskarray(months_data).any(axis=0), mean)


def period_average(source, dates, year, window):
    fields = np.ma.stack([
        annual_average(source, dates, yr) for yr in range(year - window + 1, year + 1)
    ])
    return np.ma.masked_where(np.ma.getmaskarray(fields).any(axis=0), fields.mean(axis=0))


def area_weights(lat, shape):
    return np.broadcast_to(np.cos(np.deg2rad(lat.astype(float)))[:, None], shape)


def plot(lat, lon, field, title, subtitle, label, destination):
    # Close the longitude seam using the average of its neighboring grid centers.
    seam = (field[:, :1] + field[:, -1:]) / 2
    field = np.ma.concatenate((seam, field, seam), axis=1)
    field = np.ma.concatenate((field[:1], field, field[-1:]), axis=0)
    lon, lat = np.meshgrid(np.r_[-180, lon, 180], np.r_[-90, lat, 90])
    finite = field.compressed()
    if not finite.size:
        raise ValueError("No grid cells have valid temperatures")
    bound = max(1, int(np.ceil(np.quantile(abs(finite), 0.98))))
    levels = np.linspace(-bound, bound, 21)
    fig, ax = plt.subplots(figsize=(12, 7), layout="constrained")
    world = Basemap(projection="robin", lon_0=0, resolution="c", ax=ax)
    world.drawmapboundary(fill_color="#edf0f4")
    x, y = world(lon, lat)
    contours = world.contourf(x, y, field, levels=levels, cmap="RdBu_r", extend="both")
    world.drawcoastlines(color="#243347", linewidth=0.4)
    world.drawparallels(np.arange(-60, 90, 30), color="#788596", linewidth=0.3)
    world.drawmeridians(np.arange(-150, 180, 30), color="#788596", linewidth=0.3)
    fig.suptitle(title, fontsize=19, fontweight="bold")
    ax.set_title(subtitle, fontsize=10, pad=12)
    fig.colorbar(contours, ax=ax, orientation="horizontal", shrink=0.65,
                 label=label, ticks=np.linspace(-bound, bound, 5))
    fig.savefig(destination, dpi=180, facecolor="white")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--years", nargs=2, type=int, default=(1980, 2024),
                        metavar=("EARLIER", "LATER"))
    parser.add_argument("--input", type=Path, default=SOURCE)
    parser.add_argument("--window", type=int, choices=(1, 10), default=1)
    args = parser.parse_args()
    earlier, later = args.years
    if earlier >= later:
        parser.error("give comparison years in ascending order")
    with Dataset(args.input) as source:
        time = source["time"]
        dates = num2date(time[:], time.units, time.calendar)
        early = period_average(source, dates, earlier, args.window)
        late = period_average(source, dates, later, args.window)
        lat = np.asarray(source["lat"][:])
        lon = (np.asarray(source["lon"][:]) + 180) % 360 - 180
    order = np.argsort(lon)
    lon = lon[order]
    early, late = early[:, order], late[:, order]
    OUTPUT.mkdir(parents=True, exist_ok=True)
    weights = area_weights(lat, late.shape)
    suffix = "_10yr" if args.window == 10 else ""
    early_label = f"{earlier - 9}–{earlier}" if suffix else str(earlier)
    late_label = f"{later - 9}–{later}" if suffix else str(later)
    mean_anomaly = np.ma.average(late, weights=weights)
    plot(lat, lon, late, f"Global surface temperature anomaly | {late_label}",
         "NOAA GlobalTemp v6.1 | Land and ocean | Relative to 1991–2020\n"
         f"Area-weighted global mean anomaly: {mean_anomaly:+.2f} °C ({mean_anomaly * 1.8:+.2f} °F)",
         "Temperature anomaly (°C)", OUTPUT / f"global_contour_{later}{suffix}.png")
    change = late - early
    mean_change = np.ma.average(change, weights=weights)
    plot(lat, lon, change, f"Global surface temperature change | {earlier} to {later}",
         f"NOAA GlobalTemp v6.1 | Land and ocean | {late_label} minus {early_label}\n"
         f"Area-weighted global mean change: {mean_change:+.2f} °C ({mean_change * 1.8:+.2f} °F)",
         "Temperature change (°C)", OUTPUT / f"global_contour_change_{earlier}_{later}{suffix}.png")
    print(f"{early_label}: {np.ma.average(early, weights=weights):+.6f} °C; "
          f"{late_label}: {mean_anomaly:+.6f} °C; change: {mean_change:+.6f} °C")
    print(f"Valid grid cells: {earlier} {early.count():,}/{early.size:,}; "
          f"{later} {late.count():,}/{late.size:,}; "
          f"comparison {change.count():,}/{late.size:,}")


if __name__ == "__main__":
    main()
