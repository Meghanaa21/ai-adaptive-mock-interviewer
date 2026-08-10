# AI Adaptive Mock Interviewer — Architecture

## 1. Project Overview

AI Adaptive Mock Interviewer is a web-based platform that simulates realistic job interviews using AI.

The system takes:
- Candidate resume
- Target job description
- Candidate answers
- Optional voice/audio input

and uses this information to create a personalized and adaptive interview.

The platform should not behave like a fixed list of questions.

The next question should depend on:
- Target job
- Resume
- Previous answer
- Detected strengths
- Detected weaknesses
- Interview progress

The final result should provide personalized feedback rather than generic feedback.

## 2. Technology Stack

### Frontend
- React
- Vite
- JavaScript
- CSS
- Browser APIs for microphone access
- Fetch/Axios for backend communication

### Backend
- Python
- FastAPI
- Uvicorn
- SQLAlchemy

### Database
- PostgreSQL

### AI Layer
The AI layer is responsible for:
- Question generation
- Follow-up questions
- Answer evaluation
- Resume analysis
- Job description analysis
- Personalized feedback

The AI provider should be accessed through a backend service rather than directly from the frontend.

API keys must never be exposed to the frontend.

### Voice Layer
Responsible for:
- Speech-to-text
- Text-to-speech
- Optional audio/communication analysis

## 3. High-Level Architecture

```text
                    ┌─────────────────────┐
                    │       React         │
                    │      Frontend       │
                    └──────────┬──────────┘
                               │
                         HTTP / JSON
                               │
                               ▼
                    ┌─────────────────────┐
                    │       FastAPI       │
                    │       Backend       │
                    └──────────┬──────────┘
                               │
             ┌─────────────────┼─────────────────┐
             │                 │                 │
             ▼                 ▼                 ▼
      ┌────────────┐    ┌─────────────┐   ┌─────────────┐
      │ PostgreSQL │    │  AI Service │   │ Voice       │
      │            │    │             │   │ Services    │
      └────────────┘    └─────────────┘   └─────────────┘
```

## 4. Backend Responsibilities

FastAPI handles:
- Authentication
- User management
- Resume uploads
- Resume parsing
- Job description processing
- Resume-JD matching
- Interview sessions
- Question generation
- Answer submission
- Answer evaluation
- Performance analysis
- Dashboard data

Business logic should remain in service modules rather than being placed directly inside API routes.

## 5. Frontend Responsibilities

React handles:
- User interface
- Authentication screens
- Dashboard
- Resume upload
- Job description input
- Match analysis display
- Interview interface
- Voice interview interface
- Results
- Performance history

The frontend should not contain secrets or direct AI provider credentials.

## 6. Main Data Flow

### Resume/JD Flow

```text
Resume
   ↓
Frontend Upload
   ↓
FastAPI
   ↓
Resume Parser
   ↓
Skill Extraction
   ↓
JD Parser
   ↓
Resume-JD Matcher
   ↓
Job Fit Analysis
   ↓
Frontend Results
```

### Interview Flow

```text
Interview Setup
       ↓
Resume + JD + User Profile
       ↓
Interview Engine
       ↓
Generate Question
       ↓
Candidate Answer
       ↓
Evaluate Answer
       ↓
Update Interview Context
       ↓
Generate Adaptive Follow-up
       ↓
Repeat
       ↓
Final Evaluation
       ↓
Personalized Recommendations
```

## 7. Core Backend Modules

### Authentication
Handles:
- Registration
- Login
- Password hashing
- JWT authentication
- Protected routes

### Resume/JD Processing
Handles:
- File extraction
- Text processing
- Skill extraction
- Resume-JD matching
- Job fit analysis

### Interview Engine
Handles:
- Interview creation
- Question generation
- Adaptive follow-ups
- Interview state
- Answer evaluation

### AI Layer
Contains:
- LLM client
- Prompt management
- Question generator
- Answer evaluator
- Follow-up generator
- Coaching/recommendation logic

### Voice Layer
Contains:
- Speech-to-text
- Text-to-speech
- Audio analysis

### Analysis Layer
Contains:
- NLP analysis
- Communication analysis
- Scoring
- Recommendations

## 8. Confidence Indicator

The platform may provide an estimated communication/confidence indicator.

This must NOT be presented as a psychological diagnosis or scientifically validated personality measurement.

It should be based only on observable signals such as:
- Answer structure
- Completeness
- Excessive filler words
- Hesitation patterns where available
- Speech pace where available
- Consistency
- Clarity

The UI should clearly communicate that this is an estimate intended for interview practice.

## 9. Security Principles

- Never expose API keys to frontend.
- Never commit `.env`.
- Passwords must be hashed.
- Protected APIs require authentication.
- Validate uploaded files.
- Validate API inputs.
- Avoid storing unnecessary sensitive information.
