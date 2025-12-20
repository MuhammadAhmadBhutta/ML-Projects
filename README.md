# 📚 ML Projects Repository

Welcome to the ML Projects repository!

This repo contains multiple end-to-end machine learning projects, each inside its own folder with clean code, datasets, notebooks, and trained models.

## Currently, the repository includes

- 🐧 **Penguins ML Project** (Classification)
- 🚗 **MPG Prediction Project** (Regression)
- 🏠 **House Price Prediction Project** (Regression)
- 🌍 **GDP Prediction Project** (Regression with Deep Learning)

Each project includes complete implementations with data preprocessing, model training, evaluation, and saved models.

---

## 📂 Repository Structure

```text
ML Projects/
├── Penguins project/
│   ├── data/
│   │   └── penguins.csv
│   ├── models/
│   │   └── penguins_island_model.pkl
│   ├── ml_notebook.ipynb
│   └── README.md
│
├── MPG project/
│   ├── datasets/
│   │   └── mpg_data.csv
│   ├── models/
│   │   └── best_mpg_model_random_forest.pkl
│   ├── mpg_train.ipynb
│   └── README.md
│
├── House price project/
│   ├── datasets/
│   │   └── data.csv
│   ├── models/
│   │   └── best_house_price_model.pkl
│   ├── train_model.ipynb
│   └── README.md
│
├── GDP prediction project/
│   ├── app/
│   │   └── app.py
│   ├── dataset/
│   │   ├── wb_data_imputed.csv
│   │   └── wb_economic_data_2000_2025.csv
│   ├── model/
│   │   ├── best_gdp_rf_model.pkl
│   │   └── best_gdp_ann_model.h5
│   ├── data_scraping.ipynb
│   ├── train_model.ipynb
│   ├── requirements.txt
│   ├── SETUP_GUIDE.md
│   └── README.md
│
└── README.md  ← (Main documentation)
```

---

## 🐧 Penguins ML Project

This project develops a machine learning model to classify penguin islands using the Palmer Penguins dataset.
It includes full preprocessing, model training, evaluation, feature importance, and model saving.

### ⭐ Features

- Load dataset using seaborn & save CSV
- Handle missing values with SimpleImputer
- Encode categorical features using LabelEncoder
- Train/test split
- Train RandomForestClassifier
- Evaluate using accuracy, confusion matrix & classification report
- Feature importance visualization
- Save final model with joblib

### 📊 Missing Value Summary

| Column | Missing |
|--------|---------|
| bill_length_mm | 2 |
| bill_depth_mm | 2 |
| flipper_length_mm | 2 |
| body_mass_g | 2 |
| sex | 11 |

### 🔤 Encoding Summary

| Original | Encoded |
|----------|---------|
| Adelie | 0 |
| Chinstrap | 1 |
| Gentoo | 2 |
| female | 0 |
| male | 1 |
| Biscoe | 0 |
| Dream | 1 |
| Torgersen | 2 |

### 🧪 Model Evaluation

- Confusion matrix
- Classification report
- Heatmap visualization
- Feature importance

### 💾 Model File

`models/penguins_island_model.pkl`

---

## 🚗 MPG Prediction Project

A regression-based ML project to predict vehicle Miles Per Gallon (MPG) using multiple car features.

### ⭐ Goals

- Predict MPG using regression models
- Feature engineering for better accuracy
- Compare multiple algorithms
- Build a clean ML pipeline
- Save the best model

### 🔧 Technologies

- Python 3.x
- pandas, numpy
- scikit-learn
- seaborn, matplotlib
- joblib

### 📁 Dataset Features

- cylinders
- displacement
- horsepower
- weight
- acceleration
- model_year
- origin
- name (used for brand extraction)

### 🛠 Feature Engineering

- Extracted car brand
- Created binary features: sport, wagon, sedan, hatchback
- KNN imputation for missing values
- Standardization
- One-hot encoding
- Full preprocessing pipeline

### 🤖 Models Used

- Linear Regression
- RandomForestRegressor
- GradientBoostingRegressor

### 📈 Evaluation Metrics

- R²
- MAE
- MSE
- RMSE

### 💾 Saved Model

