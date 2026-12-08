# CENG 463 – Take-Home Midterm (Fall 2026)

Kaan Kılıçoğlu – 300201005

[Public repository](https://github.com/kaan-klcoglu/ceng463-midterm)

## Contents

| Path | Description |
|---|---|
| `01_classification.ipynb` | Questions 1, 2, 4, 5 (Adult Census Income, OpenML `adult` v2) |
| `02_regression.ipynb` | Question 3 (Ames Housing, OpenML ID 42165) |
| `tables/` | All result tables (CSV) written by the notebooks |
| `figures/` | All figures (PNG) written by the notebooks |
| `report/` | LaTeX source (`main.tex`), LaTeX tables, figures, compiled `report.pdf` |
| `requirements.txt` | Pinned package versions |
| `llm_logs/` | LLM conversation logs (see the LLM Usage Disclosure section of the report) |

## Reproduce

The submitted notebooks contain the saved experiment outputs. For a fresh experiment run, copy both notebooks, `requirements.txt`, and the `report/` source directory into a clean working folder. Run the following commands from that folder.

```
pip install -r requirements.txt
jupyter nbconvert --ExecutePreprocessor.timeout=900 --to notebook --execute --inplace 01_classification.ipynb
jupyter nbconvert --ExecutePreprocessor.timeout=900 --to notebook --execute --inplace 02_regression.ipynb
python report/export_assets.py
```

- Internet access is needed on the first run: both datasets are downloaded from OpenML.
- Random seed: 42 everywhere (subsampling, splits, CV shuffling, models, noise, bootstrap).
- Classification split: 6,000 / 2,000 / 2,000 (stratified). Regression split: 876 / 292 / 292.
- The final assessment is in cell 25 of the classification notebook and R10 of the regression notebook. When the final CSVs already exist, the test cells display the saved results.
- Fit and prediction times depend on hardware. The reference classification weights and model selection are stored in `tables/q5_selection_frozen.json`.
- Compile `report/main.tex` from the `report/` folder. Overleaf accepts a ZIP containing `main.tex`, `tables/`, and `figures/` at its root.

## Environment

Python 3.11.5 (Anaconda), NumPy 1.24.3, pandas 2.0.3, SciPy 1.11.1, scikit-learn 1.3.0,
Matplotlib 3.7.2, seaborn 0.12.2, Jupyter Notebook 6.5.4. CPU only.

Hardware: Intel Core i5-12450H (8 cores, 12 logical processors), 15.75 GiB RAM available to Windows, and 64-bit Windows 11 Home Single Language (build 26300).
