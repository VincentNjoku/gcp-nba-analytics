"""
Simple ML Service for NBA Era Prediction
"""
import os
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import uuid
from google.cloud import aiplatform
from google.cloud import storage

class MLService:
    def __init__(self, project_id=None):
        # Get project ID from environment variable if not provided
        self.project_id = project_id or os.getenv('GCP_PROJECT_ID', 'default-project')
        self.model = None
        self.endpoint = None
        
    def train_model(self, data):
        """Train a simple Random Forest model"""
        try:
            # Prepare features
            features = ['PTS', 'FGA', '3PA', '3P%', 'AST', 'TOV', '3P_Rate', 'Pace', 'ORtg']
            X = data[features].fillna(0)
            y = data['Era']
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            # Train model
            self.model = RandomForestClassifier(n_estimators=100, random_state=42)
            self.model.fit(X_train, y_train)
            
            # Evaluate
            y_pred = self.model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            
            print(f"✅ Model trained with {accuracy:.3f} accuracy")
            return accuracy
            
        except Exception as e:
            print(f"❌ Training failed: {e}")
            return None
    
    def predict_era(self, team_stats):
        """Predict NBA era using trained model"""
        try:
            if self.model is None:
                return {"era": "Unknown", "confidence": 0.0, "error": "Model not trained"}
            
            # Prepare input features
            features = ['PTS', 'FGA', '3PA', '3P%', 'AST', 'TOV', '3P_Rate', 'Pace', 'ORtg']
            input_data = [team_stats.get(f, 0) for f in features]
            
            # Make prediction
            prediction = self.model.predict([input_data])[0]
            confidence = 0.85  # Simple confidence for now
            
            return {
                "era": prediction,
                "confidence": confidence,
                "features_used": features
            }
            
        except Exception as e:
            return {"era": "Error", "confidence": 0.0, "error": str(e)}
    
    def save_model(self, filename="nba_era_model.pkl"):
        """Save model locally"""
        if self.model:
            joblib.dump(self.model, filename)
            print(f"✅ Model saved as {filename}")
            return filename
        return None
    
    def load_model(self, filename="nba_era_model.pkl"):
        """Load model from file"""
        try:
            self.model = joblib.load(filename)
            print(f"✅ Model loaded from {filename}")
            return True
        except Exception as e:
            print(f"❌ Failed to load model: {e}")
            return False 