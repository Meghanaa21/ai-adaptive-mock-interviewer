# AI Adaptive Mock Interviewer — Interview Flow

## 1. Objective

The interview system should simulate a realistic interview rather than simply asking a predefined list of questions.

The interview should adapt to the candidate.

## 2. Interview Preparation

The candidate provides:
- Resume
- Target Job Description
- Interview type

The system analyzes:
- Candidate skills
- Candidate experience
- Job requirements
- Matching skills
- Missing skills

This information becomes part of the interview context.

## 3. Interview Start

The system creates an interview session.

The AI generates an appropriate opening question based on:
- Job description
- Resume
- Interview type
- Candidate experience

Example:

A candidate with a project involving REST APIs may receive a question about API design rather than a completely unrelated question.

## 4. Candidate Answer

The candidate can answer through:

### Text mode

Candidate types an answer.

### Voice mode

Candidate speaks.

The voice pipeline performs:

```text
Microphone
    ↓
Speech-to-Text
    ↓
Transcript
    ↓
Answer Evaluation
```

The AI response can optionally be converted back to speech:

```text
AI Response
    ↓
Text-to-Speech
    ↓
Audio
```

## 5. Answer Evaluation

Each answer may be evaluated for:
- Relevance
- Correctness
- Technical depth
- Completeness
- Communication clarity
- Structure

Where voice information is available, additional observable communication signals may be analyzed.

## 6. Adaptive Question Generation

The next question should consider:

```text
Resume
+
Job Description
+
Previous Questions
+
Previous Answers
+
Answer Evaluation
+
Interview Progress
```

The system should adapt difficulty and topic based on performance.

Example:

```text
Strong answer
     ↓
Increase difficulty
     ↓
Ask deeper follow-up
```

```text
Weak/incomplete answer
     ↓
Ask clarification or foundational question
     ↓
Give candidate another opportunity
```

## 7. Personalized Interview Experience

Different users should not receive exactly the same interview.

The system should personalize:
- Questions
- Follow-ups
- Difficulty
- Topics
- Feedback
- Recommendations

However, personalization should remain relevant to the selected job.

## 8. Confidence / Communication Indicator

The platform may estimate an interview communication/confidence indicator.

This is NOT a psychological diagnosis.

It should use observable signals such as:

### Text signals
- Answer completeness
- Sentence structure
- Excessive filler words
- Uncertainty language
- Repetition
- Directness

### Voice signals where technically available
- Speech rate
- Pause frequency
- Filler-word frequency
- Response latency
- Volume consistency

The result should be presented as:

> Estimated communication/confidence indicator

not:

> "You are 82% confident."

The system should avoid sensitive psychological claims.

## 9. Interview Completion

After the final question:

```text
Interview
   ↓
Aggregate Answers
   ↓
Evaluate Performance
   ↓
Generate Results
```

Results should include:
- Overall score
- Technical performance
- Communication performance
- Strengths
- Weaknesses
- Skill gaps
- Personalized recommendations

## 10. Personalized Feedback

Feedback should use the candidate's actual interview.

Bad:

> "Practice more and be confident."

Better:

> "Your technical explanations were strong, but your answer to the API scalability question became less structured. Try using a problem → approach → trade-off structure when explaining system-design decisions."

Feedback should reference actual observed performance.

## 11. Interview State

An interview should maintain:
- Current question
- Questions asked
- Answers
- Evaluations
- Topics covered
- Difficulty
- Remaining interview time/questions
- Interview status

Possible states:

```text
CREATED
IN_PROGRESS
COMPLETED
ABANDONED
```

## 12. High-Level Flow

```mermaid
flowchart TD
    A[Resume + Job Description]
    B[Resume/JD Analysis]
    C[Create Interview]
    D[Generate Question]
    E[Candidate Answer]
    F[Evaluate Answer]
    G{Continue Interview?}
    H[Adaptive Follow-up]
    I[Final Evaluation]
    J[Personalized Feedback]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G -->|Yes| H
    H --> E
    G -->|No| I
    I --> J
```

## 13. Implementation Principle

Build the interview system incrementally.

Start with:

```text
Text interview
↓
Answer evaluation
↓
Adaptive follow-up
↓
Final feedback
```

Then add:

```text
Voice interview
↓
Speech-to-text
↓
Text-to-speech
↓
Additional communication analysis
```

Do not block the core interview experience on advanced voice analysis.
