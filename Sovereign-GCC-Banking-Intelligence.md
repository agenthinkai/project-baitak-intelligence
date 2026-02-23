# Sovereign-GCC-Banking-Intelligence

**Codename:** Project-Sovereign (صانع الذكاء المالي)  
**Status:** Alpha Release  
**Version:** 1.0.0  
**License:** MIT

---

## Vision: Sovereign Intelligence for the GCC Banking Sector

Project-Sovereign is a sophisticated, **self-learning banking intelligence platform** designed to unlock actionable insights from the GCC's leading Islamic financial institutions. Using publicly available financial data from a **Major GCC Islamic Bank** and regional stock exchange filings, Project-Sovereign synthesizes 12 specialized machine learning models into a unified **Orchestrator Agent** that generates dual-language (English/Arabic) strategic insights.

The platform is built for **financial analysts, risk managers, and institutional investors** who need real-time, AI-driven intelligence on Islamic banking performance, regulatory compliance, and market dynamics in the GCC.

---

## Core Architecture

### 1. **12 Specialized Intelligence Models**

Project-Sovereign orchestrates 12 AutoML models across four domains:

#### **Retail Intelligence** (3 models)
- **Churn Prediction:** Identifies high-risk customer segments using transaction patterns and engagement metrics.
- **Customer Lifetime Value (CLV):** Forecasts long-term customer profitability based on tenure, revenue, and financing exposure.
- **Product Propensity:** Predicts likelihood of customer adoption for Murabaha (cost-plus financing) and Wakala (agency) products.

#### **Risk Intelligence** (3 models)
- **Credit Scoring (Islamic Finance Compliant):** Assesses default risk while adhering to Shariah principles (no interest-based penalties).
- **Fraud Detection (Anomaly):** Identifies suspicious transaction patterns using Isolation Forest algorithms.
- **CBK 2026 Regulatory Stress-Testing:** Simulates capital adequacy ratios under adverse market scenarios per Central Bank of Kuwait requirements.

#### **Operational Intelligence** (2 models)
- **Demand Forecasting (Branch Liquidity):** Predicts daily liquidity needs across branch networks based on customer footfall and seasonality.
- **Sales Anomaly Detection:** Flags unusual sales volumes or product mix shifts that may indicate operational issues or fraud.

#### **Market Intelligence** (2 models)
- **Sukuk Yield Prediction:** Forecasts Islamic bond yields based on oil prices, market indices, and global interest rates.
- **Real Estate Portfolio Risk:** Assesses risk exposure for a significant real estate financing portfolio.

#### **Institutional Bridge** (1 model)
- **AgenThink Institutional Stub:** Placeholder for future three-tier ecosystem (Personal → Business → Institutional).

---

### 2. **Orchestrator Agent**

The **Meta-Orchestrator** is a Python-based intelligent router that:
- Analyzes incoming queries to determine which models to invoke.
- Retrieves historical insights from a **ChromaDB vector database** for context.
- Synthesizes model outputs with LLM-generated analysis.
- Generates **dual-language insights** (English & Arabic) using Gemini API.

```
User Query
    ↓
Meta-Orchestrator (Intent Classification)
    ↓
Model Selection (Retail/Risk/Ops/Market)
    ↓
ChromaDB Memory Retrieval
    ↓
Model Inference
    ↓
Gemini LLM (Dual-Language Synthesis)
    ↓
Output: English + Arabic Insight
```

### 3. **Memory Layer**

**ChromaDB** stores quarterly insights and KPIs, enabling the Orchestrator to:
- Recall historical trends ("What was NFM in Q3 2025?").
- Identify anomalies ("Cost-to-Income improved by 140 bps—why?").
- Support multi-turn conversations with persistent context.

---

## Key Financial KPIs Tracked

Based on Publicly Available Financial Reports (2024/2025):

| KPI | FY 2024 | FY 2025 | Y-o-Y Change |
|---|---|---|---|
| **Net Profit (Shareholders)** | KD 601.8M | KD 632.1M | +5.0% |
| **Net Financing Income** | KD 1,147.0M | KD 1,279.2M | +11.5% |
| **Cost-to-Income Ratio** | 35.46% | 34.06% | -140 bps ✓ |
| **Total Assets** | KD 36.7B | ~KD 38.5B | +5% |
| **Capital Adequacy Ratio** | 19.89% | ~20% | Stable |
| **EPS (Adjusted)** | 33.68 Fils | 35.64 Fils | +5.8% |

---

## Installation & Setup

