# 🤖 Unified AI Assistant

A powerful, multi-domain AI assistant built with **CrewAI** and **Gemini 2.0 Flash**. This project integrates three specialized agents into a single cohesive system accessible via a modern Streamlit UI or a Command Line Interface.

## 🌟 Key Features

### 📧 Email Assistant

- **Summarizer**: Extracts intent, tone, and action items.
- **Writer**: Drafts professional, context-aware responses.
- **Polisher**: Refines grammar and professional flow.

### 📰 News Research

- **Researcher**: Discovers breakthroughs and trends using Serper Dev Tool.
- **Storyteller**: Converts complex tech news into engaging narratives.

### 📈 Trading Analysis

- **Financial Expert**: Fetches real-time stock data via Yahoo Finance.
- **Strategist**: Provides data-driven Buy/Sell/Hold recommendations.

---

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.10+
- API Keys for **Gemini** (Google AI Studio) and **Serper** (for web search).

### 2. Installation

```bash
# Clone the repository (or navigate to the folder)
cd "Multiple crew ai agents"

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

### 4. Running the Application

**Option A: Streamlit UI (Recommended)**

```bash
streamlit run app.py
```

**Option B: CLI**

```bash
python main.py
```

---

## 🧪 Testing Guide

Use the following text prompts to test each specialized agent:

### 📧 Email Assistant

> "I received an email from a client, Sarah, who is frustrated because the software delivery is 2 days late. She's asking for a discount on the next invoice. Help me draft a professional, empathetic, and firm response explaining the technical hurdle we faced."

### 📰 News Research

> "What are the latest breakthroughs in AI Agents and Autonomous Research as of March 2024? Provide a summary of the most significant developments."

### 📈 Trading Analysis

> "Analyze the current performance of NVDA (Nvidia) and provide a detailed trading recommendation based on its recent market trends and volume."

---

## 🛠️ Built With

- **CrewAI**: Multi-agent orchestration.
- **Gemini 2.0 Flash**: State-of-the-art LLM.
- **Streamlit**: Modern web interface.
- **Yahoo Finance**: Real-time market data.
- **Serper**: High-performance Google Search API.

---

## 🛠️ Troubleshooting

### ❌ 429 RESOURCE_EXHAUSTED

If you see a "Quota exceeded" or 429 error:

1. **Switch Models**: In your `.env` file, uncomment `MODEL_NAME = "gemini/gemini-1.5-flash"`. This model often has different quota limits.
2. **Check Usage**: Visit the [Google AI Studio Dashboard](https://aistudio.google.com/app/plan_and_billing) to see your current usage.
3. **Wait**: Free tier usage is limited per minute/day. Waiting a few minutes usually resolves it.
