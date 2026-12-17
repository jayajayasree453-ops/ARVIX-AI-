# ARVIX AI – Personal Desktop AI Assistant

ARVIX AI is an AI-powered personal desktop assistant developed using Python, FastAPI, React, and Ollama. It helps users interact with an AI assistant through text and voice.

## Features

- AI-powered conversations using Ollama.
- Voice input using Speech Recognition.
- Text-to-speech responses.
- Personal memory using SQLite.
- Desktop application automation.
- React-based user interface.
- FastAPI backend and REST API endpoints.

## Technologies Used

**Frontend**
- React
- Vite
- JavaScript
- HTML and CSS

**Backend**
- Python
- FastAPI
- Uvicorn
- SQLite
- Requests

**AI and Voice**
- Ollama (Llama 3.2)
- SpeechRecognition
- pyttsx3
- SoundDevice
- SoundFile

## Project Structure

```text
ARVIX_AI/
│
├── backend/
│   ├── assistant.py
│   ├── automation.py
│   ├── main.py
│   ├── memory.py
│   ├── voice.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## Requirements

- Python
- Node.js and npm
- Ollama
- Git

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jayajayasree453-ops/ARVIX-AI-.git
cd ARVIX-AI-
```

### 2. Create and Activate Virtual Environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Backend Dependencies

```bash
python -m pip install -r backend/requirements.txt
```

### 4. Set Up Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running.

### 5. Start the Backend

From the project root directory:

```bash
python -m uvicorn main:app --reload --app-dir backend
```

### 6. Start the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite in your browser.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| POST | `/chat` | AI chat |
| POST | `/voice/listen` | Voice input |

## Project Information

- **Project Name:** ARVIX AI
- **Project Type:** Full-Stack AI Desktop Assistant
- **Developer:** Jaya (Jayasree)
- **Education:** B.Tech – Computer Science and Engineering
- **Development:** Individual Project
- **Status:** Developed

## Future Enhancements

- Improved AI capabilities.
- More desktop automation features.
- Enhanced voice interaction.
- Additional AI integrations.

---

**ARVIX AI – Your Personal AI Desktop Assistant.**