### Prerequisites
- Python 3.9+
- pip or uv package manager
- Gemini API key (for LLM insights)

### Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/Sovereign-GCC-Banking-Intelligence.git
cd Sovereign-GCC-Banking-Intelligence

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# Train models (one-time)
python3 models/retail/retail_models.py
python3 models/risk/risk_models.py
python3 models/operations/operations_models.py
python3 models/market/market_models.py

# Run the Orchestrator Agent
export GEMINI_API_KEY="your_key_here"
python3 src/orchestrator/orchestrator_agent.py
```

### Example Queries

```python
from src.orchestrator.orchestrator_agent import OrchestratorAgent

agent = OrchestratorAgent()

# Query 1: NFM Trend Analysis
response = agent.process_query("What is the current NFM trend and how does it relate to digital transformation?")
print(f"English: {response["english_insight"]}")
print(f"Arabic: {response["arabic_insight"]}")

# Query 2: Churn Risk
response = agent.process_query("Predict customer churn for a high-balance customer.")
print(f"English: {response["english_insight"]}")

# Query 3: Regulatory Compliance
response = agent.process_query("Summarize the latest insights on the Cost-to-Income ratio.")
print(f"English: {response["english_insight"]}")
```

---

## Project Structure

```
Sovereign-GCC-Banking-Intelligence/
├── models/
│   ├── retail/
│   │   ├── retail_models.py          # Churn, CLV, Propensity
│   │   └── retail_suite.pkl          # Trained models
│   ├── risk/
│   │   ├── risk_models.py            # Credit, Fraud, Stress-Testing
│   │   └── risk_suite.pkl
│   ├── operations/
│   │   ├── operations_models.py       # Liquidity, Sales Anomaly
│   │   └── operations_suite.pkl
│   └── market/
│       ├── market_models.py           # Sukuk, Real Estate
│       └── market_suite.pkl
├── src/
│   ├── memory/
│   │   └── chroma_memory.py           # ChromaDB vector store
│   ├── orchestrator/
│   │   └── orchestrator_agent.py      # Meta-Orchestrator + LLM
│   └── __init__.py
├── data/
│   └── chroma_db/                     # ChromaDB persistent storage
├── docs/
│   ├── research_summary.md            # Public financial institution analysis
│   └── architecture.md                # Detailed architecture
├── requirements.txt                   # Python dependencies
├── .env.example                       # Environment template
├── README.md                          # This file
└── LICENSE                            # MIT License
```

---

## Dependencies

See `requirements.txt` for the full list. Key packages:

```
scikit-learn==1.8.0          # AutoML models
pandas==2.0+                 # Data manipulation
numpy==1.24+                 # Numerical computing
chromadb==0.3+               # Vector database
google-generativeai==0.3+    # Gemini API
```

---

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```bash
# Gemini API Configuration
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: Data paths
DATA_PATH=/home/ubuntu/Sovereign-GCC-Banking-Intelligence/data
MODELS_PATH=/home/ubuntu/Sovereign-GCC-Banking-Intelligence/models

# ChromaDB persistent storage path
CHROMA_DB_PATH=/home/ubuntu/Sovereign-GCC-Banking-Intelligence/data/chroma_db

# ========================================
# Logging Configuration
# ========================================

# Log level: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_LEVEL=INFO

# Log file path (optional)
LOG_FILE=/home/ubuntu/Sovereign-GCC-Banking-Intelligence/logs/sovereign.log

# ========================================
# Model Configuration
# ========================================

# Default language for insights: en, ar
DEFAULT_LANGUAGE=en

# Enable dual-language output (en + ar)
DUAL_LANGUAGE_MODE=true

# ========================================
# Advanced Configuration
# ========================================

# ChromaDB collection name
CHROMA_COLLECTION_NAME=sovereign_insights

# Number of historical insights to retrieve per query
MEMORY_RETRIEVAL_COUNT=5

# Timeout for LLM API calls (seconds)
LLM_TIMEOUT=30

# Enable model caching
MODEL_CACHE_ENABLED=true

# ========================================
# Optional: Future Features
# ========================================

# Real-time data source (e.g., Bank API endpoint)
# BANK_API_ENDPOINT=https://api.example.com/v1

# Database connection string (for future persistent storage)
# DATABASE_URL=postgresql://user:password@localhost/sovereign

# Email notifications
# SMTP_SERVER=smtp.gmail.com
# SMTP_PORT=587
# SMTP_USERNAME=your_email@gmail.com
# SMTP_PASSWORD=your_app_password
