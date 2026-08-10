# AI Adaptive Mock Interviewer — Database Design

## 1. Database

Database:

PostgreSQL

Database name:

`mock_interviewer`

SQLAlchemy is used as the ORM.

The database connection is configured through the environment variable:

`DATABASE_URL`

Secrets must never be hardcoded.

## 2. Main Entities

The planned database entities are:

1. User
2. Resume
3. JobDescription
4. Interview
5. Question
6. Answer
7. Performance

## 3. User

Represents a registered candidate.

Possible fields:
- id
- name
- email
- password_hash
- created_at
- updated_at

Relationships:

```text
User
 ├── Resumes
 └── Interviews
```

## 4. Resume

Represents a candidate resume.

Possible fields:
- id
- user_id
- filename
- raw_text
- extracted_skills
- uploaded_at

Relationship:

```text
User 1 ──── N Resume
```

## 5. JobDescription

Represents a target job.

Possible fields:
- id
- user_id
- title
- company
- raw_text
- extracted_skills
- created_at

Relationship:

```text
User 1 ──── N JobDescription
```

## 6. Interview

Represents one complete or ongoing interview session.

Possible fields:
- id
- user_id
- resume_id
- job_description_id
- status
- interview_type
- started_at
- completed_at
- overall_score

Relationships:

```text
User ───────────── Interview
Resume ─────────── Interview
JobDescription ─── Interview
Interview ──────── Questions
```

## 7. Question

Represents a question asked during an interview.

Possible fields:
- id
- interview_id
- question_text
- question_type
- difficulty
- sequence_number
- generated_reason
- created_at

`generated_reason` can explain why the adaptive engine selected the question.

## 8. Answer

Represents the candidate's response.

Possible fields:
- id
- question_id
- text
- transcript
- audio_reference
- relevance_score
- technical_score
- communication_score
- confidence_indicator
- created_at

## 9. Performance

Represents aggregated interview performance.

Possible fields:
- id
- interview_id
- overall_score
- technical_score
- communication_score
- confidence_indicator
- strengths
- weaknesses
- recommendations
- created_at

## 10. Relationships

```mermaid
erDiagram
    USER ||--o{ RESUME : owns
    USER ||--o{ JOB_DESCRIPTION : creates
    USER ||--o{ INTERVIEW : takes
    RESUME ||--o{ INTERVIEW : used_in
    JOB_DESCRIPTION ||--o{ INTERVIEW : targets
    INTERVIEW ||--o{ QUESTION : contains
    QUESTION ||--o{ ANSWER : receives
    INTERVIEW ||--|| PERFORMANCE : produces
```

## 11. Implementation Rules

Models should be implemented using SQLAlchemy.

Database access should happen through the database/session layer.

API routes should not contain raw SQL.

Database migrations should be used when the schema evolves.

Only implement fields that are actually required by the current feature.

Do not create unnecessary tables simply because they appear in the planned architecture.
