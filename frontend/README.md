# ARVIX AI – Personal AI Desktop Assistant

ARVIX AI is an AI-powered personal desktop assistant developed using Python, FastAPI, React, and Ollama. It provides intelligent conversations, voice interaction, personal memory management, and desktop automation through an interactive web interface.

## Features

- **AI Conversations:** Chat with the Llama 3.2 model using Ollama.
- **Voice Recognition:** Interact with the assistant using voice input.
- **Text-to-Speech:** Get spoken responses from the assistant.
- **Personal Memory:** Store and retrieve personal information using SQLite.
- **Desktop Automation:** Open and manage desktop applications.
- **Interactive Frontend:** User-friendly interface built with React.
- **REST API:** Backend services powered by FastAPI.

## Technologies Used

### Frontend
- React
- Vite
- JavaScript
- HTML
- CSS

### Backend
- Python
- FastAPI
- Uvicorn
- SQLite
- Requests

### AI and Voice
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

Before running the project, install:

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

### 2. Set Up the Python Backend

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
python -m pip install -r backend/requirements.txt
```

### 3. Set Up Ollama

Install Ollama and download the required model:

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running before starting the assistant.

### 4. Set Up the Frontend

Open a new terminal:

```bash
cd frontend
npm install
```

## Running the Project

### Start the Backend

From the project root directory, activate the virtual environment and run:

```bash
python -m uvicorn main:app --reload --app-dir backend
```

### Start the Frontend

Open another terminal:

```bash
cd frontend
npm run dev
```

Open the local URL displayed by Vite in your browser.

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Root endpoint |
| `/health` | Health check |
| `/chat` | AI chat |
| `/voice/listen` | Voice interaction |

## Developer

**Jaya (Jayasree)**

B.Tech – Computer Science and Engineering

## Project Information

- **Project Name:** ARVIX AI
- **Project Type:** Individual Full-Stack AI Project
- **Domain:** Artificial Intelligence and Full-Stack Development
- **Status:** Developed

---

*Built with Python, React, FastAPI, and Ollama.*