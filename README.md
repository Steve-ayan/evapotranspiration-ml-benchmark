### Project Description & Key Results
This project benchmarks Random Forest, XGBoost, and CatBoost against the empirical Hargreaves-Samani baseline for estimating daily reference evapotranspiration ($ET_0$) using temperature-only features (`T2M_MAX`, `T2M_MIN`, `DTR`, and `DOY`). It uses 1990–2023 NASA POWER daily climate data across four Nigerian agro-ecological zones—Ibadan, Kaduna, Port Harcourt, and Sokoto—evaluated on a chronological split (1990–2016 training, 2017–2023 testing).

Across all four sites, tree-based models substantially reduce prediction error compared to the Hargreaves-Samani baseline, with **CatBoost** achieving the strongest accuracy:
* **Ibadan:** RMSE drops from `0.687` to `0.396` (**42.3% reduction**), MAE drops from `0.564` to `0.295` (**47.7% reduction**), and $R^2$ improves from `-0.181` to `0.607`.
* **Kaduna:** RMSE drops from `0.962` to `0.698` (**27.5% reduction**), MAE drops from `0.658` to `0.503` (**23.5% reduction**), and $R^2$ improves from `0.610` to `0.795`.
* **Port Harcourt:** RMSE drops from `0.954` to `0.675` (**29.2% reduction**), MAE drops from `0.747` to `0.527` (**29.4% reduction**), and $R^2$ improves from `-0.145` to `0.427`.
* **Sokoto:** RMSE drops from `1.321` to `0.842` (**36.2% reduction**), MAE drops from `0.978` to `0.643` (**34.2% reduction**), and $R^2$ improves from `0.411` to `0.760`.

In cross-regional transfer tests without retraining, models perform best on their home climate zone (`RMSE` `0.396–0.842`) and experience steep accuracy drops when transferred across contrasting climates (such as `Sokoto` → `Ibadan` with `RMSE = 1.683`, $R^2 = -6.086$, or `Port Harcourt` → `Sokoto` with `RMSE = 2.542`, $R^2 = -1.182$). Feature importance analysis shows `DOY` is the top driver in Ibadan (`47.579`), Port Harcourt (`42.751`), and Sokoto (`60.187`), whereas `DTR` leads in Kaduna (`34.667`).

### Methodology, Limitations & Recommendations

#### Methodology
Daily meteorological data from 1990 to 2023 were collected from the NASA POWER database for four Nigerian sites representing distinct agro-ecological zones: **Ibadan**, **Kaduna**, **Port Harcourt**, and **Sokoto**.

To reflect realistic data-scarce operating conditions where full weather station sensors are unavailable, the benchmark restricts model inputs to temperature-based features only:
* Maximum daily temperature (`T2M_MAX`)
* Minimum daily temperature (`T2M_MIN`)
* Diurnal temperature range (`DTR = T2M_MAX - T2M_MIN`)
* Day of year (`DOY`), capturing seasonal radiation and weather cycles

Three tree-based machine learning models—**Random Forest**, **XGBoost**, and **CatBoost**—were trained to estimate daily reference evapotranspiration ($ET_0$) and benchmarked against the empirical **Hargreaves-Samani** equation. To prevent data leakage across time, a strict chronological split was used across all sites:
* **Training set:** 1990–2016
* **Testing set:** 2017–2023

Model performance was evaluated using Root Mean Squared Error (RMSE), Mean Absolute Error (MAE), and the coefficient of determination ($R^2$), alongside percentage error reductions relative to the Hargreaves-Samani baseline. Cross-regional transferability was tested by applying each site's trained CatBoost model directly to the other three sites (2017–2023 test data) without retraining.

#### Limitations
* **Reanalysis vs. ground station data:** The study relies on NASA POWER gridded reanalysis data rather than in-situ weather station measurements. While convenient and consistent over 34 years, satellite/reanalysis data can smooth out local microclimate extremes.
* **Temperature-only inputs:** Excluding wind speed, solar radiation, and relative humidity limits the models' ability to capture rapid weather shifts driven by humidity or Harmattan winds, which partly explains lower $R^2$ values in humid sites like Port Harcourt (`0.427`).
* **Zero-shot cross-regional transfer:** The transferability test applied models directly across contrasting climate zones without fine-tuning or local calibration, resulting in steep error increases (e.g., `Sokoto` → `Ibadan`).

#### Recommendations
* **Use local or climate-matched training:** Do not deploy a temperature-only $ET_0$ model trained in one agro-ecological zone directly in a sharply different zone without retraining on local historical data.
* **Incorporate additional sensors where available:** When solar radiation, wind speed, or humidity records exist, adding them to the feature set should further reduce error—particularly in humid coastal zones like Port Harcourt.
* **Validate against ground stations:** Before using these models for operational irrigation scheduling, future work should validate the predictions against measured lysimeter or ground-based meteorological station records.
