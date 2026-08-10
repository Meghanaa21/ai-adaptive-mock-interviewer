# AI Adaptive Mock Interviewer — API Design

## 1. API

Backend framework:

FastAPI

Base URL during development:

`http://localhost:8000`

The frontend communicates with the backend through HTTP APIs.

## 2. Authentication

### POST /api/auth/register

Creates a new user.

Request:

```json
{
  "name": "Candidate",
  "email": "candidate@example.com",
  "password": "password"
}
```

Response:

User information without password.

Authentication:

Not required.

### POST /api/auth/login

Authenticates a user.

Request:

```json
{
  "email": "candidate@example.com",
  "password": "password"
}
```

Response:

JWT access token.

Authentication:

Not required.

## 3. Users

### GET /api/users/me

Returns the currently authenticated user.

Authentication:

Required.

## 4. Resumes

### POST /api/resumes

Uploads a resume.

Input:

Multipart file.

Supported formats should initially focus on PDF.

Authentication:

Required.

### GET /api/resumes

Returns the user's resumes.

Authentication:

Required.

### GET /api/resumes/{resume_id}

Returns resume information and extracted data.

Authentication:

Required.

## 5. Job Descriptions

### POST /api/job-descriptions

Creates a job description.

Request:

```json
{
  "title": "Software Engineer",
  "company": "Example Company",
  "description": "..."
}
```

Authentication:

Required.

### GET /api/job-descriptions

Returns the user's job descriptions.

Authentication:

Required.

## 6. Analysis

### POST /api/analysis/resume-job

Analyzes resume relevance against a job description.

Input:

```json
{
  "resume_id": 1,
  "job_description_id": 1
}
```

Response should contain:
- Match score
- Matching skills
- Missing skills
- Relevant experience
- Job fit explanation

Authentication:

Required.

## 7. Interviews

### POST /api/interviews

Creates an interview session.

Input:

```json
{
  "resume_id": 1,
  "job_description_id": 1,
  "interview_type": "technical"
}
```

Authentication:

Required.

### GET /api/interviews/{interview_id}

Returns interview state.

Authentication:

Required.

### POST /api/interviews/{interview_id}/answer

Submits an answer.

Input may contain:

```json
{
  "question_id": 1,
  "answer": "Candidate answer..."
}
```

Response should contain:
- Answer evaluation
- Next question
- Current interview progress

Authentication:

Required.

### POST /api/interviews/{interview_id}/complete

Completes an interview.

Authentication:

Required.

## 8. Results

### GET /api/interviews/{interview_id}/results

Returns final interview evaluation.

Response may contain:
- Overall score
- Technical score
- Communication score
- Confidence indicator
- Strengths
- Weaknesses
- Recommendations

Authentication:

Required.

## 9. Dashboard

### GET /api/dashboard

Returns user performance summary.

Possible information:
- Number of interviews
- Average score
- Recent interviews
- Strengths
- Common weaknesses
- Skill gaps
- Progress over time

Authentication:

Required.

## 10. API Principles

- Validate all inputs.
- Return appropriate HTTP status codes.
- Never expose passwords.
- Never expose API keys.
- Protect user-specific resources.
- Use Pydantic schemas.
- Keep business logic in services.
- Keep routes thin.

Only endpoints required for the current implementation should be created.

Planned endpoints should not be treated as implemented until they actually exist and have been tested.
