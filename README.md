# 🌐 AI Language Translation Tool (CodeAlpha_LanguageTranslationTool)

A web-based multi-language translation application built using **Python**, **Streamlit**, and **Deep-Translator** as part of the **CodeAlpha Artificial Intelligence Internship**.

![App Screenshot](screenshot.png)

## ✨ Key Features
* **Multi-Language Support:** Translate text across 100+ languages dynamically fetched via `deep-translator`.
* **Automatic Language Detection:** Includes an `Auto Detect` mode for source text alongside explicit language selection.
* **Resilient Dual-Engine Fallback:** Uses Google Translator as the primary translation engine and attempts MyMemory Translator as a fallback if Google translation fails with a manually selected source language. When Auto Detect is selected and Google fails, users are prompted to select the source language manually.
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

## Installation

1. Clone the repository:

```powershell
git clone https://github.com/SURAJ-GIT-16/CodeAlpha_LanguageTranslationTool.git
```

2. Navigate to the project directory:

```powershell
cd CodeAlpha_LanguageTranslationTool
```

3. Create a virtual environment:

```powershell
python -m venv venv
```

4. Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install the required dependencies:

```powershell
pip install -r requirements.txt
```

## Run the Application

Start the Streamlit application using:

```powershell
python -m streamlit run app.py
```
