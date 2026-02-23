import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import pickle
import os

# Baitak_Core: Market Intelligence
class MarketIntelligence:
    def __init__(self):
        self.models = {}
        
    def generate_synthetic_data(self, n=1000):
        # Sukuk Yield Prediction
        sukuk_df = pd.DataFrame({
            'oil_price': np.random.normal(70, 10, n),
            'market_index': np.random.normal(10000, 500, n),
            'global_interest_rate': np.random.uniform(0.01, 0.05, n),
            'tenor_years': np.random.randint(1, 30, n),
            'sukuk_yield': np.random.uniform(0.03, 0.08, n)
        })
        
        # Real Estate Portfolio Risk
        real_estate_df = pd.DataFrame({
            'location_score': np.random.randint(1, 10, n),
            'property_type': np.random.randint(1, 4, n),
            'occupancy_rate': np.random.uniform(0.7, 1.0, n),
            'market_sentiment': np.random.uniform(-1, 1, n),
            'risk_score': np.random.uniform(0, 1, n)
        })
        
        return sukuk_df, real_estate_df

    def train_models(self):
        sukuk_df, real_estate_df = self.generate_synthetic_data()
        
        # 1. Sukuk Yield Prediction (Random Forest Regressor)
        X_sukuk = sukuk_df.drop(['sukuk_yield'], axis=1)
        y_sukuk = sukuk_df['sukuk_yield']
        m_sukuk = RandomForestRegressor(n_estimators=100)
        m_sukuk.fit(X_sukuk, y_sukuk)
        self.models['sukuk_yield_prediction'] = m_sukuk
        
        # 2. Real Estate Portfolio Risk (Random Forest Regressor)
        X_re = real_estate_df.drop(['risk_score'], axis=1)
        y_re = real_estate_df['risk_score']
        m_re = RandomForestRegressor(n_estimators=100)
        m_re.fit(X_re, y_re)
        self.models['real_estate_risk'] = m_re
        
        # Save models
        os.makedirs('/home/ubuntu/Project-Baitak-Intelligence/models/market', exist_ok=True)
        with open('/home/ubuntu/Project-Baitak-Intelligence/models/market/market_suite.pkl', 'wb') as f:
            pickle.dump(self.models, f)
        print("Market Intelligence Suite: Sukuk Yield and Real Estate Risk models trained and saved.")

if __name__ == "__main__":
    mi = MarketIntelligence()
    mi.train_models()
