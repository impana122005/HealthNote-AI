# HealthNote AI – Clinical Notes Summarization

## About the Project

HealthNote AI is an AI-powered clinical note summarization system designed to simplify medical documentation. It helps users understand lengthy clinical notes by converting them into short, structured, and easy-to-understand summaries.

The application also provides an interactive chatbot that allows users to ask questions based on uploaded clinical notes.

## Features

- **Clinical Note Upload:** Upload clinical notes in PDF and TXT formats.
- **AI Summarization:** Generate short, medium, and detailed summaries.
- **Interactive Chatbot:** Ask questions about uploaded clinical notes.
- **Key Information Extraction:** Extract important patient and clinical details.
- **Multilingual Support:** Translate summaries into English, Kannada, Hindi, Tamil, and Telugu.
- **Important Detail Highlighting:** Highlight important medical information.
- **Clinical Report Comparison:** Compare two clinical reports.
- **PDF Download:** Download generated summaries as PDF files.
- **Sample Case:** Try the application using a sample clinical case.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Natural Language Processing (NLP)
- PyPDF
- ReportLab
- Python-dotenv

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/impana122005/HealthNote-AI.git
```

### 2. Navigate to the Project Folder

```bash
cd HealthNote-AI
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API Key

Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_model_name
```

Replace the placeholder values with your own Gemini API key and supported model name.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## Project Structure

```text
HealthNote-AI/
│
├── app.py
├── app_backup.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

**Note:** `.env` should remain local and must not be uploaded to GitHub.

## Purpose

The main objective of HealthNote AI is to reduce the effort required to review lengthy clinical documents, improve accessibility to important medical information, and support efficient understanding of clinical notes.

## Disclaimer

HealthNote AI is an educational prototype. It is intended to assist with understanding clinical documentation and should not replace professional medical judgment, diagnosis, or treatment decisions.

## Screenshots

### Dashboard
![HealthNote AI Dashboard](screenshots/Dashboard.png)

### AI Response
![HealthNote AI Response](screenshots/Response.png)

## Project Demo

Watch the complete demonstration of HealthNote AI:

[▶ Watch HealthNote AI – Screen Recording](https://drive.google.com/file/d/16T4K8xx3z8BIv4OvMgGUCFSnwZkJTCMg/view?usp=drivesdk)
