# Antigravity Build Instructions

Treat everything inside `docs/` as the project's source-of-truth specification.

Before implementing a feature, read the relevant documentation.

The documentation describes both implemented and planned behavior. Never assume a planned feature already exists.

If the implementation and documentation conflict:

1. Inspect the actual code.
2. Identify the conflict.
3. Tell the developer about it.
4. Do not silently overwrite working code.

Use:
- `docs/architecture.md` for system architecture
- `docs/database.md` for database design
- `docs/api.md` for API contracts
- `docs/interview-flow.md` for interview behavior

## Development Rules

Build the frontend and backend incrementally together.

Do not implement the entire project at once.

Start with Phase 1:

- Backend foundation
- Frontend foundation
- Database connection
- Basic project structure

After each phase:

- Test it.
- Explain what changed.
- Explain how to verify it.
- Do not move to the next major phase until the current phase is working.

## Important

Do not invent features that are not specified.

Do not treat "planned" entities, endpoints, or capabilities as already implemented.

Prefer a small working implementation over a large incomplete implementation.

Keep secrets in environment variables.

Never expose AI provider API keys to the frontend.

Keep frontend and backend responsibilities separated.

Keep API routes thin and place business logic in services.

Use the documentation as the architectural contract while allowing the actual implementation to evolve as features are completed.
