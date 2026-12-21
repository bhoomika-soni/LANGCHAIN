# LangChain Prompts & Experiments

A learning repository where I explore **LangChain fundamentals, prompt engineering, and LLM integrations** through hands-on Python examples.

This repository contains small experiments and code examples to understand how LangChain works and how to build applications using Large Language Models (LLMs).

## 📚 Topics Covered

- **Prompt Templates** – Creating and managing reusable prompts using `PromptTemplate`.
- **Chat Prompt Templates** – Working with structured prompts using `ChatPromptTemplate`.
- **Messages** – Understanding SystemMessage, HumanMessage, and AIMessage.
- **Messages Placeholder** – Managing conversation history in chat prompts.
- **Chat History** – Maintaining context across multiple interactions.
- **Dynamic Prompts** – Generating prompts based on user inputs.
- **LLM Integration** – Connecting LangChain with Google Gemini.
- **Chatbot** – Building a simple conversational chatbot using LangChain.
- **Prompt Generation** – Creating and saving reusable prompt templates.

## 🛠️ Tech Stack

- Python
- LangChain
- LangChain Core
- Google Gemini
- Streamlit
- Python Dotenv

## 🚀 Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/bhoomika-soni/langchain_prompts.git
```

**2. Navigate to the project directory**

```bash
cd langchain_prompts
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Configure environment variables**

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_api_key
```

Add your valid Google Gemini API key.

## ▶️ Running Examples

Run individual Python examples:

```bash
python chatbot.py
```

To run the Streamlit-based research paper summarization interface:

```bash
streamlit run dynamic_prompt.py
```

Other Python files can be executed individually to explore different LangChain concepts.

## 🎯 Purpose

The main goal of this repository is to:

- Understand LangChain concepts through practical implementation.
- Explore prompt engineering techniques.
- Learn how LLMs interact with structured prompts and messages.
- Experiment with different LLM integrations.
- Build a foundation for developing GenAI and LLM-based applications.

## 📌 Note

This repository is maintained for learning and experimentation purposes. New concepts, examples, and experiments will be added as I continue exploring LangChain and Generative AI.

---

**Learning by building, experimenting, and exploring Generative AI!** 🚀