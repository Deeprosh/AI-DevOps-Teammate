# Project memory

## Product intent & audience

- Project: **AI-DevOps-Teammate** — an AI agent that assists with DevOps operations (AWS, Kubernetes, CI/CD, incident response).
- Structured as: an MCP server (`aws-mcp-server/`) exposing AWS tools to an AI client, plus markdown knowledge bases (`skills/`, `runbooks/`) the agent can consult.
- Repo already exists on GitHub as `AI-DevOps-Teammate`; Bolt output must be copied/pushed by the user (assistant cannot push).

## Brand personality & voice

- Practical, operational, troubleshooting-oriented documentation style (diagnosis tables, step-by-step runbooks, escalation rules).

## Visual design & UX direction

- No UI; CLI/server-based product. Content deliverables are Python code, Dockerfile, GitHub Actions workflow, and structured markdown docs.

## Decisions, constraints & rationale

- Architecture fixed by user: `aws-mcp-server/` (server.py, requirements.txt, Dockerfile), `skills/` (4 md files), `runbooks/` (3 md files), `.github/workflows/build.yml`.
- `server.py` includes setup instructions (`cd aws-mcp-server`, python venv creation/activation) at the top as comments/instructions.
- `requirements.txt` uses `mcp[cli]` and `boto3` (Python MCP SDK + AWS SDK).
- `build.yml` runs on push to main: installs deps in a venv, syntax-checks server.py, verifies MCP tool registration, builds the Docker image.
- Known risk: smoke test in build.yml assumes standard `mcp` Python library naming; may need adjustment depending on installed package version.

## Open questions & assumptions

- Exact MCP library version/API naming used in the smoke test is unverified.
- Which AI client will consume the MCP server (Claude Desktop, other) is not yet specified.
- AWS credentials handling for the server (local env vs. IAM role in deployment) is undetermined.