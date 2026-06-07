# 31. Time-Series & Forecasting

> Hierarchy: `31` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 31.1 Forecasting Methods - 31.1.1 Classical & ML · 31.1.2 Components
- 31.2 Practice - 31.2.1 Workflow

---

# 31.1 Forecasting Methods

## 31.1.1 Classical & ML

### 31.1.1.1 Classical methods (ARIMA, ETS)
1. ARIMA / SARIMA.
2. Exponential smoothing (ETS).
3. Stationarity & differencing.
4. ACF / PACF.
5. When classical beats ML.

### 31.1.1.2 ML/DL forecasting
1. Tree-based on lag features (links to 05).
2. RNN/LSTM (links to 12.1.2.1).
3. Transformers / TS foundation models (TimesFM).
4. DeepAR / N-BEATS.
5. Probabilistic forecasting.

## 31.1.2 Components

### 31.1.2.1 Seasonality, trend & stationarity
1. Decomposition (trend/season/residual).
2. Seasonality handling.
3. Stationarity tests.
4. Detrending / transforms.

# 31.2 Practice

## 31.2.1 Workflow

### 31.2.1.1 Features & validation for time-series
1. Lag / rolling / window features.
2. Calendar / holiday features.
3. Time-aware CV - no leakage (links to 02.1.2.2, 02.1.2.3).
4. Forecast metrics (MAPE/SMAPE/MASE) (links to 08.1.1.3).
5. Multi-step horizons.

### 31.2.1.2 Anomaly detection & forecasting at scale
1. Time-series anomaly detection (links to 06.2.2.1).
2. Many-series / global models.
3. Hierarchical / grouped forecasting.
4. Cold-start / new series.
