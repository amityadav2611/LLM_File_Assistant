# 📁 LLM File Assistant

An intelligent file assistant powered by LLM tool calling. This project enables reading, searching, and managing resume files (PDF, DOCX, TXT) using structured tools integrated with an LLM.

---

## 🚀 Features

* 📄 Read files (PDF, DOCX, TXT)
* 🔍 Search keywords inside files with context
* 📂 List files with metadata
* ✍️ Write / generate new files
* 🤖 LLM-based tool calling (function calling)
* ⚠️ Graceful error handling

---

## 🧠 Learning Objectives

* Understand LLM function/tool calling
* Implement structured tool interfaces
* Handle file I/O operations programmatically
* Parse and validate documents

---

## 📁 Project Structure

```
llm-file-assistant/
│
├── fs_tools.py
├── llm_file_assistant.py
├── requirements.txt
├── .env
│
├── utils/
│   ├── parser.py
│   └── logger.py
│
├── data/
│   └── resumes/
│       ├── resume1.txt
│       ├── resume2.txt
│       └── ...
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```
git clone <your-repo-url>
cd llm-file-assistant
```

---

### 2️⃣ Create virtual environment

```
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Setup environment variables

Create `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

⚠️ Do NOT use `export` inside `.env`

---

### 5️⃣ Run the application

```
python llm_file_assistant.py
```

---

## 💬 Example Queries

Run the program and try:

```
List files in data/resumes
```

```
Read file data/resumes/resume1.txt
```

```
Find resumes mentioning Python
```

```
Create a summary file for data/resumes/resume1.txt
```

---

## 🧪 Expected Output

* List of files in directory
* Extracted content from resume files
* Matching keyword results with context
* Generated output files

---

## ⚠️ Known Issues

### 1. Quota / Billing Error

```
RateLimitError: insufficient_quota
```

👉 Cause: No API credits available
👉 Solution: Add billing in OpenAI dashboard

---

### 2. API Key Not Found

```
OPENAI_API_KEY not found
```

👉 Ensure `.env` file is correctly configured

---

## 🔄 Mock Mode (For Demo Without API)

If API quota is not available, replace LLM call with:

```python
def run_assistant(query: str):
    if "list" in query.lower():
        return list_files("data/resumes")
    elif "read" in query.lower():
        return read_file("data/resumes/resume1.txt")
    elif "python" in query.lower():
        return search_in_file("data/resumes/resume1.txt", "Python")
    else:
        return "Mock response working"
```

---

## 📦 Requirements

```
openai
python-docx
PyPDF2
python-dotenv
```

---

## 🔐 Security Best Practices

* Never commit `.env` file
* Store API keys securely
* Use environment variables for secrets

---

## 🎥 Demo Flow

1. Start application
2. Ask to list resumes
3. Search for Python resumes
4. Read a resume
5. Generate summary file

---

## 🧠 Architecture Overview

```
User Query
   ↓
LLM (Tool Selection)
   ↓
Function Call (fs_tools)
   ↓
Structured Response (JSON)
   ↓
LLM Final Output
```

---

## 🎯 Key Concepts

* Function Calling
* Tool Abstraction
* Structured JSON responses
* File Processing Pipelines

---

## 🚀 Future Enhancements

* 🔥 FastAPI backend
* 🔥 Vector database (FAISS)
* 🔥 Resume ranking system
* 🔥 Multi-file summarization
* 🔥 UI dashboard

---

## 👨‍💻 Author

Amit Yadav

---

## ⭐ Conclusion

This project demonstrates how LLMs can interact with external tools to perform real-world tasks like file processing, search, and automation using structured function calling.
