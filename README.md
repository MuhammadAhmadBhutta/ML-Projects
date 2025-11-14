# 📚 ML Projects Repository

Welcome to the ML Projects repository!

This repo contains multiple end-to-end machine learning projects, each inside its own folder with clean code, datasets, notebooks, and trained models.

## Currently, the repository includes

- 🐧 **Penguins ML Project** (Classification)
- 🚗 **MPG Prediction Project** (Regression)

More ML projects will be added soon — stay tuned!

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

## 🔄 Future Enhancements

- Cross-validation
- More algorithms (XGBoost, LightGBM)
- Hyperparameter tuning
- Web UI for predictions
- More feature engineering
- Feature importance charts

---

## 🎥 Watch Related AI & ML Content

👉 **YouTube Channel**: [Code with Bhutta G](https://www.youtube.com/channel/your-channel)

👉 **ML & AI Playlist**: [AI & Data Science Videos](https://www.youtube.com/playlist/your-playlist)

---

## ❤️ Contribute & Support

⭐ **Star this repository** if you find these projects helpful!

📢 **More ML projects coming soon… stay connected!**
