# 📄 Legal Document Review App

An AI-powered web application built using Streamlit that allows users to upload legal documents (PDFs), extract text, ask questions, and generate summaries using semantic search.

---

## 🚀 Features

* 📂 Upload PDF legal documents
* 📖 Extract and preview document text
* ❓ Ask questions about the document (semantic search)
* 🧠 AI-powered answers using LLM
* 📌 Generate document summaries
* 🔐 Secure API key handling
* ☁️ Deployable on Streamlit Community Cloud

---

## 🛠️ Tech Stack

* Python
* Streamlit
* LangChain
* OpenAI API
* FAISS (Vector Database)
* PyPDF2

---

## 📁 Project Structure

```
legal-doc-app/
│
├── app.py              # Main Streamlit app
├── requirements.txt    # Dependencies
├── README.md           # Project documentation
```

---

## ⚙️ Setup Instructions (Local)

### 1. Clone the repository

```
git clone https://github.com/your-username/legal-doc-app.git
cd legal-doc-app
```

---

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

### 3. Add your API Key

Create a `.env` file in the root folder:

```
OPENAI_API_KEY=your_api_key_here
```

---

### 4. Run the app

```
streamlit run app.py
```

---

## ☁️ Deployment (Streamlit Cloud)

1. Push your code to GitHub
2. Go to Streamlit Community Cloud
3. Click **New App**
4. Select your repository
5. Add your API key in **Secrets**:

```
OPENAI_API_KEY = "your_api_key_here"
```

---

## 💡 Sample Use Cases

* Upload a Service Agreement
  → “What are the termination terms?”

* Upload an NDA
  → “What is the confidentiality duration?”

* Upload a Licensing Contract
  → Generate summary of obligations and payments

---

## ⚠️ Notes

* Only text-based PDFs are supported
* Scanned/image PDFs may not work properly
* Ensure your API key is valid

---

## 🔮 Future Improvements

* Multi-document support
* Chat-style interface
* Highlight relevant clauses
* Support for scanned PDFs (OCR)

---

## 👨‍💻 Author

Monal K

---

## ⭐ Acknowledgements

* OpenAI
* LangChain
* Streamlit

---
