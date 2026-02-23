import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.linear_model import LinearRegression
import pickle
import os

# Baitak_Core: Risk & Regulatory Intelligence
class RiskIntelligence:
    def __init__(self):
        self.models = {}
        
    def generate_synthetic_data(self, n=1000):
        # Credit Scoring (Islamic Finance Compliant)
        credit_df = pd.DataFrame({
            'customer_id': range(n),
            'income': np.random.normal(2500, 800, n),
            'employment_tenure': np.random.randint(1, 30, n),
            'existing_murabaha': np.random.normal(15000, 5000, n),
            'credit_score': np.random.randint(300, 850, n),
            'default_risk': np.random.randint(0, 2, n)
        })
        
        # Fraud Detection (Anomaly)
        fraud_df = pd.DataFrame({
            'transaction_amount': np.random.normal(500, 200, n),
            'transaction_frequency': np.random.poisson(10, n),
            'is_fraud': np.random.choice([0, 1], size=n, p=[0.99, 0.01])
        })
        
        # CBK 2026 Regulatory Stress-Testing
        stress_df = pd.DataFrame({
            'market_volatility': np.random.uniform(0.1, 0.5, n),
            'interest_rate_shock': np.random.uniform(-0.02, 0.02, n),
            'capital_adequacy_ratio': np.random.uniform(0.15, 0.25, n),
            'stress_score': np.random.uniform(0, 1, n)
        })
        
        return credit_df, fraud_df, stress_df

    def train_models(self):
        credit_df, fraud_df, stress_df = self.generate_synthetic_data()
        
        # 1. Credit Scoring (Random Forest)
        X_credit = credit_df.drop(['customer_id', 'default_risk'], axis=1)
        y_credit = credit_df['default_risk']
        m_credit = RandomForestClassifier(n_estimators=100)
        m_credit.fit(X_credit, y_credit)
        self.models['credit_scoring'] = m_credit
        
        # 2. Fraud Detection (Isolation Forest)
        X_fraud = fraud_df.drop(['is_fraud'], axis=1)
        m_fraud = IsolationForest(contamination=0.01)
        m_fraud.fit(X_fraud)
        self.models['fraud_detection'] = m_fraud
        
        # 3. CBK 2026 Stress-Testing (Linear Regression)
        X_stress = stress_df.drop(['stress_score'], axis=1)
        y_stress = stress_df['stress_score']
        m_stress = LinearRegression()
        m_stress.fit(X_stress, y_stress)
        self.models['stress_testing'] = m_stress
        
        # Save models
        os.makedirs('/home/ubuntu/Project-Baitak-Intelligence/models/risk', exist_ok=True)
        with open('/home/ubuntu/Project-Baitak-Intelligence/models/risk/risk_suite.pkl', 'wb') as f:
            pickle.dump(self.models, f)
        print("Risk Intelligence Suite: Credit Scoring, Fraud Detection, and Stress-Testing models trained and saved.")

if __name__ == "__main__":
    ri = RiskIntelligence()
    ri.train_models()
