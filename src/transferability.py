import os
import pandas as pd
from catboost import CatBoostRegressor
from src.metrics import evaluate_predictions

PROCESSED_DIR = os.path.join("data", "processed")
OUTPUT_PATH = os.path.join("models", "transferability_results.csv")

FEATURES = [
    "T2M_MAX",
    "T2M_MIN",
    "Delta_T",
    "RH2M",
    "ALLSKY_SFC_SW_DWN",
    "WS2M",
    "DOY",
]

NORTH_SITES = ["Sokoto", "Kaduna"]
SOUTH_SITES = ["Ibadan", "Port_Harcourt"]


def load_site_data():
    sites = {}
    for site in NORTH_SITES + SOUTH_SITES:
        path = os.path.join(PROCESSED_DIR, f"{site}_processed.csv")
        df = pd.read_csv(path)
        df["Delta_T"] = df["T2M_MAX"] - df["T2M_MIN"]
        sites[site] = df
    return sites


def run_transferability():
    sites = load_site_data()
    north_train = pd.concat([sites[s] for s in NORTH_SITES], ignore_index=True)
    south_train = pd.concat([sites[s] for s in SOUTH_SITES], ignore_index=True)

    experiments = [
        ("North_to_South", north_train, SOUTH_SITES),
        ("South_to_North", south_train, NORTH_SITES),
    ]

    rows = []
    for direction, train_df, test_sites in experiments:
        model = CatBoostRegressor(
            iterations=100,
            random_seed=42,
            verbose=0,
            train_dir=os.path.join("models", "catboost_transfer_logs"),
        )
        model.fit(train_df[FEATURES], train_df["ET0_PM"])

        for test_site in test_sites:
            preds = model.predict(sites[test_site][FEATURES])
            metrics = evaluate_predictions(sites[test_site]["ET0_PM"], preds)
            row = {
                "Direction": direction,
                "Test_Site": test_site,
                "Model": "CatBoost",
                "Feature_Set": "Full_Sensors",
                **metrics,
            }
            rows.append(row)
            print(
                f"{direction:14s} | Test: {test_site:13s} | "
                f"RMSE: {metrics['RMSE']:.4f} | MAE: {metrics['MAE']:.4f} | R2: {metrics['R2']:.4f}"
            )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    results_df = pd.DataFrame(rows)
    results_df.to_csv(OUTPUT_PATH, index=False)
    print(f"\nSaved transferability results -> {OUTPUT_PATH}")


if __name__ == "__main__":
    run_transferability()
