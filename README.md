# Evapotranspiration ML Benchmark (1990-2023)

Chronological benchmark comparing **Random Forest**, **XGBoost**, and **CatBoost** against FAO-56 Penman-Monteith (ET0) and Hargreaves-Samani across four Nigerian agro-ecological zones (**Ibadan**, **Kaduna**, **Port Harcourt**, and **Sokoto**) from **1990 to 2023**.

## Project Structure
- download_data.py and process_data.py: Raw climate ingestion, missing-value handling, and ET0 target/baseline calculation (ET0_PM and ET0_HS).
- src/train_models.py: Chronological split (1990-2016 train, 2017-2023 test) across Temp_Only, Temp_Rad, and Full_Sensors feature sets.
- src/metrics.py: Evaluation metrics (RMSE, MAE, R2).
- src/evaluate_results.py: Summary tables by site, feature set, and algorithm.
- src/generate_plots.py: Benchmark figures saved under reports/figures/.
- models/chronological_benchmark_results.csv: Saved chronological benchmark results.

## Usage (PowerShell)
& "C:\Users\USER\anaconda3\python.exe" process_data.py
& "C:\Users\USER\anaconda3\python.exe" -m src.train_models
& "C:\Users\USER\anaconda3\python.exe" -m src.evaluate_results
& "C:\Users\USER\anaconda3\python.exe" -m src.generate_plots
