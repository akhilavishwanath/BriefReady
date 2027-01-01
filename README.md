# BriefReady
### AI-Powered Project Clarification Assistant

**From unclear ideas to clear project plans.**

<p align="center">
  <a href="https://brief-ready-pearl-omega.vercel.app/"><strong>🚀 LIVE DEMO — TRY BRIEFREADY</strong></a>
</p>

<p align="center">
  Transform ambiguous client requests into structured, actionable project briefs before development begins.
</p>

---

## Overview

BriefReady is an AI-powered requirement intelligence workspace designed to bridge the communication gap between clients and development teams.

Client requests are often vague, incomplete, or contradictory. BriefReady uses Google Gemini AI to analyse these requests, identify requirement gaps, highlight conflicting statements, and generate targeted clarification questions.

Instead of allowing developers to make assumptions, BriefReady helps turn initial project ideas into clearer requirements and an editable project brief.

**The goal: Better requirement understanding before development starts.**

## 🔴 Problem Statement

Software projects frequently begin with incomplete or poorly defined client requirements.

This can result in:

- Miscommunication between clients and developers.
- Unclear project scope and expectations.
- Conflicting or misunderstood requirements.
- Unexpected changes during development.
- Delays, increased costs, and rework.
- Difficulty identifying what information is still needed.

Traditional requirement gathering often depends on manual review and repeated client discussions.

## 💡 Our Solution

BriefReady provides an AI-powered workspace that analyses the original client request and organises its information into meaningful requirement categories.

It combines Gemini-powered analysis with structured requirement processing to help users understand:

- What the client has explicitly requested.
- Which requirements need further explanation.
- What essential information is missing.
- Which statements may contain contradictions.
- What questions should be asked before development.

The result is a structured, editable project brief that supports better project planning and communication.

## ✨ Key Features

| Feature | Description |
|---|---|
| AI-Powered Analysis | Uses Google Gemini to analyse client project requests. |
| Requirement Classification | Separates requirements into Confirmed, Unclear, and Missing categories. |
| Evidence-Based Analysis | Displays original client statements supporting identified requirements. |
| Vague Term Detection | Highlights subjective terms such as modern, attractive, and user-friendly. |
| Contradiction Identification | Detects conflicting requirements that need client clarification. |
| Clarification Questions | Generates prioritised questions to resolve uncertainty. |
| Project Readiness Indicator | Provides an informational view of requirement completeness. |
| Editable Project Brief | Allows users to review and modify the generated brief. |
| Deliverables Checklist | Organises project deliverables and tracks completion progress. |
| Export Options | Copy the brief, download TXT, and export Markdown. |
| Responsive Interface | Supports desktop and mobile screen sizes. |

## ⚙️ How BriefReady Works

1. **Submit:** The user enters an original client project request.
2. **Analyse:** The frontend sends the request to the FastAPI backend.
3. **Understand:** Google Gemini analyses the project description.
4. **Classify:** Requirements are organised into confirmed, unclear, and missing categories.
5. **Detect:** Vague expressions and contradictory statements are highlighted.
6. **Clarify:** Prioritised questions are generated to address uncertainty.
7. **Structure:** BriefReady creates an editable project brief and deliverables checklist.
8. **Export:** Users can copy or download the structured project brief.

## 🏗️ System Architecture

```text
       CLIENT PROJECT REQUEST
                 |
                 v
        REACT FRONTEND
                 |
                 v
          FASTAPI BACKEND
                 |
                 v
          GOOGLE GEMINI AI
                 |
                 v
       REQUIREMENT ANALYSIS
                 |
       +---------+---------+
       |         |         |
       v         v         v
    Confirmed  Unclear   Missing
       |         |         |
       +---------+---------+
                 |
                 v
      VAGUE TERM & CONTRADICTION
             DETECTION
                 |
                 v
       CLARIFICATION QUESTIONS
                 |
                 v
        STRUCTURED PROJECT BRIEF
                 |
          +------+------+
          |             |
          v             v
     EDIT BRIEF    DELIVERABLES
          |         CHECKLIST
          |
          v
      EXPORT OPTIONS
```

## 🛠️ Technology Stack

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

### Tools and Deployment
- Git and GitHub
- Visual Studio Code
- Vercel – Frontend Hosting
- Render – Backend Hosting

## 📁 Project Structure

```text
BriefReady/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── ai_service.py
│   │   ├── analyzer.py
│   │   └── schemas.py
│   │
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

## 🚀 Live Deployment

| Component | Platform | Link |
|---|---|---|
| Frontend Application | Vercel | [Open BriefReady](https://brief-ready-pearl-omega.vercel.app/) |
| Backend API | Render | [Backend Service](https://briefready-backend-au2r.onrender.com/) |
| Backend Health | Render | [Health Check](https://briefready-backend-au2r.onrender.com/health) |
| Source Code | GitHub | [View Repository](https://github.com/akhilavishwanath/BriefReady) |

**Try it yourself:** Open the live application and test the Vague Website, E-commerce Website, and Contradictory Request examples.

## 💻 Getting Started Locally

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- Google Gemini API key
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/akhilavishwanath/BriefReady.git
cd BriefReady
```

### 2. Configure the Backend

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

Start the backend:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Backend API documentation:

`http://127.0.0.1:8000/docs`

### 3. Configure the Frontend

Open another terminal from the project root:

```bash
npm install
```

Create a `.env` file in the root directory:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm run dev
```

Open the local application at:

`http://localhost:5173`

## 🔌 API Endpoint

### `POST /analyze`

Analyses a submitted client project description and returns structured requirement information.

**Example request:**

```json
{
  "project_description": "I need a website for my business."
}
```

The backend processes the request and returns analysis information used to generate the project brief and clarification workflow.

## 🔐 Security and Privacy

- Gemini API credentials are configured on the backend.
- API keys should never be exposed in frontend source code.
- Environment files containing credentials should not be committed to GitHub.
- Users are advised not to submit sensitive or confidential client information.

## 🔮 Future Scope

Potential improvements include:

- More advanced contradiction detection.
- Stronger evidence and exact-quote validation.
- Multilingual client requirement analysis.
- Additional project brief export formats.
- Improved project scope and acceptance criteria generation.
- More detailed requirement dependency analysis.

## 👥 Team

**Team Name:** Tech Titans

**Project Name:** BriefReady

**Hackathon:** CodeOfDuty Hackathon

### Team Members

- **Akhila Vishwanath**
- **Akshara Thakur**

## 🎯 Our Vision

BriefReady aims to make requirement gathering more structured, transparent, and efficient.

By identifying uncertainty before development begins, we want to help developers spend less time making assumptions and more time building the right solution.

---

<p align="center">
  <strong>BriefReady — Turning uncertainty into clarity before development begins.</strong>
</p>

<p align="center">
  🚀 <a href="https://brief-ready-pearl-omega.vercel.app/">Try the Live Demo</a> ·
  💻 <a href="https://github.com/akhilavishwanath/BriefReady">Explore the Source Code</a>
</p>