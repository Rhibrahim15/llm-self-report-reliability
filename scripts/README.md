# Scripts

Command-line entry points will be added when the experiment pipeline is implemented.

Planned scripts:
- `run_pilot.py` — execute the approved pilot configuration.
- `run_experiment.py` — run the frozen confirmatory protocol.
- `validate_data.py` — validate collected records.
- `analyse_results.py` — run documented analysis workflows.

Scripts should call reusable functions from `src/selfreport/`. They must not embed secrets or silently change protocol settings.
