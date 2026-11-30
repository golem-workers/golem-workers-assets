# Pilot budget worksheet
All numbers are synthetic, not a quotation or a payback guarantee.
1. Fill budget-inputs-blank.en.csv with values, evidence, owner and date. See budget-inputs-example.en.csv for the worked example.
2. Copy the values into a copy of example-inputs.json using the same keys; q/r are fractions0..1. tf includes ALL human review and completion of rejected tasks.
3. Run `python3 calculator.py your-inputs.json`; Python3 only, no external packages. Compare with example-results.json.
4. I is economic initial cost; Icash is incremental initial cash payments only. W values labour; r records evidenced cash realization, never revenue alone.
5. Non-positive B gives null payback, not zero months. The task threshold covers positive monthly operation, not recovery of initial cost.
6. Use a consistent tax basis and record the FX date/rate if applicable. Ramp-up, discounting and risks are outside this simple model.
See article.en.md for all formulas and reasoning. sensitivity.en.csv reproduces five scenarios with other inputs held constant.
