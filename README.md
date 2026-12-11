# Survey Imputation and Statistical Bias Correction

A reproducible synthetic survey analytics prototype for audience measurement.

## Method
Generate a population with two demographic groups, age and viewing hours. Simulate unequal inclusion probabilities (0.8 and 0.3), then randomly mask 25% of sampled viewing hours. Compare median, KNN, iterative MICE-style and iterative random forest imputation using RMSE against known masked values. Apply post-stratification weights based on known population group proportions and compare weighted and unweighted estimates with the population mean.

## Run locally
Python 3.11 recommended.
```sh
pip install -r requirements.txt
pytest -q
streamlit run app.py
```

The dashboard supports population size and seed selection, method comparison, bias diagnostics and CSV export.

## Deployment
Streamlit Community Cloud: select this repository, main branch, app.py. No API keys needed.

## Limitations
Synthetic data only; missingness is simulated MCAR and population margins are known. No real survey validation, uncertainty intervals or complex survey design variance estimation. Weighting is not guaranteed to reduce error for every seed. Imputation is evaluated on masked sample entries, not an independent population. Results are illustrative, not production Nielsen metrics.
