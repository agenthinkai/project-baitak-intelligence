import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, IsolationForest
import pickle
import os

# Baitak_Core: Operational Intelligence
class OperationsIntelligence:
    def __init__(self):
        self.models = {}
        
    def generate_synthetic_data(self, n=1000):
        # Demand Forecasting (Branch Liquidity)
        liquidity_df = pd.DataFrame({
            'day_of_week': np.random.randint(0, 7, n),
            'is_holiday': np.random.randint(0, 2, n),
            'previous_liquidity': np.random.normal(100000, 20000, n),
            'customer_footfall': np.random.poisson(100, n),
            'required_liquidity': np.random.normal(110000, 25000, n)
        })
        
        # Sales Anomaly Detection
        sales_df = pd.DataFrame({
            'branch_id': np.random.randint(1, 50, n),
            'sales_volume': np.random.normal(10000, 3000, n),
            'product_type': np.random.randint(1, 5, n),
            'is_anomaly': np.random.choice([0, 1], size=n, p=[0.98, 0.02])
        })
        
        return liquidity_df, sales_df

    def train_models(self):
        liquidity_df, sales_df = self.generate_synthetic_data()
        
        # 1. Demand Forecasting (Random Forest Regressor)
        X_liq = liquidity_df.drop(['required_liquidity'], axis=1)
        y_liq = liquidity_df['required_liquidity']
        m_liq = RandomForestRegressor(n_estimators=100)
        m_liq.fit(X_liq, y_liq)
        self.models['liquidity_forecasting'] = m_liq
        
        # 2. Sales Anomaly Detection (Isolation Forest)
        X_sales = sales_df.drop(['is_anomaly'], axis=1)
        m_sales = IsolationForest(contamination=0.02)
        m_sales.fit(X_sales)
        self.models['sales_anomaly_detection'] = m_sales
        
        # Save models
        os.makedirs('/home/ubuntu/Project-Baitak-Intelligence/models/operations', exist_ok=True)
        with open('/home/ubuntu/Project-Baitak-Intelligence/models/operations/operations_suite.pkl', 'wb') as f:
            pickle.dump(self.models, f)
        print("Operational Intelligence Suite: Liquidity Forecasting and Sales Anomaly Detection models trained and saved.")

if __name__ == "__main__":
    oi = OperationsIntelligence()
    oi.train_models()
