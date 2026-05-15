# 📁 Project Structure

A comprehensive guide to the Real-Data project file organization.

## Directory Tree

```
Real-Data/
├── app/
│   └── streamlit_app.py          # Main Streamlit web application
│
├── artifacts/
│   └── models/                    # Pre-trained model artifacts
│
├── config/
│   └── setting.py                 # Configuration and settings
│
├── data/
│   └── data_manager.py            # Data loading and management utilities
│
├── engine/
│   └── scorer.py                  # Scoring and evaluation engine
│
├── features/
│   ├── demand_feature.py          # Demand-related feature engineering
│   ├── feature_engineering.py    # Core feature engineering utilities
│   └── risk_feature.py            # Risk-related feature engineering
│
├── models/
│   ├── demand_model.py            # Demand prediction model
│   └── risk_model.py              # Risk assessment model
│
├── retail/
│   └── pipeline/
│       ├── train_pipelines.py     # Model training pipeline
│       └── inference_pipeline.py  # Model inference pipeline
│
├── main.py                         # Main entry point
├── README.md                       # Project documentation
└── PROJECT_STRUCTURE.md            # This file
```

## Module Description

### 📊 Core Modules

| Module | Files | Purpose |
|--------|-------|---------|
| **app/** | `streamlit_app.py` | User-facing web interface for predictions and visualization |
| **features/** | `demand_feature.py`, `risk_feature.py`, `feature_engineering.py` | Feature extraction and engineering for ML models |
| **models/** | `demand_model.py`, `risk_model.py` | Machine learning models for demand and risk prediction |
| **data/** | `data_manager.py` | Data loading, processing, and management |

### ⚙️ Utility Modules

| Module | Purpose |
|--------|---------|
| **config/** | Application configuration and settings management |
| **engine/** | Model scoring and evaluation functions |
| **artifacts/models/** | Storage for trained model files and weights |

### 🔄 Pipeline Modules

| Module | Purpose |
|--------|---------|
| **retail/pipeline/train_pipelines.py** | End-to-end training pipeline orchestration |
| **retail/pipeline/inference_pipeline.py** | End-to-end inference pipeline for predictions |

## Entry Points

- **`main.py`** - Primary application entry point
- **`app/streamlit_app.py`** - Web application interface

## Key Workflows

1. **Training**: `retail/pipeline/train_pipelines.py` → trains models using features from `features/`
2. **Inference**: `retail/pipeline/inference_pipeline.py` → makes predictions using trained models
3. **Web Interface**: `app/streamlit_app.py` → serves predictions to users

---

*Last updated: 2026-05-05*
