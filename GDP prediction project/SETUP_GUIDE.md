# GDP Prediction Streamlit App - Setup Guide

## Prerequisites
- Conda installed
- Git (optional)

## Setup Instructions

### 1. Create a new conda environment
```bash
cd "c:\ML Projects\GDP prediction project"
conda create -n gdp-app python=3.10
conda activate gdp-app
```

### 2. Install required packages
```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit app
```bash
streamlit run app/app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## Features
- 📊 Interactive GDP prediction interface
- 🌍 Support for 6 countries (China, India, Pakistan, Russia, UAE, United States)
- 📈 Input economic indicators via sliders and input fields
- 🎯 Real-time predictions using trained Random Forest model
- 💾 Model loaded from `model/best_gdp_rf_model.pkl`

## Project Structure
```
GDP prediction project/
├── app/
│   └── app.py              # Streamlit application
├── dataset/
│   ├── wb_data_imputed.csv
│   └── wb_economic_data_2000_2025.csv
├── model/
│   └── best_gdp_rf_model.pkl
├── train_model.ipynb       # Training notebook
├── data_scraping.ipynb     # Data collection
├── requirements.txt        # Python dependencies
└── README.md
```

## Tips
- Adjust sliders to see how economic indicators affect GDP predictions
- The model was trained on World Bank data from 2000-2025
- Predictions are based on historical patterns in the training data

## Troubleshooting
If you encounter issues:
1. Ensure conda environment is activated: `conda activate gdp-app`
2. Check model file exists: `model/best_gdp_rf_model.pkl`
3. Verify all dependencies are installed: `pip list`
4. Clear Streamlit cache: `streamlit cache clear`
