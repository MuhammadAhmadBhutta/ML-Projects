import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

# Set page config
st.set_page_config(
    page_title="GDP Prediction App",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Title and description
st.title("🌍 GDP Prediction Application")
st.markdown("---")
st.write("Predict GDP using machine learning model trained on World Bank economic data")

# Load model
@st.cache_resource
def load_model():
    model_path = os.path.join(os.path.dirname(__file__), "../model/best_gdp_rf_model.pkl")
    try:
        model = joblib.load(model_path)
        return model
    except Exception as e:
        st.error(f"❌ Error loading model: {e}")
        return None

rf_model = load_model()
if rf_model is None:
    st.stop()
else:
    st.success("✅ Model loaded successfully!")

# Available countries
countries = ["China", "India", "Pakistan", "Russia", "UAE", "United States"]

# Country selection on main page
st.sidebar.header("📝 Input Parameters")
st.sidebar.markdown("Enter the economic indicators to predict GDP")

col1, col2, col3 = st.columns(3)
with col1:
    year = st.number_input("Year", min_value=2000, max_value=2050, value=2024, step=1)
with col2:
    selected_country = st.selectbox("Country", countries)
with col3:
    st.write("")  # spacing
    st.write(f"**Selected:** 🌍 {selected_country}")

st.markdown("---")

# Sidebar for input
with st.sidebar:
    st.subheader("Economic Indicators")
    
    population = st.number_input(
        "Population",
        min_value=1000000,
        max_value=2000000000,
        value=100000000,
        step=1000000,
        help="Total population of the country"
    )
    
    inflation = st.slider(
        "Inflation Rate (%)",
        min_value=0.0,
        max_value=50.0,
        value=5.0,
        step=0.1,
        help="Annual inflation rate"
    )
    
    unemployment = st.slider(
        "Unemployment Rate (%)",
        min_value=0.0,
        max_value=50.0,
        value=5.0,
        step=0.1,
        help="Unemployment rate"
    )
    
    exports = st.slider(
        "Exports (% of GDP)",
        min_value=0.0,
        max_value=100.0,
        value=25.0,
        step=0.1,
        help="Exports as percentage of GDP"
    )
    
    imports = st.slider(
        "Imports (% of GDP)",
        min_value=0.0,
        max_value=100.0,
        value=25.0,
        step=0.1,
        help="Imports as percentage of GDP"
    )
    
    gov_spending = st.slider(
        "Government Spending (% of GDP)",
        min_value=0.0,
        max_value=100.0,
        value=20.0,
        step=0.1,
        help="Government spending as percentage of GDP"
    )

# Create feature columns in exact order
feature_columns = ["Year", "population", "inflation", "unemployment", 
                   "exports", "imports", "gov_spending",
                   "Country_China", "Country_India", "Country_Pakistan", 
                   "Country_Russia", "Country_UAE", "Country_United States"]

# Prepare features as list matching the model's expected order
features_list = [
    int(year),
    float(population),
    float(inflation),
    float(unemployment),
    float(exports),
    float(imports),
    float(gov_spending),
    1.0 if selected_country == "China" else 0.0,
    1.0 if selected_country == "India" else 0.0,
    1.0 if selected_country == "Pakistan" else 0.0,
    1.0 if selected_country == "Russia" else 0.0,
    1.0 if selected_country == "UAE" else 0.0,
    1.0 if selected_country == "United States" else 0.0,
]

# Create DataFrame with correct dtypes
X_input = pd.DataFrame([features_list], columns=feature_columns)

# Ensure all columns are float64 for model compatibility
X_input = X_input.astype(np.float64)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 Input Summary")
    
    # Display input in a formatted way
    input_df = pd.DataFrame({
        "Parameter": ["Year", "Country", "Population", "Inflation (%)", 
                     "Unemployment (%)", "Exports (% of GDP)", 
                     "Imports (% of GDP)", "Government Spending (% of GDP)"],
        "Value": [
            year,
            selected_country,
            f"{population:,.0f}",
            f"{inflation:.2f}%",
            f"{unemployment:.2f}%",
            f"{exports:.2f}%",
            f"{imports:.2f}%",
            f"{gov_spending:.2f}%"
        ]
    })
    st.dataframe(input_df, use_container_width=True, hide_index=True)

with col2:
    st.subheader("🎯 Prediction")
    
    # Make prediction
    try:
        prediction = rf_model.predict(X_input)[0]
        
        # Convert to numeric if needed
        prediction = float(prediction)
        
        # Format with M/B/T suffix
        if prediction >= 1e12:
            formatted_short = f"${prediction/1e12:.2f}T"
        elif prediction >= 1e9:
            formatted_short = f"${prediction/1e9:.2f}B"
        elif prediction >= 1e6:
            formatted_short = f"${prediction/1e6:.2f}M"
        else:
            formatted_short = f"${prediction:,.0f}"
        
        # Display metric with formatted value
        st.metric(
            label="Predicted GDP",
            value=formatted_short,
            delta=None
        )
        
        # Additional statistics in different formats
        if prediction >= 1e12:
            formatted_full = f"${prediction/1e12:.2f} Trillion"
        elif prediction >= 1e9:
            formatted_full = f"${prediction/1e9:.2f} Billion"
        elif prediction >= 1e6:
            formatted_full = f"${prediction/1e6:.2f} Million"
        else:
            formatted_full = f"${prediction:,.0f}"
        
        st.markdown(f"""
        **Full Value:**  
        {formatted_full}
        
        **Exact Amount:**  
        ${prediction:,.0f}
        
        **Scientific:**  
        {prediction:.2e}
        """)
        
    except Exception as e:
        st.error(f"❌ Error making prediction: {str(e)}")
        st.write("**Debug Info:**")
        st.write(f"Input shape: {X_input.shape}")
        st.write(f"Input columns: {X_input.columns.tolist()}")
        st.write(f"Input dtypes: {X_input.dtypes.to_dict()}")

# Information section
st.markdown("---")
st.subheader("ℹ️ About This Model")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("**Model Type**  \nRandom Forest Regressor")

with col2:
    st.info("**Training Data**  \nWorld Bank Economic Data (2000-2025)")

with col3:
    st.info("**Target Variable**  \nGDP (US Dollars)")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "<small>GDP Prediction Application | Built with Streamlit</small>"
    "</div>",
    unsafe_allow_html=True
)