`models/best_mpg_model_random_forest.pkl`

### Example Prediction

```python
import joblib
import pandas as pd

model = joblib.load("models/best_mpg_model_random_forest.pkl")

sample_data = pd.DataFrame([[4, 140, 95, 2400, 15.5, 82, 1, 0, 0, 0]],
                           columns=['cylinders','displacement','horsepower',
                                    'weight','acceleration','model_year',
                                    'is_sport','is_wagon','is_sedan','is_hatchback'])

sample_data['origin'] = 'usa'
sample_data['brand'] = 'ford'

prediction = model.predict(sample_data)
print(f"Predicted MPG: {prediction[0]:.2f}")
```

---

## 🏠 House Price Prediction Project

A comprehensive machine learning pipeline for predicting house prices using multiple regression algorithms.

### ⭐ Features

- Full data preprocessing pipeline with scikit-learn
- StandardScaler for numerical features
- OneHotEncoder for categorical features
- Multiple regression model comparisons
- Automated best model selection based on R² score
- Model persistence with joblib

### 🔧 Technologies

- Python 3.x
- pandas, numpy
- scikit-learn (Pipeline, ColumnTransformer)
- XGBoost, Gradient Boosting
- seaborn, matplotlib
- joblib

### 📊 Dataset

The dataset includes various house features:
- **Numerical**: bedrooms, bathrooms, sqft_living, sqft_lot, floors, sqft_above, sqft_basement, waterfront, view
- **Categorical**: city
- **Target**: price

### 🤖 Models Trained

- Random Forest Regressor
- XGBoost Regressor
- Gradient Boosting Regressor
- Linear Regression

### 📈 Evaluation Metrics

- R² Score (Coefficient of Determination)
- Mean Squared Error (MSE)
- Mean Absolute Error (MAE)

### 💾 Saved Model

`models/best_house_price_model.pkl`

---

## 🌍 GDP Prediction Project

An advanced machine learning project combining World Bank data scraping, preprocessing, and multiple prediction models including both traditional ML and Deep Learning approaches.

### ⭐ Features

- Real-time data scraping from World Bank API
- KNN imputation for handling missing values
- StandardScaler normalization
- One-hot encoding for categorical features
- Multiple model architectures (Random Forest & ANN)
- Interactive Streamlit web application
- Production-ready prediction pipeline
- Comparative model performance analysis

### 🔧 Technologies

- **Data Collection**: wbdata (World Bank API)
- **Data Processing**: pandas, numpy, scikit-learn
- **Machine Learning**: scikit-learn (Random Forest)
- **Deep Learning**: TensorFlow/Keras (ANN)
- **Web Framework**: Streamlit
- **Visualization**: matplotlib
- **Model Persistence**: joblib, h5

### 📊 Dataset

**Countries**: Pakistan, India, UAE, United States, China, Russia, Bangladesh
**Time Period**: 2000-2025

**Features**:
- Year
- Country (one-hot encoded)
- Population
- Inflation Rate (%)
- Unemployment Rate (%)
- Exports (% of GDP)
- Imports (% of GDP)
- Government Spending (% of GDP)

**Target**: GDP (US Dollars)

### 🤖 Models Implemented

**1. Random Forest Regressor**
- 300 decision trees
- Handles non-linear relationships
- Feature importance ranking
- Fast inference time

**2. Artificial Neural Network (ANN)**
- Architecture: 64 → 32 → 1 neurons
- ReLU activation for hidden layers
- Adam optimizer with MSE loss
- Early stopping for regularization
- 200 epochs training

### 📈 Model Evaluation

Models are compared using:
- R² Score (Coefficient of Determination)
- Mean Squared Error (MSE)
- Mean Absolute Error (MAE)

### 💾 Saved Models

- `model/best_gdp_rf_model.pkl` - Random Forest model
- `model/best_gdp_ann_model.h5` - ANN model

### 🚀 Web Application

Interactive Streamlit app for GDP predictions:
```bash
cd "GDP prediction project/app"
streamlit run app.py
```

### 📁 Project Structure

