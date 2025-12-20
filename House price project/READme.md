# House Prices Prediction (ML Project)

This project demonstrates a supervised machine learning pipeline to predict house prices. The pipeline includes data loading, exploratory data analysis, preprocessing with scaling and one-hot encoding, training multiple regression models, model evaluation, and saving the best model.

---

## Project Structure

- `train_model.ipynb` - Main Jupyter notebook that includes data loading, preprocessing, model training and evaluation.
- `datasets/data.csv` - Dataset used for training and evaluation.
- `models/` - Folder where the trained best model is saved as `best_house_price_model.pkl`.

---

## Dataset

The dataset includes features typically related to houses such as:

- bedrooms
- bathrooms
- sqft_living
- sqft_lot
- floors
- condition
- sqft_above
- sqft_basement
- city (categorical)
- waterfront
- view

The target variable is `price`.

---

## Preprocessing

- Numerical features are scaled using `StandardScaler`.
- Categorical features (e.g., `city`) are encoded using `OneHotEncoder` (with `handle_unknown='ignore'`).
- `ColumnTransformer` and `Pipeline` are used to combine preprocessing and modeling in a single object.

---

## Models Trained

The notebook trains and compares several regression models:

- Random Forest Regressor
- XGBoost Regressor
- Gradient Boosting Regressor
- Linear Regression

Model performance is evaluated using R², MSE and MAE.

---

## Training & Evaluation

The notebook performs a train/test split with `random_state=42` and `test_size=0.2`, trains each model using a `Pipeline` (preprocessing + model), and prints the performance metrics.

It also selects a best model automatically based on R² (with MSE as tiebreaker), then saves it to `models/best_house_price_model.pkl` using `joblib`.

---

## How to Run

1. Create a Python virtual environment and activate it:

```bash
python -m venv venv
source venv/Scripts/activate  # Windows users: venv\Scripts\activate
```

1. Install dependencies (these can be inferred from the notebook):

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost joblib
```

1. Open and run `train_model.ipynb` in Jupyter Notebook or JupyterLab; or run the cells in the order shown.

4. After training, the best model will be stored in `models/best_house_price_model.pkl`.

---

## Notes & Possible Improvements

- Add hyperparameter tuning (GridSearchCV or RandomizedSearchCV).
- Add feature engineering (interaction terms, polynomial features).
- Improve evaluation using cross-validation and holdout sets.
- Persist pipeline and metadata (encoder categories, feature names) for reproducibility.

---

## Credits

This repository was created by Muhammad Ahmad Bhutta and demonstrates an end-to-end model training approach in a Jupyter notebook.

---

---

## like and subscribe

### watch the more videos on data science & AI

[Code with Bhutta G](https://www.youtube.com/@CODEWITHBHUTTAG)

[AI & Data Science videos](https://youtube.com/playlist?list=PLYuotaueOE17B2JdVLWBn_GcAgBJcrY-i&si=hdDPkY0V4C1095FT)

