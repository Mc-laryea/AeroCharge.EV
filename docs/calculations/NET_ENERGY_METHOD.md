# Net Vehicle Energy Method

AeroCharge.EV uses net vehicle energy as its primary performance metric.

Baseline energy: E_baseline.

AeroCharge energy: E_AeroCharge.

Recovered electrical energy: E_harvested.

E_net = E_harvested - (E_AeroCharge - E_baseline)

If E_net > 0, recovered energy exceeds the additional propulsion-energy requirement under the tested condition.

If E_net < 0, the aerodynamic/mechanical penalty exceeds recovered energy.

Peak generator power is not sufficient. A system can generate substantial electrical power while simultaneously increasing propulsion power by more than that amount.

The project therefore prioritizes minimum battery energy per unit distance rather than maximum generator output.

At minimum compare baseline, duct-only and duct-plus-turbine configurations.

Regenerative braking remains a separate energy-recovery pathway. AeroCharge should not be assumed to outperform regenerative braking; the interaction must be modeled and measured.