# 🚗 MPG Prediction Project

## 📋 Overview
This project implements a machine learning solution to predict car fuel efficiency (Miles Per Gallon - MPG) using various vehicle characteristics. The model is built using scikit-learn and employs multiple regression algorithms to find the best performance.

## 🎯 Project Goals
- Predict car fuel efficiency (MPG) using regression models
- Compare performance of different algorithms
- Create a reusable prediction pipeline
- Handle missing values using KNN imputation
- Extract meaningful features from car names

## 🛠️ Technologies Used
- Python 3.x
- Libraries:
  - pandas: Data manipulation and analysis
  - numpy: Numerical computing
  - scikit-learn: Machine learning algorithms
  - seaborn: Data visualization
  - matplotlib: Plotting
  - joblib: Model persistence

## 📊 Dataset
The project uses the classic MPG dataset from seaborn, which includes:
- Features:
  - cylinders: Number of cylinders
  - displacement: Engine displacement
  - horsepower: Engine horsepower
  - weight: Vehicle weight
  - acceleration: Time to accelerate from 0 to 60 mph
  - model_year: Year of manufacture
  - origin: Origin of car
  - name: Vehicle name
- Target:
  - mpg: Miles per gallon

## 🔧 Feature Engineering
1. Extracted car brand from name
2. Created binary features:
   - is_sport: Sports/coupe/turbo cars
   - is_wagon: Station wagons
   - is_sedan: Sedans
   - is_hatchback: Hatchbacks
3. Applied KNN imputation for missing values
4. Standardized numerical features
5. One-hot encoded categorical variables

## 🤖 Models Implemented
- Linear Regression
- Random Forest Regressor
- Gradient Boosting Regressor

## 📈 Model Performance
Models were evaluated using multiple metrics:
- R² Score
- Mean Absolute Error (MAE)
- Root Mean Square Error (RMSE)
- Mean Squared Error (MSE)

## 💾 Model Deployment
The best performing model is saved as a pickle file in the `models` directory:
- File: `best_mpg_model_random_forest.pkl`
- Includes full preprocessing pipeline

## 📁 Project Structure
```
MPG project/
├── datasets/
│   └── mpg_data.csv         # Saved dataset
├── models/
│   └── best_mpg_model_random_forest.pkl  # Saved model
├── mpg_train.ipynb         # Main notebook
└── README.md               # Project documentation
```

## 🚀 Usage
To use the trained model for predictions:

```python
import joblib
import pandas as pd

# Load model
model = joblib.load("models/best_mpg_model_random_forest.pkl")

# Create input data (example)
sample_data = pd.DataFrame([[4, 140, 95, 2400, 15.5, 82, 1, 0, 0, 0]], 
                         columns=['cylinders', 'displacement', 'horsepower', 
                                'weight', 'acceleration', 'model_year',
                                'is_sport', 'is_wagon', 'is_sedan', 'is_hatchback'])
# Add categorical features
sample_data['origin'] = 'usa'
sample_data['brand'] = 'ford'

# Get prediction
prediction = model.predict(sample_data)
print(f"Predicted MPG: {prediction[0]:.2f}")
```

## 🔄 Future Improvements
- Implement cross-validation
- Try more advanced models (XGBoost, LightGBM)
- Add feature importance analysis
- Create a web interface for predictions
- Add more feature engineering techniques
- Implement hyperparameter tuning

## 📝 License
This project is open source and available under the MIT License.

---
Created with ❤️ using Python and Machine Learning

# like this video and subscribe for more content! ok

`And here is the link of channel:`
[Code with Bhutta G](www.youtube.com/@CODEWITHBHUTTAG)

`This is the link of playlist:`
[AI & Data Science videos](https://youtube.com/playlist?list=PLYuotaueOE17B2JdVLWBn_GcAgBJcrY-i&si=hdDPkY0V4C1095FT)