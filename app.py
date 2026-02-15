import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from model_helper import TravelModelHelper
import warnings
warnings.filterwarnings("ignore")

import streamlit as st

page_bg_image = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://cdn.pixabay.com/photo/2022/10/09/20/16/globe-7510104_1280.jpg");
    background-size: cover;
}


</style>
"""

st.markdown(page_bg_image, unsafe_allow_html=True)


# Set page config
st.set_page_config(page_title="Travel Package Prediction", layout="wide")




# Set style
sns.set_style("whitegrid")
plt.style.use('seaborn-v0_8-darkgrid')

# Initialize session state
if 'model' not in st.session_state:
    st.session_state.model = None
    st.session_state.df = None
    st.session_state.accuracies = None

# Load model and data
@st.cache_resource
def load_model():
    model_helper = TravelModelHelper("travel_dataset.csv")
    df = model_helper.load_data()
    model_helper.prepare_features()
    accuracies = model_helper.train_models()
    return model_helper, df, accuracies

# Title

st.title("Welcome to the Travel Wellness Package Prediction System")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.title("Navigation")
    page = st.radio("Select a Page:", ["Home", "EDA", "Predictions", "Dataset"])

# Load model on startup
try:
    model_helper, df, accuracies = load_model()
    st.session_state.model = model_helper
    st.session_state.df = df
    st.session_state.accuracies = accuracies
except Exception as e:
    st.error(f"Error loading model: {e}")

# HOME PAGE
if page == "Home":
    st.markdown("""
<h1 style='color:white;'>

<p style='font-size:18px; color:white;'>
The Travel Wellness Package Prediction System is an intelligent machine learning 
application designed to analyze customer characteristics and predict the likelihood 
of purchasing a travel wellness package.
</p>

<hr style='border:1px solid rgba(255,255,255,0.3);'>

<h3 style='color:Black;'>Purpose of the System</h3>
<p style='color:white;'>
This system evaluates demographics, travel behavior, income level, and engagement 
metrics to generate accurate purchase predictions.
</p>

<h3 style='color:Black;'>Key Features</h3>
<ul style='color:white; font-size:16px;'>
<li>Exploratory Data Analysis (EDA)</li>
<li>Customer Purchase Prediction</li>
<li>Dataset Insights</li>
<li>Performance Monitoring</li>
</ul>

