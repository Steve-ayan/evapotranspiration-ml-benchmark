### Benchmark Summary (2017–2023 Test Set)
- **Best Local Model:** CatBoost achieved the lowest RMSE and MAE and highest R² across all four sites:
  - Ibadan: RMSE=0.396, MAE=0.295, R²=0.607
  - Kaduna: RMSE=0.698, MAE=0.503, R²=0.795
  - Port Harcourt: RMSE=0.675, MAE=0.527, R²=0.427
  - Sokoto: RMSE=0.842, MAE=0.643, R²=0.760
- **Cross-Regional Transfer:** Local training outperforms cross-site transfer, with sharp drops when transferring between contrasting climate regimes (such as Sokoto to Ibadan, R²=-6.09).
