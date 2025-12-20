# 🌍 GDP Prediction Project

## 📋 Overview
This project implements a machine learning solution to predict GDP (Gross Domestic Product) using economic indicators from World Bank data. The project includes data scraping from World Bank API, data preprocessing with imputation and encoding, model training with Random Forest and Deep Learning (ANN), and an interactive Streamlit web application for real-time predictions.

## 🎯 Project Goals
- Scrape historical economic data from World Bank (2000-2025)
- Predict GDP using machine learning models
- Compare performance of different algorithms (Random Forest vs ANN)
- Build an interactive web application for GDP predictions
- Handle missing values using KNN imputation
- Create a production-ready prediction pipeline

## 🛠️ Technologies Used
- **Python 3.x**
- **Data Collection & Processing:**
  - wbdata: World Bank API access
  - pandas: Data manipulation
  - numpy: Numerical computing
  
- **Machine Learning:**
  - scikit-learn: Random Forest and preprocessing
  - TensorFlow/Keras: Deep Learning (ANN)
  - joblib: Model persistence
  
- **Web Application:**
  - Streamlit: Interactive web interface
  - matplotlib: Data visualization

## 📊 Dataset
The project uses World Bank economic data from 2000-2025 for 7 countries:
- Pakistan, India, UAE, United States, China, Russia, Bangladesh

### Features:
- `Year`: Year of data collection
- `Country`: Country name (one-hot encoded)
- `population`: Total population
- `inflation`: Inflation rate (%)
- `unemployment`: Unemployment rate (%)
- `exports`: Exports (% of GDP)
- `imports`: Imports (% of GDP)
- `gov_spending`: Government spending (% of GDP)

### Target:
- `gdp`: Gross Domestic Product (US Dollars)

## 📁 Project Structure
```
GDP prediction project/
├── data_scraping.ipynb              # Data collection from World Bank
├── train_model.ipynb                # Model training and evaluation
├── app/
│   └── app.py                       # Streamlit web application
├── dataset/
│   ├── wb_data_imputed.csv          # Processed dataset
│   └── wb_economic_data_2000_2025.csv
├── model/
│   ├── best_gdp_rf_model.pkl        # Trained Random Forest model
│   └── best_gdp_ann_model.h5        # Trained ANN model (optional)
├── requirements.txt                 # Python dependencies
├── SETUP_GUIDE.md                   # Detailed setup instructions
└── README.md                        # This file
```

## 🔧 Data Processing Pipeline
1. **Data Scraping**: Fetch economic indicators from World Bank API
2. **Data Encoding**: One-hot encode country names
3. **Scaling**: Standardize numeric features using StandardScaler
4. **Imputation**: Handle missing values using KNN imputation
5. **Train-Test Split**: 80-20 split with random_state=42

## 🤖 Models Implemented

### 1. Random Forest Regressor
- 300 decision trees
- Handles non-linear relationships
- Feature importance ranking
- Fast inference time

### 2. Artificial Neural Network (ANN)
- 64 neurons → 32 neurons → 1 output
- ReLU activation for hidden layers
- Adam optimizer with MSE loss
- 200 epochs training with early stopping

### 📈 Model Performance Comparison
Models are evaluated using:
- **R² Score**: Coefficient of determination
- **MSE**: Mean Squared Error
- **MAE**: Mean Absolute Error

## 🚀 How to Run

### 1. Set up environment
```bash
cd "c:\ML Projects\GDP prediction project"
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit app
```bash
streamlit run app/app.py
```

The app will open at `http://localhost:8501`

### 4. To retrain the model
- Open `train_model.ipynb` in Jupyter Notebook
- Run all cells (ensure dataset exists)
- Best model will be saved automatically

### 5. To collect new data
- Open `data_scraping.ipynb`
- Run cells to fetch latest World Bank data (takes ~8 minutes)

## 🎯 Features of the Web Application
- 📊 **Interactive Prediction**: Adjust economic indicators using sliders
- 🌍 **Multi-country Support**: Predict for 6 countries
- 📈 **Real-time Results**: Instant GDP predictions
- 📉 **Formatted Output**: Display GDP in different formats (Billions, Trillions)
- 📋 **Input Summary**: View all input parameters before prediction

## 📊 Dataset Details
- **Records**: 182 (26 years × 7 countries)
- **Features**: 8 (Year + 7 economic indicators)
- **Missing Values**: Imputed using KNN (k=3 neighbors)
- **Encoding**: One-hot encoding for countries
- **Scaling**: StandardScaler for numeric features

## ⚙️ Configuration

### Model Configuration
- Train-test split: 80-20
- Random state: 42
- Random Forest estimators: 300
- KNN neighbors: 3
- Scaling: StandardScaler

## 🔍 Model Training Details
- **Imputation Strategy**: KNN with k=3 neighbors
- **Scaling**: Applied before and after imputation
- **Encoding**: One-hot encoding (drop_first=False)
- **Cross-validation**: Train-test split

## 📝 Notes & Improvements
- Add hyperparameter tuning (GridSearchCV)
- Implement time-series forecasting
- Add feature importance visualization
- Create batch prediction capability
- Add model uncertainty estimates
- Implement SHAP values for interpretability

## 🐛 Troubleshooting

### Issue: Model file not found
- Ensure `train_model.ipynb` has been run completely
- Check `model/` folder exists

### Issue: Data scraping takes too long
- This is normal (8+ minutes) due to API calls
- Result is saved to CSV for future use

### Issue: Streamlit app won't start
- Verify all packages installed: `pip list`
- Clear cache: `streamlit cache clear`
- Check port 8501 is available

## 📚 References
- [World Bank Data API](https://data.worldbank.org/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [TensorFlow/Keras Documentation](https://www.tensorflow.org/)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

## like and subscribe

### watch the more videos on data science & AI

[Code with Bhutta G](https://www.youtube.com/@CODEWITHBHUTTAG)

[AI & Data Science videos](https://youtube.com/playlist?list=PLYuotaueOE17B2JdVLWBn_GcAgBJcrY-i&si=hdDPkY0V4C1095FT)
