
# Texer — AI Text Summarization Platform

Texer is an AI-powered web application that generates clear, concise summaries from large text inputs. It helps users quickly understand lengthy content by extracting key ideas and presenting them in a structured and readable format.

Texer focuses on **clarity, relevance, and customization**, allowing users to control summary length and revisit previously generated summaries through a built-in history system.

---

# ✨ Features

* 🧠 **AI-powered summarization** using Large Language Models
* 📏 **Custom summary length** (short, medium, detailed)
* 🕘 **Summary history tracking** for revisiting previous results
* ⚡ **Fast API-based summarization** with Groq LLM
* 🎨 **Clean and simple interface** for easy usage
* 🔐 Secure API key management using environment variables

---

# 🚀 Why Texer Is Different

Most summarization tools only reduce text length. Texer focuses on **understanding context and extracting meaningful information**.

By combining intelligent summarization with customizable output length and persistent history, Texer works more like a **smart reading assistant** rather than a simple text compressor.

It is especially useful for:

* Students reviewing long study material
* Professionals summarizing reports
* Researchers scanning large documents quickly

---

# 🛠️ Tech Stack

Frontend

* React / HTML / CSS

Backend

* Python
* Flask API

AI Model

* Groq LLM (Llama 3)

Other Tools

* Python environment variables (.env)
* JSON-based summary history storage

---

# ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/DISHAPATIL2604/Texer--AI-Text-Summarizer.git
```

### 2. Navigate to the project directory

```bash
cd Texer--AI-Text-Summarizer
```

### 3. Install backend dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Create environment file

Create a `.env` file inside the **backend folder**:

```
GROQ_API_KEY=your_api_key_here
```

### 5. Run the backend server

```bash
python backend/app.py
```

### 6. Run the frontend

```bash
cd frontend
npm install
npm start
```

---

# 📂 Project Structure

```
Texer--AI-Text-Summarizer
│
├── backend
│   ├── app.py
│   ├── summarizer.py
│   ├── history.json
│   └── .env.example
│
├── frontend
│   ├── src
│   ├── public
│   └── package.json
│
├── README.md
└── .gitignore
```

---

# 🔮 Future Enhancements

* User authentication system
* Cloud-based summary storage
* Export summaries as PDF or TXT
* Multi-language summarization
* Document upload support (PDF, DOCX)

---

# 📌 About

Texer is designed to simplify information by transforming long text into **clear, customizable summaries**, helping users save time and focus on the most important insights.

---

If you want, I can also help you add **three things that make GitHub AI projects look much more professional**:

* project **demo screenshots**
* **architecture diagram**
* **API documentation section**

These small additions make recruiters immediately take the project more seriously.
