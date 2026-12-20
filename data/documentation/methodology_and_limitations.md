# Synthetic data methodology and limitations

## Files
- `data/simulated/synthetic_consumer_survey_1000.csv`: 1,000 simulated consumer records.
- `data/simulated/synthetic_conjoint_choices_9000_tasks.csv`: 1,000 simulated respondents x 9 choice tasks x 3 alternatives = 27,000 alternative rows (9,000 choice tasks).
- `data/raw/conjoint_profile_design.csv`: nine illustrative conjoint profiles.
- `documentation/data_dictionary.csv`: field definitions.

## Important disclosure
No real survey responses are included. The respondent-level records and conjoint choices were generated programmatically using a fixed random seed. They are not observations from Indian consumers and must not be represented as survey results, fieldwork, or market estimates.

The Google Forms questionnaire is a proposed instrument only unless it is actually created and fielded. Synthetic records are intended to demonstrate analytical workflows, data validation, exploratory analysis, statistical methods, segmentation and choice-modelling code.

## Data-generating assumptions
The synthetic generator deliberately creates relationships for teaching purposes. Examples include:
- income and activity propensity influencing simulated paid-subscription probability;
- age, income and city-tier variables influencing simulated format preferences;
- price, service format, coaching and flexibility influencing simulated conjoint choices.

Because these relationships are programmed into the generator, they are not discoveries about real consumer behaviour. Statistical tests on this data validate code and demonstrate methods, not real-world hypotheses.

## Sampling and weighting
The demographic mix is illustrative and not population-proportionate. Do not apply population weights or claim national representativeness without reliable external population benchmarks and an appropriate sample design.

## Conjoint design caveat
The nine profiles are a compact illustrative design. Pairwise tasks are constructed by pairing consecutive profiles, with a no-purchase option. This is useful for demonstrating long-format choice data and exploratory modelling. It is not a validated, optimised commercial CBC design. Before interpreting utilities, assess design rank, attribute balance, identification and model convergence. Avoid claiming precise market shares from this design.

## Reproducibility
The generator uses NumPy random seed `20261219`. Running `scripts/generate_synthetic_data.py` recreates the datasets.
