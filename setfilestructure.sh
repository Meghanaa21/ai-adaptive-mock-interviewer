#!/bin/bash

set -e

ROOT="ai-adaptive-mock-interviewer"

echo "Creating project structure: $ROOT"

# Root directories
mkdir -p "$ROOT"/frontend/public
mkdir -p "$ROOT"/frontend/src/{assets,components,pages,layouts,hooks,services,context,utils,types}

mkdir -p "$ROOT"/backend/app/{api/routes,core,database/migrations,models,schemas,services,ai/prompts,resume_jd,voice,analysis,utils}
mkdir -p "$ROOT"/backend/tests

mkdir -p "$ROOT"/docs

# Root files
touch "$ROOT"/.env.example
touch "$ROOT"/.gitignore
touch "$ROOT"/README.md
touch "$ROOT"/LICENSE

# Backend files
touch "$ROOT"/backend/requirements.txt

touch "$ROOT"/backend/app/main.py

touch "$ROOT"/backend/app/api/dependencies.py
touch "$ROOT"/backend/app/api/routes/{auth,users,resumes,job_descriptions,interviews,analysis,dashboard}.py

touch "$ROOT"/backend/app/core/{config,security,constants}.py

touch "$ROOT"/backend/app/database/{connection,base}.py

touch "$ROOT"/backend/app/models/{user,resume,job_description,interview,question,answer,performance}.py

touch "$ROOT"/backend/app/schemas/{auth,resume,job_description,interview,analysis}.py

touch "$ROOT"/backend/app/services/{auth_service,resume_service,jd_service,interview_service,analytics_service}.py

touch "$ROOT"/backend/app/ai/{llm_client,question_generator,answer_evaluator,followup_generator,coach}.py

touch "$ROOT"/backend/app/resume_jd/{resume_parser,jd_parser,skill_extractor,matcher,job_fit}.py

touch "$ROOT"/backend/app/voice/{speech_to_text,text_to_speech,audio_analyzer}.py

touch "$ROOT"/backend/app/analysis/{nlp_analyzer,communication,scoring,recommendations}.py

touch "$ROOT"/backend/app/utils/{file_utils,text_utils}.py

# Documentation
touch "$ROOT"/docs/{architecture,api,database,interview-flow}.md

echo ""
echo "✅ Project structure created successfully!"
echo ""
echo "Location: $ROOT"