<h3 style='color:Black;'>Business Benefits</h3>
<ul style='color:white; font-size:16px;'>
<li>Improves marketing targeting precision</li>
<li>Enhances customer segmentation strategy</li>
<li>Reduces promotional costs</li>
<li>Supports data-driven decisions</li>
</ul>
""", unsafe_allow_html=True)



    
    # Model details are kept private. The app focuses on customer capability predictions only.

# EDA PAGE
elif page == "EDA":
    st.header("📊 Exploratory Data Analysis")
    
    if st.session_state.df is not None:
        eda_type = st.radio("Select EDA Type:", ["Univariate", "Bivariate", "Multivariate"])
        
        # UNIVARIATE ANALYSIS
        if eda_type == "Univariate":
            st.subheader("Univariate Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("### Age Distribution")
                fig, ax = plt.subplots(figsize=(8, 5))
                sns.histplot(data=st.session_state.df, x='Age', kde=True, ax=ax, bins=20)
                ax.set_title('Age Distribution')
                st.pyplot(fig)
            
            with col2:
                st.write("### Product Taken Distribution")
                fig, ax = plt.subplots(figsize=(8, 5))
                sns.countplot(data=st.session_state.df, x='ProdTaken', ax=ax, palette='Set2')
                ax.set_title('Product Purchase Distribution')
                ax.set_xlabel('Product Taken (0=No, 1=Yes)')
                st.pyplot(fig)
            
            # Additional univariate plots
            col3, col4 = st.columns(2)
            
            with col3:
                st.write("### Monthly Income Distribution")
                fig, ax = plt.subplots(figsize=(8, 5))
                sns.histplot(data=st.session_state.df, x='MonthlyIncome', kde=True, ax=ax, bins=20)
                ax.set_title('Monthly Income Distribution')
                st.pyplot(fig)
            
            with col4:
                st.write("### City Tier Distribution")
                fig, ax = plt.subplots(figsize=(8, 5))
                sns.countplot(data=st.session_state.df, x='CityTier', ax=ax, palette='viridis')
                ax.set_title('City Tier Distribution')
                st.pyplot(fig)
        
        # BIVARIATE ANALYSIS
        elif eda_type == "Bivariate":
            st.subheader("Bivariate Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("### Conversion Rate by Product Pitched")
                fig, ax = plt.subplots(figsize=(8, 5))
                sns.barplot(data=st.session_state.df, x='ProductPitched', y='ProdTaken', ci=None, 
                           palette='viridis', ax=ax)
                ax.set_title('Conversion Rate by Product Pitched')
                ax.set_ylabel('Purchase Probability')
                st.pyplot(fig)
            
            with col2:
                st.write("### Conversion Rate by Marital Status")
                fig, ax = plt.subplots(figsize=(8, 5))
                sns.barplot(data=st.session_state.df, x='MaritalStatus', y='ProdTaken', ci=None, 
                           palette='magma', ax=ax)
                ax.set_title('Conversion Rate by Marital Status')
                ax.set_ylabel('Purchase Probability')
                st.pyplot(fig)
            
            col3, col4 = st.columns(2)
            
            with col3:
                st.write("### Monthly Income vs Purchase")
                fig, ax = plt.subplots(figsize=(8, 5))
                sns.boxplot(data=st.session_state.df, x='ProdTaken', y='MonthlyIncome', 
                           palette='coolwarm', ax=ax)
                ax.set_title('Income vs Purchase (0=No, 1=Yes)')
                st.pyplot(fig)
            
            with col4:
                st.write("### Age Distribution vs Purchase")
                fig, ax = plt.subplots(figsize=(8, 5))
                sns.histplot(data=st.session_state.df, x='Age', hue='ProdTaken', kde=True, 
                            palette='seismic', ax=ax)
                ax.set_title('Age Distribution vs Purchase')
                st.pyplot(fig)
            
            col5, col6 = st.columns(2)
            
            with col5:
                st.write("### Conversion Rate by Occupation")
                fig, ax = plt.subplots(figsize=(8, 5))
                sns.barplot(data=st.session_state.df, x='Occupation', y='ProdTaken', ci=None, 
                           palette='viridis', ax=ax)
                ax.set_title('Conversion Rate by Occupation')
                ax.set_ylabel('Purchase Probability')
                st.pyplot(fig)
            
            with col6:
                st.write("### Conversion Rate by Designation")
                fig, ax = plt.subplots(figsize=(8, 5))
                sns.barplot(data=st.session_state.df, x='Designation', y='ProdTaken', ci=None, 
                           palette='viridis', ax=ax)
                ax.set_title('Conversion Rate by Designation')
                ax.set_ylabel('Purchase Probability')
                st.pyplot(fig)
        
        # MULTIVARIATE ANALYSIS
        elif eda_type == "Multivariate":
            st.subheader("Multivariate Analysis")
            
            st.write("### Correlation Analysis: Designation, Product Pitched, and Income")
            
            # Correlation analysis
            encoded_df = pd.get_dummies(st.session_state.df[['Designation', 'ProductPitched']], drop_first=True)
            encoded_df['MonthlyIncome'] = st.session_state.df['MonthlyIncome']
            corr_matrix = encoded_df.corr()
            
            fig, ax = plt.subplots(figsize=(12, 8))
            sns.heatmap(corr_matrix, cmap="coolwarm", center=0, annot=True, fmt=".2f", ax=ax)
            ax.set_title("Multivariate Correlation: Designation, Product Pitched, and Income")
            st.pyplot(fig)
            
            # Age group analysis
            st.write("### Conversion Rate by Age Group")
            df_copy = st.session_state.df.copy()
            df_copy['AgeGroup'] = pd.cut(df_copy['Age'], bins=[18, 25, 35, 45, 60, 100], 
                                         labels=['18-25', '26-35', '36-45', '46-60', '60+'])
            
            fig, ax = plt.subplots(figsize=(10, 5))
            age_conversion = df_copy.groupby('AgeGroup')['ProdTaken'].mean().sort_values(ascending=False)
            age_conversion.plot(kind='bar', ax=ax, color='steelblue')
            ax.set_title('Conversion Rate by Age Group')
            ax.set_ylabel('Purchase Probability')
            ax.set_xlabel('Age Group')
            plt.tight_layout()
            st.pyplot(fig)

# PREDICTIONS PAGE
elif page == "Predictions":
    st.subheader("Customer Purchase Prediction")
    
    if st.session_state.model is not None:
        st.write("Enter customer details to predict if they will take the package:")
        
        col1, col2 = st.columns(2)
        
        with col1:
            age = st.number_input("Age", min_value=18, max_value=100, value=30)
            city_tier = st.selectbox("City Tier", [1, 2, 3])
            duration_pitch = st.number_input("Duration of Pitch (minutes)", min_value=1, max_value=200, value=30)
            num_person = st.number_input("Number of Person Visiting", min_value=1, max_value=10, value=2)
            num_followups = st.number_input("Number of Followups", min_value=0, max_value=20, value=2)
        
        with col2:
            preferred_star = st.number_input("Preferred Property Star", min_value=1, max_value=5, value=3)
            gender_label = st.selectbox("Gender", ["Male", "Female"])  # 1=Male, 0=Female mapping below
            gender = 1 if gender_label == "Male" else 0
            num_trips = st.number_input("Number of Trips", min_value=0, max_value=50, value=3)
            passport = st.selectbox("Passport (0=No, 1=Yes)", [0, 1])
            satisfaction = st.number_input("Pitch Satisfaction Score", min_value=0, max_value=10, value=5)
        
        col3, col4 = st.columns(2)
        
        with col3:
            own_car = st.selectbox("Own Car (0=No, 1=Yes)", [0, 1])
            num_children = st.number_input("Number of Children Visiting", min_value=0, max_value=10, value=0)
        
        with col4:
            ProductPitched=st.selectbox("Product Pitched",["Basic", "Standard", "Deluxe", "Super Deluxe", "King"])
        
        with col4:
            monthly_income = st.number_input("Monthly Income", min_value=1000, max_value=1000000, value=50000)
        
        # Make prediction
        if st.button("🔮 Predict Customer Purchase", use_container_width=True):
            input_data = [age, city_tier, duration_pitch, num_person, num_followups, 
                         preferred_star, gender, num_trips, passport, satisfaction, 
                         own_car, num_children, monthly_income]
            
            prediction, probability = st.session_state.model.predict_customer(input_data)
            
            if prediction is not None:
                col_pred1, col_pred2, col_pred3 = st.columns(3)
                
                with col_pred1:
                    result = "✅ Will Take Package" if prediction == 1 else "❌ Won't Take Package"
                    st.metric("Prediction", result)
                
                with col_pred2:
                    st.metric("Confidence (No)", f"{probability[0]:.2%}")
                
                with col_pred3:
                    st.metric("Confidence (Yes)", f"{probability[1]:.2%}")
                
                # Customer Capability Message
                st.markdown("  ")
                if prediction == 1:
                    st.balloons()

                    st.markdown(f"""
                    <div style="
                        background-color: rgba(0, 0, 0, 0.75);
                        padding: 25px;
                        border-radius: 12px;
                        color: white;
                        font-size: 18px;
                        line-height: 1.6;
                        border-left: 6px solid #00FF7F;
                        box-shadow: 0px 4px 15px rgba(0,0,0,0.5);
                    ">

                    <h2 style="color:#00FF7F;">🎉 CUSTOMER IS CAPABLE FOR THE PACKAGE</h2>

                    <p><strong>Verdict:</strong> This customer has a <strong>high probability</strong> 
                    of purchasing the travel wellness package.</p>

                    <p><strong>Confidence:</strong> {probability[1]*100:.1f}%</p>

                    <p><strong>Recommendation:</strong> This customer should be 
                    <strong>targeted</strong> for the package promotion. 
                    They meet the criteria and are likely to convert.</p>

                    </div>
                    """, unsafe_allow_html=True)

                
                else:
                    st.markdown(f"""
                    <div style="
                        background-color: rgba(0, 0, 0, 0.75);
                        padding: 25px;
                        border-radius: 12px;
                        color: white;
                        font-size: 18px;
                        line-height: 1.6;
                        border-left: 6px solid #FF4B4B;
                        box-shadow: 0px 4px 15px rgba(0,0,0,0.5);
                    ">

                    <h2 style="color:#FF4B4B;">❌ CUSTOMER IS NOT CAPABLE FOR THE PACKAGE</h2>

                    <p><strong>Verdict:</strong> This customer has a <strong>low probability</strong> 
                    of purchasing the travel wellness package.</p>

                    <p><strong>Confidence:</strong> {probability[0]*100:.1f}%</p>

                    <p><strong>Recommendation:</strong> This customer should not be prioritized 
                    for the package promotion at this time. Focus marketing efforts on more promising leads.</p>

                    </div>
                    """, unsafe_allow_html=True)

                
                # Visual representation
                fig, ax = plt.subplots(figsize=(14, 13))
                categories = ['Won\'t Take', 'Will Take']
                colors = ['#FF6B6B', '#4ECDC4']
                ax.bar(categories, probability, color=colors)
                ax.set_ylabel('Probability')
                ax.set_title('Customer Purchase Prediction Probability')
                ax.set_ylim(0, 1)
                for i, v in enumerate(probability):
                    ax.text(i, v + 0.02, f'{v:.2%}', ha='center', fontweight='bold')
                st.pyplot(fig)
        
        # Accuracy and model details are not displayed to keep algorithm choice private.

# DATASET PAGE
elif page == "Dataset":
    st.header("📋 Dataset Overview")
    
    if st.session_state.df is not None:
        df_display = st.session_state.df.copy()
        
        # Dataset statistics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Records", len(df_display))
        with col2:
            st.metric("Total Features", len(df_display.columns))
        with col3:
            st.metric("Missing Values", df_display.isnull().sum().sum())
        with col4:
            purchase_rate = (df_display['ProdTaken'].sum() / len(df_display)) * 100
            st.metric("Purchase Rate", f"{purchase_rate:.2f}%")
        
        st.markdown("---")
        
        # Dataset display options
        st.subheader("View Dataset")
        
        col_view1, col_view2 = st.columns(2)
        
        with col_view1:
            num_rows = st.slider("Number of rows to display", min_value=5, max_value=100, value=10)
        
        with col_view2:
            sort_by = st.selectbox("Sort by", df_display.columns)
        
        df_sorted = df_display.sort_values(by=sort_by)
        st.dataframe(df_sorted.head(num_rows), use_container_width=True)
        
        st.markdown("---")
        
        # Data statistics
        st.subheader("Data Statistics")
        st.dataframe(df_display.describe(), use_container_width=True)
        
        st.markdown("---")
        
        # Column information
        st.subheader("Column Information")
        col_info = pd.DataFrame({
            'Column': df_display.columns,
            'Data Type': df_display.dtypes.values,
            'Non-Null Count': df_display.count().values,
            'Null Count': df_display.isnull().sum().values
        })
        st.dataframe(col_info, use_container_width=True, hide_index=True)
        
        st.markdown("---")
        
        # Download dataset
        csv = df_display.to_csv(index=False)
        st.download_button(
            label="Download Dataset as CSV",
            data=csv,
            file_name="travel_data.csv",
            mime="text/csv"
        )
