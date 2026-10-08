# V10.10-001 — Baseline CFD Result

## Status
Completed successfully in SimScale with no solver errors.

## Case
- Configuration: baseline vehicle, no duct or turbine
- Vehicle geometry: 500 × 220 × 140 mm
- Reference frontal area: 0.10 m²
- Air density: 1.225 kg/m³
- Vehicle speed: 50 km/h
- Freestream velocity: 13.8889 m/s

## Extracted aerodynamic result
- Drag coefficient, final-100 s: approximately 0.15362
- Reported baseline Cd for the V10.10 results table: 0.1536
- Calculated drag force: approximately 1.815 N
- Reference dynamic-pressure force: approximately 11.82 N

## Supporting result files
The supplied SimScale post-processing package contained:
- Domain.csv
- Inlets.csv
- Outlets.csv
- Walls.csv
- Residuals.csv
- five chart PNGs

A compact statistical summary of those CSVs is stored as:
experiments/data_templates/V10_10_001_OTHER_RESULTS_SUMMARY.csv

## Interpretation
This is the CFD baseline reference for subsequent V10.10 cases. Duct-only, actuator-disk, detailed-rotor, and bypass cases must be compared against this baseline rather than against the earlier analytical assumption of Cd = 0.30.

## Evidence
The five supplied chart images show the corresponding domain/inlet/outlet/wall field histories and residual histories. The original image package was supplied separately during the working session.
