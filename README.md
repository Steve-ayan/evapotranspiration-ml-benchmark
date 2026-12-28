### Project Description & Key Results
This project benchmarks Random Forest, XGBoost, and CatBoost against the empirical Hargreaves-Samani baseline for estimating daily reference evapotranspiration ($ET_0$) using temperature-only features (`T2M_MAX`, `T2M_MIN`, `DTR`, and `DOY`). It uses 1990–2023 NASA POWER daily climate data across four Nigerian agro-ecological zones—Ibadan, Kaduna, Port Harcourt, and Sokoto—evaluated on a chronological split (1990–2016 training, 2017–2023 testing).

Across all four sites, tree-based models substantially reduce prediction error compared to the Hargreaves-Samani baseline, with **CatBoost** achieving the strongest accuracy:
* **Ibadan:** RMSE drops from `0.687` to `0.396` (**42.3% reduction**), MAE drops from `0.564` to `0.295` (**47.7% reduction**), and $R^2$ improves from `-0.181` to `0.607`.
* **Kaduna:** RMSE drops from `0.962` to `0.698` (**27.5% reduction**), MAE drops from `0.658` to `0.503` (**23.5% reduction**), and $R^2$ improves from `0.610` to `0.795`.
* **Port Harcourt:** RMSE drops from `0.954` to `0.675` (**29.2% reduction**), MAE drops from `0.747` to `0.527` (**29.4% reduction**), and $R^2$ improves from `-0.145` to `0.427`.
* **Sokoto:** RMSE drops from `1.321` to `0.842` (**36.2% reduction**), MAE drops from `0.978` to `0.643` (**34.2% reduction**), and $R^2$ improves from `0.411` to `0.760`.

In cross-regional transfer tests without retraining, models perform best on their home climate zone (`RMSE` `0.396–0.842`) and experience steep accuracy drops when transferred across contrasting climates (such as `Sokoto` → `Ibadan` with `RMSE = 1.683`, $R^2 = -6.086$, or `Port Harcourt` → `Sokoto` with `RMSE = 2.542`, $R^2 = -1.182$). Feature importance analysis shows `DOY` is the top driver in Ibadan (`47.579`), Port Harcourt (`42.751`), and Sokoto (`60.187`), whereas `DTR` leads in Kaduna (`34.667`).
