"""AeroCharge.EV V10.1 measurement processor.

Reads V10.1 CSV templates and computes:
- turbine mechanical power
- Cp
- Ct
- gearbox efficiency
- generator electrical power
- generator efficiency

The script intentionally does not invent missing measurements.
Populate the raw CSV files first.
"""

from pathlib import Path
import math
import pandas as pd

RHO_DEFAULT = 1.225
TURBINE_DIAMETER_M = 0.060
AREA = math.pi * TURBINE_DIAMETER_M**2 / 4
RADIUS = TURBINE_DIAMETER_M / 2


def process_turbine(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = [
        "air_speed_mps", "air_density_kg_m3", "turbine_rpm",
        "turbine_torque_Nm"
    ]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    rho = df["air_density_kg_m3"].fillna(RHO_DEFAULT)
    v = df["air_speed_mps"]
    omega = 2 * math.pi * df["turbine_rpm"] / 60
    pt = df["turbine_torque_Nm"] * omega
    pair = 0.5 * rho * AREA * v**3

    df["turbine_mechanical_power_W"] = pt
    df["air_power_W"] = pair
    df["lambda"] = omega * RADIUS / v
    df["Cp"] = pt / pair
    df["Ct"] = df["turbine_torque_Nm"] / (
        0.5 * rho * AREA * RADIUS * v**2
    )
    return df


def process_generator(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = [
        "generator_rpm", "shaft_torque_Nm",
        "generator_voltage_V", "generator_current_A"
    ]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    omega = 2 * math.pi * df["generator_rpm"] / 60
    mechanical = df["shaft_torque_Nm"] * omega
    electrical = df["generator_voltage_V"] * df["generator_current_A"]

    df["generator_mechanical_power_W"] = mechanical
    df["generator_electrical_power_W"] = electrical
    df["generator_efficiency"] = electrical / mechanical
    return df


def process_gearbox(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = [
        "turbine_rpm", "turbine_torque_Nm",
        "generator_rpm", "generator_torque_Nm"
    ]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    wt = 2 * math.pi * df["turbine_rpm"] / 60
    wg = 2 * math.pi * df["generator_rpm"] / 60
    pt = df["turbine_torque_Nm"] * wt
    pg = df["generator_torque_Nm"] * wg

    df["turbine_shaft_power_W"] = pt
    df["generator_shaft_power_W"] = pg
    df["gearbox_efficiency"] = pg / pt
    df["measured_ratio"] = df["generator_rpm"] / df["turbine_rpm"]
    return df


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    data = root / "experiments" / "data_templates"

    print("AeroCharge.EV V10.1 processor")
    print("Populate the CSV templates before running calculations.")
    print(f"Data directory: {data}")
