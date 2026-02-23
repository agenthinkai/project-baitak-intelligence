import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split
import pickle
import os

# Baitak_Core: Sovereign Banking Intelligence
class RetailIntelligence:
    def __init__(self):
        self.models = {}
        
    def generate_synthetic_data(self, n=1000):
        # Churn Data
        churn_df = pd.DataFrame({
            'customer_id': range(n),
            'avg_balance': np.random.normal(5000, 2000, n),
            'transaction_count': np.random.poisson(15, n),
            'digital_usage_score': np.random.uniform(0, 1, n),
            'murabaha_active': np.random.randint(0, 2, n),
            'churn': np.random.randint(0, 2, n)
        })
        
        # CLV Data
        clv_df = pd.DataFrame({
            'tenure_months': np.random.randint(1, 120, n),
            'monthly_revenue': np.random.normal(50, 20, n),
            'total_financing': np.random.normal(20000, 10000, n),
            'clv': np.random.normal(5000, 1500, n)
        })
        
        # Propensity Data (Murabaha/Wakala)
        propensity_df = pd.DataFrame({
            'age': np.random.randint(21, 70, n),
            'salary': np.random.normal(1500, 500, n),
            'existing_debt': np.random.normal(5000, 3000, n),
            'propensity_score': np.random.randint(0, 3, n) # 0: None, 1: Murabaha, 2: Wakala
        })
        
        return churn_df, clv_df, propensity_df

    def train_models(self):
        churn_df, clv_df, propensity_df = self.generate_synthetic_data()
        
        # 1. Churn Prediction (AutoML Style - Random Forest)
        X_churn = churn_df.drop(['customer_id', 'churn'], axis=1)
        y_churn = churn_df['churn']
        m_churn = RandomForestClassifier(n_estimators=100)
        m_churn.fit(X_churn, y_churn)
        self.models['churn_prediction'] = m_churn
        
        # 2. Customer Lifetime Value (CLV)
        X_clv = clv_df.drop(['clv'], axis=1)
        y_clv = clv_df['clv']
        m_clv = RandomForestRegressor(n_estimators=100)
        m_clv.fit(X_clv, y_clv)
        self.models['clv_estimation'] = m_clv
        
        # 3. Product Propensity (Murabaha/Wakala)
        X_prop = propensity_df.drop(['propensity_score'], axis=1)
        y_prop = propensity_df['propensity_score']
        m_prop = RandomForestClassifier(n_estimators=100)
        m_prop.fit(X_prop, y_prop)
        self.models['product_propensity'] = m_prop
        
        # Save models
        os.makedirs('/home/ubuntu/Project-Baitak-Intelligence/models/retail', exist_ok=True)
        with open('/home/ubuntu/Project-Baitak-Intelligence/models/retail/retail_suite.pkl', 'wb') as f:
            pickle.dump(self.models, f)
        print("Retail Intelligence Suite: Churn, CLV, and Propensity models trained and saved.")

if __name__ == "__main__":
    ri = RetailIntelligence()
    ri.train_models()
