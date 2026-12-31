
# BriefReady
### AI-Powered Project Clarification Assistant

**From unclear ideas to clear project plans.**

BriefReady is an AI-powered requirement intelligence workspace that transforms vague client requests into structured, actionable project briefs.

It helps developers and project teams understand what clients actually need before development begins by identifying confirmed requirements, unclear statements, missing information, and questions that need clarification.

---

## Problem Statement

Client project requests are often incomplete, ambiguous, or contradictory.

Starting development without understanding these requirements can lead to:
- Miscommunication between clients and developers.
- Unclear project scope.
- Unexpected changes during development.
- Delays and budget overruns.
- Incorrect assumptions about expected functionality.

## Our Solution

BriefReady analyses the original client request and organises the information into a structured project-planning workspace.

It uses Google Gemini AI to identify and classify requirements while preserving the client's original statements.

## Key Features

- **AI-Powered Analysis:** Analyses client requests using Google Gemini.
- **Requirement Classification:** Categorises information into confirmed, unclear, and missing requirements.
- **Vague Term Detection:** Highlights subjective expressions such as modern, attractive, and user-friendly.
- **Evidence-Based Analysis:** Displays original client statements as supporting evidence.
- **Contradiction Identification:** Highlights conflicting requirements that need clarification.
- **Client Clarification Questions:** Generates prioritised questions to resolve uncertainty.
- **Editable Project Brief:** Provides a structured brief that users can review and modify.
- **Deliverables Checklist:** Helps track project deliverables and completion.
- **Export Options:** Copy the brief, download it as TXT, or export Markdown.
- **Responsive Interface:** Designed to work across desktop and mobile screens.
- **Privacy Disclosure:** Informs users not to submit sensitive or confidential information.

## How It Works

1. The user pastes the original client project request.
2. BriefReady sends the request to the backend API.
3. Google Gemini analyses the request.
4. Requirements are classified as confirmed, unclear, or missing.
5. Vague terms and potential contradictions are identified.
6. Clarification questions are generated.
7. An editable project brief and deliverables checklist are presented.

## Technology Stack

### Frontend
- React
- Vite
- JavaScript
- Tailwind CSS

### Backend
- Python
- FastAPI
- Pydantic
- Google Gemini API

### Development and Deployment
- Git and GitHub
- Render (backend deployment)
- Vercel (frontend deployment)

## Project Structure

```text
BriefReady/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── ai_service.py
│   │   └── schemas.py
│   ├── requirements.txt
│   └── .env
│
├── src/
│   ├── services/
│   │   └── analysisApi.js
│   └── App.jsx
│
├── public/
├── index.html
├── package.json
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/akhilavishwanath/BriefReady.git
cd BriefReady
```

### 2. Set up the backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file inside the `backend` directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your actual API key to GitHub.

Start the backend:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Backend API documentation:

```text
http://127.0.0.1:8000/docs
```

### 3. Set up the frontend

Open another terminal:

```bash
cd BriefReady
npm install
```

Create a `.env` file in the project root:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm run dev
```

Open:

```text
http://localhost:5173
```

## API

### POST `/analyze`

Analyses a client project request and returns structured requirement information.

Example request:

```json
{
  "project_description": "I need a website for my business."
}
```

The backend validates the input and returns the analysis used by the frontend.

## Security and Privacy

- The Gemini API key is stored on the backend.
- API credentials should never be exposed in frontend source code.
- Users are advised not to submit sensitive or confidential information.
- Environment files containing secrets must not be committed to the repository.

## Future Improvements

- More advanced zero-assumption validation.
- Stronger exact-quote verification.
- Improved contradiction detection.
- Additional project brief export formats.
- More detailed project scope and acceptance criteria.
- Enhanced multilingual client request analysis.

## Team

**Team Name:** Tech Titans

**Project:** BriefReady

**Developed for:** CodeOfDuty Hackathon

## Author

**Akhila Vishwanath**
**Akshara Thakur**


---

*BriefReady — Turning uncertainty into clarity before development begins.*
