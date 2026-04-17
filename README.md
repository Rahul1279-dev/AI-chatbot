# 🧠 Chat with Einstein — AI Persona App

A clean, portfolio-ready conversational AI app where users interact with a simulated **Albert Einstein persona** powered by Google Gemini and LangChain. The system blends personality-driven prompting with a simple Gradio UI to create an engaging, human-like dialogue experience.

---

## 🚀 Overview

This project demonstrates how to:

* Build a **persona-based LLM application**
* Integrate **Google Gemini API** using LangChain
* Maintain **conversation history**
* Deploy a **minimal, interactive UI** using Gradio

The assistant responds as Einstein — combining scientific reasoning, personal anecdotes, and humor.

---

## 🏗️ Architecture

### High-Level Flow

```
User Input (Gradio UI)
        ↓
Chat Handler Function
        ↓
LangChain Prompt Template
        ↓
Google Gemini LLM (via API)
        ↓
Response Parsing
        ↓
UI Update (Chatbot)
```

---

### Core Components

#### 1. **Frontend (Gradio)**

* Handles user interaction via:

  * Chat interface
  * Input textbox
  * Clear chat button
* Maintains session-level chat history

#### 2. **Prompt Layer (LangChain)**

* Uses `ChatPromptTemplate` to structure:

  * System instructions (Einstein persona)
  * Conversation history
  * User input

#### 3. **LLM Layer**

* Model: `gemini-2.5-flash`
* Accessed via `ChatGoogleGenerativeAI`
* Configured with:

  * Temperature (0.5 for balanced creativity)
  * API key authentication

#### 4. **Chain Execution**

* Pipeline:

  ```
  Prompt → LLM → Output Parser
  ```
* Implemented using LangChain’s composable operators

#### 5. **State Management**

* Chat history is transformed into LangChain message objects:

  * `HumanMessage`
  * `AIMessage` (note: currently mapped incorrectly in code — see improvements below)

---

## 🔑 API Key Management

### How It Works

* API keys are **not hardcoded**
* Stored securely in a `.env` file
* Loaded at runtime using `python-dotenv`

```python
load_dotenv()
gemini_api_key = os.getenv('GEMINI_API_KEY')
```

### Why This Matters

* Prevents accidental key exposure in version control
* Enables environment-specific configurations
* Aligns with industry security practices

### Setup

1. Create a `.env` file:

```
GEMINI_API_KEY=your_api_key_here
```

2. Ensure `.env` is included in `.gitignore`

3. Provide a `.env.example` for reference (already included)

---

## 📂 Project Structure

```
.
├── main.py              # Core application logic
├── requirements.txt    # Dependencies
├── .env.example        # Environment variable template
├── einstein.png        # Assistant avatar
├── you.jpg             # User avatar
└── README.md           # Documentation
```

---

## ⚙️ Installation & Setup

```bash
# Clone the repo
git clone <your-repo-url>
cd einstein-chat

# Create virtual environment
python -m venv venv
source venv/bin/activate  # (or venv\Scripts\activate on Windows)

# Install dependencies
pip install -r requirements.txt

# Add your API key
cp .env.example .env
# Edit .env with your GEMINI_API_KEY

# Run the app
python main.py
```

---

## 💡 Key Features

* 🎭 Persona-driven responses (Einstein-style reasoning)
* 🧠 Context-aware conversations using chat history
* ⚡ Fast inference with Gemini Flash model
* 🎨 Clean UI with avatars and theming
* 🔐 Secure API key handling

---

## ⚠️ Current Limitations & Improvements

### Issues

* Assistant messages are incorrectly mapped as `HumanMessage` in history
* No persistence (chat resets on refresh)
* No streaming responses

### Suggested Enhancements

* Fix message role handling:

  ```python
  AIMessage(content=item['content'])
  ```
* Add memory persistence (Redis / local storage)
* Implement streaming responses for better UX
* Add deployment (Hugging Face Spaces / Docker)
* Introduce multi-persona switching

---

## 📸 Demo

![App Preview](app_preview.png)

---

## 🧩 Tech Stack

* **Python**
* **LangChain**
* **Google Gemini API**
* **Gradio**
* **python-dotenv**

---

## 📌 Use Cases

* AI persona simulations
* Educational assistants
* Conversational UX prototypes
* LLM integration demos for portfolios

---

## 📄 License

MIT License — feel free to use and modify.

---

## 🤝 Contribution

Open to improvements and feature additions. Fork and submit a PR.

---

## ✨ Closing Note

This project emphasizes **clean architecture, secure API usage, and practical LLM integration** — exactly what recruiters look for in modern AI/ML portfolios.
