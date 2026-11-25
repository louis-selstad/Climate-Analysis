# Global surface temperature and carbon dioxide

The area-weighted global surface temperature was **0.97 °C (1.74 °F) warmer in 2024 than in 1980** in the NOAA GlobalTemp dataset. Over those 45 years, cumulative emissions and atmospheric CO₂ remained positively associated with temperature after linear detrending.

## Global temperature maps

The annual anomalies are relative to NOAA's 1991–2020 baseline. Positive values indicate warmer conditions than the baseline for that location.

| Year | Area-weighted global anomaly |
| --- | ---: |
| 1850 | −0.77 °C |
| 1980 | −0.32 °C |
| 2024 | +0.65 °C |
| 2025 | +0.51 °C |

![2024 global surface temperature anomalies](../outputs/figures/global_contour_2024.png)

![2025 global surface temperature anomalies](../outputs/figures/global_contour_2025.png)

The change maps subtract the earlier annual anomaly from the later one in each grid cell. The 2025 global mean was **0.83 °C above 1980** and **1.28 °C above 1850**. These are comparisons between individual years. The 1850 field is reconstructed from sparser observations than the modern fields.

![Global surface temperature change from 1980 to 2024](../outputs/figures/global_contour_change_1980_2024.png)

![Global surface temperature change from 1980 to 2025](../outputs/figures/global_contour_change_1980_2025.png)

![Global surface temperature change from 1850 to 2025](../outputs/figures/global_contour_change_1850_2025.png)

## Carbon dioxide and temperature, 1980–2024

Each point represents a calendar year. The left panels use the original values. The right panels use residuals after fitting and subtracting a separate straight-line trend against year for each variable.

![Raw and detrended correlations between temperature and three CO₂ measures](../outputs/figures/carbon_temperature_1980_2024.png)

| CO₂ measure | Raw Pearson r | Detrended Pearson r |
| --- | ---: | ---: |
| Annual emissions | +0.898 | −0.179 |
| Cumulative emissions since 1850 | +0.944 | +0.512 |
| Atmospheric concentration | +0.947 | +0.561 |

The raw correlations reflect the shared long-term rise. After linear detrending, the annual emissions correlation became weakly negative, while cumulative emissions and atmospheric concentration remained positively correlated with temperature. A two-sided regression test controlling for calendar year, with autocorrelation-robust standard errors and a three-year lag, gave p-values of **0.00038** for cumulative emissions and **0.00013** for atmospheric concentration. Shared nonlinear trends and other climate influences can still contribute to these associations. The analysis cannot establish causal attribution.

## Methods and data

- **Temperature.** NOAA GlobalTemp v6.1 combines land air and ocean surface temperatures on a 5° grid. The analysis weights months by days and cells by surface area. All 2,592 cells had values for the four mapped years. The contours interpolate between grid centers. [NOAA gridded archive](https://www.ncei.noaa.gov/data/noaa-global-surface-temperature/v6.1/access/gridded/)
- **Emissions.** Global Carbon Project, *Supplemental data of Global Carbon Budget 2025*, Historical Budget sheet. Annual totals combine fossil and industry emissions excluding cement carbonation and land-use change emissions. The calculation converts GtC to GtCO₂ and accumulates emissions starting in 1850. [Source workbook](https://meta.icos-cp.eu/objects/qSjPBsV1drZnYdH-yCJMmkGn) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Atmospheric concentration.** NOAA Global Monitoring Laboratory's annual global marine-surface mean CO₂ in parts per million. [NOAA GML dataset](https://gml.noaa.gov/ccgg/trends/gl_data.html)

[Joined annual data](../outputs/tables/carbon_temperature_1980_2024.csv) · [Correlation results](../outputs/tables/carbon_correlations_1980_2024.csv) · [Reproduction instructions](../README.md)
