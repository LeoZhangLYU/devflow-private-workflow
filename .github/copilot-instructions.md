# Development Workflow Instructions

## Goal
Build features through a predictable multi-agent workflow:

1. Planner agent defines scope, acceptance criteria, and risks.
2. Coder agent implements in small commits.
3. Reviewer agent validates tests, security, and maintainability.

## Rules

- Keep changes small and reversible.
- Include tests for non-trivial behavior changes.
- Record each handoff in pull request description.
- Prefer private repository operations for all source code.
