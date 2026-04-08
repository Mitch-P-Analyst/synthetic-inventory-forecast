# Synthetic Inventory Demand Forecasting

A time series forecasting project comparing classical statistical and deep learning approaches to predict daily inventory demand. Built with synthetic data to demonstrate end-to-end analytical workflow — from data cleaning through model evaluation — in a reproducible, portfolio-ready structure.

---

## Project Overview

Inventory demand forecasting is a core operations challenge in retail, logistics, and supply chain management. This project models that problem using two approaches:

- **ARIMA** — a classical statistical method well-suited to stationary, interpretable time series
- **LSTM** — a recurrent neural network capable of capturing longer-range temporal dependencies

The goal is to evaluate both approaches on the same synthetic dataset, compare their forecasting performance, and document the tradeoffs between interpretability and predictive power.

---

## Repository Structure

```
synthetic-inventory-forecast/
│
├── data/
│   └── clean_data.csv              # Processed dataset used for modelling (included in repo)
│
├── notebooks/
│   ├── 01_cleaning.ipynb           # Data loading, validation, and preprocessing
│   ├── 02_ARIMA.ipynb              # ARIMA model: stationarity testing, fitting, forecasting
│   └── 03_LSTM.ipynb               # LSTM model: sequence generation, training, evaluation
│
├── src/
│   ├── helper_functions.py         # Custom functions: Plotly chart exports and forecast output helpers
│   └── data_download.py            # Optional: re-download or regenerate synthetic data
│
├── outputs/                        # Visualisation outputs of ARIMA forecasting - HTML & PNG
│   ├── ARIMA_Forecast.html          
│   ├── ARIMA_Forecast.png              
│   ├── Auto_ARIMA_Forecast.html          
│   ├── Auto_ARIMA_Forecast.png             
│   ├── Average_Demand_Forecast.html          
│   └── Average_Demand_Forecast.png             
│
├── .gitignore
├── requirements.txt
└── README.md
```

> **Data:** `clean_data.csv` is included in the repository. `src/data_download.py` is provided for reproducibility if you wish to regenerate the synthetic dataset independently.

---

## Methodology

### 1. Data Cleaning (`01_cleaning.ipynb`)
- Load raw synthetic demand data
- Parse and normalize date column to datetime
- Handle missing values and validate data types
- Export clean dataset to `data/clean_data.csv`

### 2. ARIMA Modelling (`02_ARIMA.ipynb`)
- Construct univariate daily demand series
- Test for stationarity (ADF test) and apply differencing as needed
- Select model order via ACF/PACF analysis
- Train/Test split: 80/20
- Fit ARIMA model and generate rolling forecasts
- Evaluate with MAE, RMSE, and residual diagnostics
- Fit AUTO ARIMA model and generate rolling forecasts
- Evaluate with MAE, RMSE, and residual diagnostics

### 3. LSTM Modelling (`03_LSTM.ipynb`)
- Generate supervised learning sequences from the time series
- Train/Test split: 80/20
- Sliding Window: 60-lag lookback to capture approximately two months of daily demand history
- Build and train a multivariate LSTM network
    - Layers
        - LSTM (64)
        - LSTM (64)
        - Dense (128)
        - Dropout (0.2) to reduce overfitting during training
        - Dense (1)
    - Hyperparameters
        - Loss (MAE)
        - Epochs (50)
        - Batches (32)
        - Val split (0.1)
- Evaluate forecast accuracy and compare against ARIMA baseline

---

## Data Source

[Retail Store Inventory Forecasting Dataset — Kaggle (Anirudh Chauhan)](https://www.kaggle.com/datasets/anirudhchauhan/retail-store-inventory-forecasting-dataset)

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.12 | Core language |
| pandas | Data manipulation |
| statsmodels | ARIMA modelling |
| TensorFlow / Keras | LSTM modelling |
| Plotly Express | Interactive visualisations |
| scikit-learn | Preprocessing and evaluation metrics |
| Jupyter / VS Code | Development environment |

---

## Setup

```bash
# Clone the repository
git clone https://github.com/Mitch-P-Analyst/synthetic-inventory-forecast.git
cd synthetic-inventory-forecast

# Install dependencies
pip install -r requirements.txt

# Launch notebooks
jupyter notebook
```

> **Note:** Run notebooks in order (`01 → 02 → 03`). Notebook 02 and 03 both depend on `clean_data.csv` produced by notebook 01.

---

## Results

Both models converged to the mean of their respective targets, consistent with the absence of exploitable temporal signal in the synthetic data.

**Note on comparability:** ARIMA was applied to the daily mean demand series (averaged across all SKUs per day, mean ≈ 141.49), while the LSTM was applied to individual daily demand records (mean ≈ 140.65). Both targets share the same mean but differ in variance — the averaged series is considerably smoother, which directly inflates ARIMA's apparent metric advantage. The figures below should be interpreted in that context, not as a direct head-to-head comparison.

| Model | Target Granularity | MAE | RMSE | vs Naive |
|---|---|---|---|---|
| Naive mean (ARIMA baseline) | Daily mean (per-SKU avg) | 8.46 | 10.57 | — |
| ARIMA (0,0,0) | Daily mean (per-SKU avg) | 8.49 | 10.60 | +0.03 MAE |
| Auto ARIMA | Daily mean (per-SKU avg) | 8.49 | 10.60 | +0.03 MAE |
| Naive mean (LSTM baseline) | Individual rows | 88.61 | 108.35 | — |
| LSTM | Individual rows | 86.17 | 111.37 | −2.44 MAE, +3.02 RMSE |

ARIMA selected order `(0,0,0)`, mathematically equivalent to a naive mean forecast, confirming no statistically significant autocorrelation structure in the series. 

The LSTM showed marginal MAE improvement over its naive baseline but higher RMSE, indicating it occasionally produced larger errors than simply predicting the mean. Neither model demonstrated meaningful predictive skill beyond the baseline.

This outcome is consistent with the synthetic data generating process: demand was simulated without a meaningful relationship between features and the target, leaving no exploitable temporal signal for either model to learn.

---

## Key Learnings

- **Data generating process determines model ceiling.** When the underlying data contains no real temporal structure, neither classical nor deep learning models can manufacture signal. Diagnosing this early — through autocorrelation analysis and a naive baseline — avoids wasted modelling effort.
- **Naive baselines are essential.** Computing naive mean metrics alongside model metrics made it immediately clear that neither model was adding value — a check that should always precede model interpretation.
- **Target granularity affects metrics significantly.** Averaging a noisy series before modelling dramatically reduces variance and produces artificially low error scores. Ensuring both models operate on the same target distribution is a prerequisite for any meaningful comparison.
- **ARIMA and LSTM tradeoffs are context-dependent.** ARIMA is interpretable and efficient for stationary series with clear autocorrelation structure; LSTM offers flexibility for complex, nonlinear patterns but requires sufficient data and signal to justify the added complexity.
- **Synthetic data has limits.** This project would be extended meaningfully by replacing the synthetic target with real inventory or sales data where demand is genuinely influenced by time, seasonality, or promotional activity. A natural extension would be applying per-SKU models to real inventory data with engineered seasonal and promotional features.

---

## Author

**Mitchell Palmer**  
Data Analyst | Squamish, BC  
[GitHub](https://github.com/Mitch-P-Analyst/) · [LinkedIn](https://linkedin.com/in/mitchell-j-r-palmer/) · [Data Portfolio](https://mitchelljrpalmer.com)

---

## License

This project is for portfolio and educational purposes. Synthetic data only, no proprietary or sensitive information is included.
