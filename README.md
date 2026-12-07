# 🌐 AI Language Translation Tool (CodeAlpha_LanguageTranslationTool)

A web-based multi-language translation application built using **Python**, **Streamlit**, and **Deep-Translator** as part of the **CodeAlpha Artificial Intelligence Internship**.

![App Screenshot](screenshot.png)

## ✨ Key Features
* **Multi-Language Support:** Translate text across 100+ languages dynamically fetched via `deep-translator`.
* **Automatic Language Detection:** Includes an `Auto Detect` mode for source text alongside explicit language selection.
* **Resilient Dual-Engine Fallback:** Uses Google Translator as the primary translation engine and automatically switches to MyMemory Translator if rate limits occur.
* **One-Click Copy & Download:** Displays translated text in a copyable code block and provides a `.txt` download button for saving outputs.
* **Input Validation & Error Handling:** Gracefully handles empty text submissions, identical source/target selections, and network interruptions.

## 🛠️ Technologies Used
* **Python 3**
* **Streamlit** (Interactive Web UI)
* **Deep-Translator** (Free integration with Google Translate and MyMemory translation services)

## 📁 Project Structure
* `app.py` - Main Streamlit web application
* `requirements.txt` - Python dependencies
* `screenshot.png` - Application UI preview
* `.gitignore` - Files excluded from version control
* `README.md` - Project documentation

## 🚀 How to Run Locally

1. **Clone the repository:**
   `git clone https://github.com/SURAJ-GIT-16/CodeAlpha_LanguageTranslationTool.git`
   `cd CodeAlpha_LanguageTranslationTool`

2. **Create and activate a virtual environment:**
   `python -m venv venv`
   `venv\Scripts\activate`

3. **Install dependencies:**
   `pip install -r requirements.txt`

4. **Run the Streamlit app:**
   `python -m streamlit run app.py`