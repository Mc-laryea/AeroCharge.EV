"""AeroCharge.EV V10.10 validation processor.

Reads CFD results and calculates incremental force and net power where
sufficient fields are available. It does not invent missing data.
"""

from pathlib import Path
import pandas as pd

INPUT = Path("experiments/data_templates/V10_10_CFD_RESULTS.csv")
OUTPUT = Path("experiments/data_templates/V10_10_PROCESSED_RESULTS.csv")

def main():
    df = pd.read_csv(INPUT)
    required = {"configuration", "speed_kmh", "velocity_ms", "drag_force_N"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    baseline = (
        df[df["configuration"].eq("baseline")]
        [["speed_kmh", "drag_force_N"]]
        .rename(columns={"drag_force_N": "baseline_drag_force_N"})
    )
    df = df.merge(baseline, on="speed_kmh", how="left")
    df["incremental_force_N"] = df["drag_force_N"] - df["baseline_drag_force_N"]

    if "electrical_power_W" in df.columns:
        df["net_power_W"] = (
            df["electrical_power_W"] - df["incremental_force_N"] * df["velocity_ms"]
        )

    df.to_csv(OUTPUT, index=False)
    print(f"Wrote {OUTPUT}")

if __name__ == "__main__":
    main()
