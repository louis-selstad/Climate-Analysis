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

The change maps subtract the earlier annual anomaly from the later one in each grid cell. The 2025 global mean was **0.83 °C above 1980** and **1.28 °C above 1850**. These are comparisons between individual years. The 1850 field is reconstructed from sparser observations than the modern fields.

![Global surface temperature change from 1980 to 2024](../outputs/figures/global_contour_change_1980_2024.png)

![Global surface temperature change from 1850 to 2025](../outputs/figures/global_contour_change_1850_2025.png)

## Carbon dioxide and temperature, 1980–2024

Each point represents a calendar year. The left panels use the original values. The right panels use residuals after fitting and subtracting a separate straight-line trend against year for each variable.

![Raw and detrended correlations between temperature and three CO₂ measures](../outputs/figures/carbon_temperature_1980_2024.png)

| CO₂ measure | Raw Pearson r | Detrended Pearson r |
| --- | ---: | ---: |
| Annual emissions | +0.898 | −0.179 |
| Cumulative emissions since 1850 | +0.944 | +0.512 |
| Atmospheric concentration | +0.947 | +0.561 |

The raw correlations reflect the shared long-term rise. After linear detrending, the annual emissions correlation became weakly negative, while cumulative emissions and atmospheric concentration remained positively correlated with temperature. A separate two-sided regression test controlling for calendar year, with autocorrelation-robust standard errors and a three-year lag, gave p-values of **0.00038** for cumulative emissions and **0.00013** for atmospheric concentration. Shared nonlinear trends and other climate influences can still contribute to these associations. The analysis cannot establish causal attribution.

## Trailing 10-year averages

A point labeled 1980 averages the ten annual values from 1971 through 1980, with each year given equal weight. The 2024 endpoint averages 2015–2024. The global mean anomaly rose from **−0.53 °C to +0.38 °C**, a change of **+0.90 °C (+1.62 °F)** using unrounded values.

![Global surface temperature change between 1971–1980 and 2015–2024](../outputs/figures/global_contour_change_1980_2024_10yr.png)

The carbon analysis also averages each indicator over trailing 10-year windows and pairs those averages with the temperature averages. The atmospheric CO₂ series starts in 1979, so its first complete window ends in 1988.

| CO₂ measure | Complete windows | Raw Pearson r | Detrended Pearson r |
| --- | ---: | ---: | ---: |
| Annual emissions averaged over 10 years | 45 | +0.982 | +0.168 |
| Cumulative emissions averaged over 10 years | 45 | +0.996 | +0.803 |
| Atmospheric concentration averaged over 10 years | 37 | +0.995 | +0.826 |

![Correlations using trailing 10-year averages](../outputs/figures/carbon_temperature_1980_2024_10yr.png)

Smoothing reduces year-to-year variation. Adjacent windows share nine years, so the rolling coefficients are descriptive and the window counts cannot be treated as independent sample sizes. The atmospheric comparison also starts later than the emissions comparisons.

[Trailing averages](../outputs/tables/carbon_temperature_1980_2024_10yr.csv) · [Rolling correlation results](../outputs/tables/carbon_correlations_1980_2024_10yr.csv)

## Methods and data

OpenAI ChatGPT Codex assisted in writing and verifying the Python code used for the maps and correlation analysis. [Contour script](../scripts/plot_global_contours.py) · [Correlation script](../scripts/analyze_carbon.py)

- **Temperature.** NOAA GlobalTemp v6.1 combines land air and ocean surface temperatures on a 5° grid. The analysis weights months by days and cells by surface area. All 2,592 cells had values for the mapped years and the two mapped 10-year windows. The contours interpolate between grid centers. [NOAA gridded archive](https://www.ncei.noaa.gov/data/noaa-global-surface-temperature/v6.1/access/gridded/)
- **Emissions.** Global Carbon Project, *Supplemental data of Global Carbon Budget 2025*, Historical Budget sheet. Annual totals combine fossil and industry emissions excluding cement carbonation and land-use change emissions. The calculation converts GtC to GtCO₂ and accumulates emissions starting in 1850. [Source workbook](https://meta.icos-cp.eu/objects/qSjPBsV1drZnYdH-yCJMmkGn) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Atmospheric concentration.** NOAA Global Monitoring Laboratory's annual global marine-surface mean CO₂ in parts per million. [NOAA GML dataset](https://gml.noaa.gov/ccgg/trends/gl_data.html)

[Joined annual data](../outputs/tables/carbon_temperature_1980_2024.csv) · [Correlation results](../outputs/tables/carbon_correlations_1980_2024.csv) · [Reproduction instructions](../README.md)

## References

1. **Global surface temperature.** NOAA National Centers for Environmental Information. *NOAA Global Surface Temperature Dataset (NOAAGlobalTemp), Version 6.1.0*. Monthly gridded NetCDF snapshot spanning January 1850 through October 2026, created November 9, 2026. [Dataset description](https://www.ncei.noaa.gov/products/land-based-station/noaa-global-temp) · [Exact NetCDF file](https://www.ncei.noaa.gov/data/noaa-global-surface-temperature/v6.1/access/gridded/NOAAGlobalTemp_v6.1.0_gridded_s185001_e202610_c20261109T114654.nc)
2. **CO₂ emissions.** Global Carbon Project. *Supplemental data of the Global Carbon Budget 2025*, version 1.0. ICOS Carbon Portal. The analysis uses the Historical Budget worksheet. [Dataset DOI](https://doi.org/10.18160/GCP-2025) · [Exact workbook record](https://meta.icos-cp.eu/objects/qSjPBsV1drZnYdH-yCJMmkGn) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
3. **Carbon budget methods.** Friedlingstein, P., et al. (2026). *Global Carbon Budget 2025*. Earth System Science Data, 18, 3211–3288. [Article and corrigendum](https://doi.org/10.5194/essd-18-3211-2026)
4. **Atmospheric CO₂.** Lan, X., Tans, P., and Thoning, K. W. *Trends in globally averaged CO₂ determined from NOAA Global Monitoring Laboratory measurements*. Annual global marine-surface means. [Dataset DOI](https://doi.org/10.15138/9N0H-ZH07) · [NOAA data and citation](https://gml.noaa.gov/ccgg/trends/gl_data.html)
5. **Mapping and inference software.** The contour script uses Matplotlib Basemap. The separate regression check for the reported p-values used statsmodels with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors. [Basemap documentation](https://matplotlib.org/basemap/stable/) · [statsmodels covariance documentation](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLSResults.get_robustcov_results.html)
6. **AI coding assistance.** OpenAI. *ChatGPT Codex* (used November 2026). Codex assisted in writing and verifying the Python plotting and correlation-analysis code. [OpenAI Codex](https://openai.com/codex/)
