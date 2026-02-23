import os
import pickle
import json
from typing import Dict, Any, List
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
import pandas as pd
import google.generativeai as genai
from src.memory.chroma_memory import BaitakMemory

class OrchestratorAgent:
    def __init__(self):
        self.models = self._load_all_models()
        self.memory = BaitakMemory()
        genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
        self.llm_model = genai.GenerativeModel("gemini-pro")

    def _load_all_models(self) -> Dict[str, Any]:
        all_models = {}
        model_dirs = {
            "retail": "/home/ubuntu/Project-Baitak-Intelligence/models/retail/retail_suite.pkl",
            "risk": "/home/ubuntu/Project-Baitak-Intelligence/models/risk/risk_suite.pkl",
            "operations": "/home/ubuntu/Project-Baitak-Intelligence/models/operations/operations_suite.pkl",
            "market": "/home/ubuntu/Project-Baitak-Intelligence/models/market/market_suite.pkl",
        }
        for domain, path in model_dirs.items():
            if os.path.exists(path):
                with open(path, 'rb') as f:
                    all_models[domain] = pickle.load(f)
            else:
                print(f"Warning: Model file not found for {domain} at {path}")
        return all_models

    def get_model_prediction(self, domain: str, model_name: str, data: Dict[str, Any]):
        if domain in self.models and model_name in self.models[domain]:
            model = self.models[domain][model_name]
            # For simplicity, assuming data keys match model expected features
            # In a real scenario, data preprocessing would be more complex
            df = pd.DataFrame([data]) # pandas is not imported here
            return model.predict(df)
        else:
            return f"Model {model_name} not found in {domain} domain."

    def generate_dual_language_insight(self, context: str, query: str) -> Dict[str, str]:
        prompt = f"""You are a financial analyst for Project Baitak. Based on the following context and query, generate a concise insight in both English and Arabic. Focus on key financial metrics and strategic implications.

Context: {context}
Query: {query}

Provide the output in a JSON format with 'english_insight' and 'arabic_insight' keys.
Example: {{\"english_insight\": \"KFH's NFM remained stable...\", \"arabic_insight\": \"هامش التمويل الصافي لبنك بيت التمويل الكويتي ظل مستقراً...\"}}
"""
        try:
            response = self.llm_model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    response_mime_type="application/json"
                )
            )
            insight_json = json.loads(response.text)
            return insight_json
        except Exception as e:
            print(f"Error generating insight: {e}")
            return {"english_insight": "Error generating insight.", "arabic_insight": "خطأ في توليد الرؤية."}

    def process_query(self, query: str) -> Dict[str, str]:
        # 1. Retrieve relevant historical insights from memory
        memory_results = self.memory.query_insights(query, n_results=3)
        historical_context = "\n".join([doc[0] for doc in memory_results["documents"] if doc])

        # 2. Determine if a model prediction is needed (simplified for now)
        # In a real scenario, this would involve more sophisticated intent classification
        model_output = ""
        if "churn" in query.lower():
            # Example: predict churn for a synthetic customer
            synthetic_customer_data = {
                'avg_balance': 6000,
                'transaction_count': 20,
                'digital_usage_score': 0.8,
                'murabaha_active': 1
            }
            prediction = self.get_model_prediction("retail", "churn_prediction", synthetic_customer_data)
            model_output = f"Churn Prediction for a sample customer: {prediction[0]}\n"

        # 3. Combine all context for LLM
        full_context = f"Historical Insights:\n{historical_context}\n\nModel Output:\n{model_output}"

        # 4. Generate dual-language insight
        insights = self.generate_dual_language_insight(full_context, query)

        # 5. Store the new insight in memory (optional, for learning)
        self.memory.add_insight(insights["english_insight"], {"query": query, "source": "orchestrator_llm"})

        return insights

if __name__ == "__main__":
    # Set a dummy API key for local testing if not already set
    if "GEMINI_API_KEY" not in os.environ:
        os.environ["GEMINI_API_KEY"] = "YOUR_GEMINI_API_KEY"

    orchestrator = OrchestratorAgent()

    # Example queries
    print("\n--- Processing Query 1 ---")
    query1 = "What is the current NFM trend and how does it relate to digital transformation?"
    response1 = orchestrator.process_query(query1)
    print(f'English: {response1["english_insight"]}')
    print(f'Arabic: {response1["arabic_insight"]}')

    print("\n--- Processing Query 2 ---")
    query2 = "Predict customer churn for a high-balance customer."
    response2 = orchestrator.process_query(query2)
    print(f'English: {response2["english_insight"]}')
    print(f'Arabic: {response2["arabic_insight"]}')

    print("\n--- Processing Query 3 ---")
    query3 = "Summarize the latest insights on KFH's cost-to-income ratio."
    response3 = orchestrator.process_query(query3)
    print(f'English: {response3["english_insight"]}')
    print(f'Arabic: {response3["arabic_insight"]}')
