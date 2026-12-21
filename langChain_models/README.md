# LangChain Models 🦜

A hands-on learning repository where I explore and understand different models in **LangChain**. The goal of this repository is to learn how LangChain works, experiment with different model integrations, and build a strong foundation for developing LLM-powered applications.

## 📚 What I'm Learning

This repository covers the following topics:

### 1. LLMs (Large Language Models)
- Understanding Large Language Models.
- Integrating LLMs with LangChain.
- Working with different LLM providers.
- Exploring model configurations and parameters.

### 2. Chat Models
- Understanding chat-based language models.
- Integrating chat models using LangChain.
- Working with system, human, and AI messages.
- Using `invoke()` to interact with chat models.
- Exploring model parameters such as temperature.

### 3. Embedding Models
- Understanding text embeddings.
- Converting text into numerical vector representations.
- Exploring embedding models from different providers.
- Understanding the role of embeddings in semantic search and RAG.

## 🛠️ Tech Stack

- **Language:** Python
- **Framework:** LangChain
- **LLM Providers:** OpenAI, Google Gemini, Anthropic
- **Other Integrations:** Hugging Face
- **Libraries:** NumPy, Scikit-learn, Python-dotenv

## 📁 Project Structure

```text
langChain_models/
│
├── 1.LLMs/
│   └── LLM learning examples
│
├── 2.ChatModels/
│   └── Chat model examples
│
├── 3.EmbeddedModels/
│   └── Embedding model examples
│
├── requirements.txt
├── test.py
└── README.md
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/bhoomika-soni/langChain_models.git
```

### 2. Navigate to the project

```bash
cd langChain_models
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 API Configuration

Some model integrations require API keys.

Create a `.env` file in the project root and add the API keys for the providers you want to experiment with.

```env
OPENAI_API_KEY=your_openai_api_key
GOOGLE_API_KEY=your_google_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
```

Load environment variables using `python-dotenv`.

**Note:** Never commit your API keys or `.env` file to GitHub.

## 🎯 Learning Goals

- Understand the fundamentals of LangChain models.
- Learn the difference between LLMs and chat models.
- Explore different model providers and integrations.
- Understand how embedding models work.
- Gain practical experience with LangChain's model APIs.
- Build a foundation for learning LangChain prompts, chains, and RAG applications.

## 📈 Progress

This is an ongoing learning repository. I'll continue adding examples, experiments, and implementations as I explore more LangChain concepts.

---

⭐ **Purpose:** Learning by building, experimenting, and understanding LangChain models.