- `data_scraping.ipynb` - World Bank API data collection
- `train_model.ipynb` - Model training and evaluation
- `app/app.py` - Interactive Streamlit web interface
- `dataset/` - Processed datasets (CSV format)
- `model/` - Trained models (pickle & HDF5)
- `requirements.txt` - Python dependencies
- `SETUP_GUIDE.md` - Detailed setup instructions

---

## 🔄 Future Enhancements

- **All Projects**: 
  - Cross-validation implementation
  - Hyperparameter tuning (GridSearchCV, RandomizedSearchCV)
  - Advanced feature engineering and feature selection
  - Model interpretability (SHAP values, LIME)
  - Production deployment using Docker and cloud services
  
- **MPG & House Price Projects**:
  - Web UI for interactive predictions
  - Feature importance visualization
  - Ensemble method combinations

- **GDP Prediction Project**:
  - Real-time data updates
  - Additional economic indicators
  - Forecasting functionality
  - Time series analysis
  - Enhanced visualization dashboards

---

## 📚 Quick Start Guide

### For Any Project

1. **Navigate to the project directory**:
   ```bash
   cd "c:\ML Projects\<project_name>"
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Install dependencies** (if requirements.txt exists):
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the notebook or application**:
   - Jupyter Notebook: Open `.ipynb` files in JupyterLab or Notebook
   - Streamlit App (GDP Project): `streamlit run app/app.py`

---

## 📊 Model Comparison Summary

| Project | Type | Primary Model | R² Score | Status |
|---------|------|---------------|----------|--------|
| 🐧 Penguins | Classification | Random Forest | N/A | ✅ Complete |
| 🚗 MPG | Regression | Random Forest | High | ✅ Complete |
| 🏠 House Price | Regression | Best of 4 models | Varies | ✅ Complete |
| 🌍 GDP Prediction | Regression | RF & ANN | Comparative | ✅ Complete |

---

## 🛠️ Common Technologies Stack

All projects use a modern ML stack:

- **Core ML**: scikit-learn, pandas, numpy
- **Advanced ML**: XGBoost, LightGBM (when applicable)
- **Deep Learning**: TensorFlow/Keras (GDP project)
- **Visualization**: matplotlib, seaborn
- **Web Framework**: Streamlit (GDP project)
- **Data Collection**: wbdata (GDP project)
- **Model Persistence**: joblib, pickle, HDF5

---

## 🎯 Learning Outcomes

By exploring these projects, you'll learn:

✓ **Data Collection & Preprocessing**: Scraping, cleaning, imputation, encoding  
✓ **Model Training**: Training, evaluation, hyperparameter tuning  
✓ **Model Selection**: Comparing algorithms and choosing the best one  
✓ **Feature Engineering**: Creating meaningful features from raw data  
✓ **Visualization**: Creating insightful charts and reports  
✓ **Deployment**: Building interactive web applications  
✓ **Deep Learning**: Building and training neural networks  
✓ **Production Practices**: Model persistence, versioning, and pipelines  

---

## 📝 Project Maintenance

Each project includes:
- Clean, well-commented code
- Comprehensive documentation
- Reproducible results (random_state=42)
- Training notebooks for transparency
- Saved models for inference

---

## 🎥 Watch Related AI & ML Content

👉 **YouTube Channel**: [Code with Bhutta G](https://www.youtube.com/channel/your-channel)

👉 **ML & AI Playlist**: [AI & Data Science Videos](https://www.youtube.com/playlist/your-playlist)

---

## 🤝 Contributing

Contributions are welcome! If you'd like to:
- Add new projects
- Improve existing models
- Fix bugs
- Enhance documentation

Please feel free to create a pull request or open an issue.

---

## 📄 License

This repository is open-source and available for educational purposes.

---

## ❤️ Support & Recognition

⭐ **Star this repository** if you find these projects helpful!

💬 **Share your feedback** - We'd love to hear from you!

📢 **More ML projects coming soon… stay connected!**

---

## 📧 Contact

Created by **Muhammad Ahmad Bhutta**

For questions or suggestions, please reach out through GitHub or the YouTube channel.

---

**Last Updated**: December 2025  
**Repository**: [ML-Projects](https://github.com/MuhammadAhmadBhutta/ML-Projects)  
**Status**: Active & Growing 🚀
