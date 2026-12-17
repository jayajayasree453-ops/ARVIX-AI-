# ARVIX AI - Personal Desktop AI Assistant

ARVIX AI is a personal AI-powered desktop assistant developed using Python, FastAPI, React, and Ollama. It allows users to interact with an AI assistant through text and voice while providing personal memory and desktop automation capabilities.

The project combines a React-based frontend with a Python backend and a locally running Large Language Model (LLM).

## Features

- **AI Chat:** Interact with an AI assistant using natural language.
- **Voice Interaction:** Capture voice input using speech recognition.
- **Text-to-Speech:** Receive spoken responses from the assistant.
- **Personal Memory:** Store and retrieve personal information.
- **Desktop Automation:** Perform supported desktop tasks using Python.
- **Modern Dashboard:** Interact through a React-based user interface.
- **Local AI Integration:** Generate AI responses using Ollama and Llama 3.2.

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
- Requests

### AI and Voice
- Ollama
- Llama 3.2
- SpeechRecognition
- pyttsx3
- SoundDevice
- SoundFile

### Storage
- JSON-based personal memory storage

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
│   │   ├── assets/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── data/                  # Local runtime data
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
```

Navigate to the project directory:

```bash
cd ARVIX-AI-
```

### 2. Create a Python Virtual Environment

```bash
python -m venv venv
```

Activate the environment using Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Backend Dependencies

```bash
python -m pip install -r backend/requirements.txt
```

### 4. Set Up Ollama

Install Ollama and download the Llama 3.2 model:

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running before using the AI chat functionality.

### 5. Start the Backend

From the project root directory, run:

```bash
python -m uvicorn main:app --reload --app-dir backend
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Start the Frontend

Open a second terminal and run:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed in the terminal by Vite.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Backend health check |
| POST | `/chat` | AI chat interaction |
| POST | `/voice/listen` | Voice input interaction |

## Project Information

| Field | Details |
|---|---|
| Project Name | ARVIX AI |
| Project Type | Full-Stack AI Desktop Assistant |
| Developer | Jayasree |
| Development | Individual Project |
| Backend | Python and FastAPI |
| Frontend | React and Vite |
| AI Model | Llama 3.2 |
| AI Runtime | Ollama |

## Future Enhancements

- Enhance AI conversational capabilities.
- Improve personal memory functionality.
- Add more desktop automation features.
- Improve voice recognition and response quality.
- Integrate additional AI capabilities.

## Author

**Jayasree**

B.Tech - Computer Science and Engineering

GitHub: [jayajayasree453-ops](https://github.com/jayajayasree453-ops)

---

**ARVIX AI - Your Personal AI Desktop Assistant.**