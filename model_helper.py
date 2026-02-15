import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

class TravelModelHelper:
    def __init__(self, data_path):
        self.data_path = data_path
        self.df = None
        self.X_train = None
        self.X_test = None
        self.Y_train = None
        self.Y_test = None
        self.scaler = None
        self.best_model = None
        self.best_accuracy = 0
        self.accuracies = {}
        
    def load_data(self):
        """Load and preprocess data"""
        self.df = pd.read_csv(self.data_path)
        self.preprocess_data()
        return self.df
    
    def preprocess_data(self):
        """Preprocess the data"""
        # Handle categorical variables by encoding them
        self.df["Gender"] = pd.factorize(self.df["Gender"])[0]
        self.df["TypeofContact"] = pd.factorize(self.df["TypeofContact"])[0]
        self.df["Occupation"] = pd.factorize(self.df["Occupation"])[0]
        self.df["MaritalStatus"] = pd.factorize(self.df["MaritalStatus"])[0]
        
        # Handle missing values in numerical columns
        numerical_cols = ["Age", "CityTier", "DurationOfPitch", "NumberOfPersonVisiting", 
                          "NumberOfFollowups", "PreferredPropertyStar", "NumberOfTrips", 
                          "Passport", "PitchSatisfactionScore", "OwnCar", "NumberOfChildrenVisiting", "MonthlyIncome"]
        
        for col in numerical_cols:
            if col in self.df.columns:
                self.df[col] = self.df[col].fillna(self.df[col].median())
        
        self.df = self.df.dropna()
    
    def prepare_features(self):
        """Prepare features and target"""
        X = self.df[["Age", "CityTier", "DurationOfPitch", "NumberOfPersonVisiting", "NumberOfFollowups", 
                     "PreferredPropertyStar", "Gender", "NumberOfTrips", "Passport", "PitchSatisfactionScore", 
                     "OwnCar", "NumberOfChildrenVisiting", "MonthlyIncome"]]
        Y = self.df["ProdTaken"]
        
        self.X_train, self.X_test, self.Y_train, self.Y_test = train_test_split(X, Y, test_size=0.2, random_state=0)
        
        # Scale features
        self.scaler = StandardScaler()
        self.X_train = pd.DataFrame(self.scaler.fit_transform(self.X_train), columns=self.X_train.columns, index=self.X_train.index)
        self.X_test = pd.DataFrame(self.scaler.transform(self.X_test), columns=self.X_test.columns, index=self.X_test.index)
    
    def train_models(self):
        """Train all models and find the best one"""
        models = {
            'Logistic Regression': LogisticRegression(max_iter=1000),
            'Decision Tree': DecisionTreeClassifier(),
            'Random Forest': RandomForestClassifier(),
            'SVC': SVC(),
            'KNN': KNeighborsClassifier()
        }
        
        for name, model in models.items():
            model.fit(self.X_train, self.Y_train)
            y_pred = model.predict(self.X_test)
            accuracy = accuracy_score(self.Y_test, y_pred)
            self.accuracies[name] = accuracy
            
            if accuracy > self.best_accuracy:
                self.best_accuracy = accuracy
                self.best_model = model
        
        return self.accuracies
    
    def get_best_model_info(self):
        """Get information about the best model"""
        best_model_name = max(self.accuracies, key=self.accuracies.get)
        return best_model_name, self.best_accuracy
    
    def predict_customer(self, input_data):
        """Predict if a customer will take the package"""
        if self.best_model is None:
            return None, "Model not trained yet"
        
        # Scale the input
        input_scaled = self.scaler.transform([input_data])
        prediction = self.best_model.predict(input_scaled)[0]
        probability = self.best_model.predict_proba(input_scaled)[0]
        
        return prediction, probability
    
    def get_feature_names(self):
        """Get feature names"""
        return ["Age", "CityTier", "DurationOfPitch", "NumberOfPersonVisiting", "NumberOfFollowups", 
                "PreferredPropertyStar", "Gender", "NumberOfTrips", "Passport", "PitchSatisfactionScore", 
                "OwnCar", "NumberOfChildrenVisiting", "MonthlyIncome"]
