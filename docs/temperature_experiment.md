# LLM Temperature Experiment

## Objective

To understand how the temperature setting affects the variability and diversity of large language model responses.

## Model

Gemini model configured in `exercises/temperature_test.py`: `gemini-3.5-flash-lite`.

## Temperature Values

The practical tests these values:

- **0.0** — generally more predictable and focused responses.
- **0.5** — a middle setting balancing predictability and variation.
- **1.0** — generally more varied responses.

Temperature influences response randomness; it does not guarantee identical or different wording on every run.

## Practical

Run the experiment from the repository root:

```powershell
python .\exercises\temperature_test.py
```

The script sends the same prompt at each temperature and prints the generated response.

## Observation

The experiment is designed to compare response wording and style across the configured temperature values. Actual outputs can vary between runs.

## Conclusion

Temperature is a generation setting that influences the diversity of LLM responses. Comparing several values helps illustrate its effect on model output.
