# AI-CORE INTELLIGENCE

**Universal Multi-Model AI Intelligence Framework**  
Version: `0.1.0` · Status: early prototype · Python 3.10+

AI-CORE INTELLIGENCE is an independent, provider-neutral project for building reusable
AI workflows, knowledge utilities, tutoring tools, evaluation components, and integrations.

It is designed to work *with* supported AI models through documented interfaces. It does
not modify a model's internal weights, private reasoning system, or built-in capabilities.

## Current v0.1.0 scope

Implemented:
- A transparent, high-level problem-solving workflow planner.
- A small in-memory knowledge store for local prototypes.
- A provider-neutral adapter contract.
- A FastAPI application with health, capability, and reasoning-plan endpoints.
- Initial unit tests.

Not implemented yet:
- Live OpenAI, Gemini, or Anthropic connections.
- Persistent memory or a production database.
- Vector search / full RAG pipeline.
- Multi-agent orchestration.
- Android application or hosted public service.

## Project structure

```text
src/ai_core/
  api/       FastAPI application
  core/      Reasoning workflow and knowledge components
  providers/ Provider-neutral adapter contracts
tests/       Unit tests
```

## Run locally (Android or desktop)

Use Python 3.10 or newer.

1. Clone this repository.
2. Install dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install -e ".[dev]"
```

3. Start the local API:

```bash
uvicorn ai_core.api.main:app --app-dir src --host 127.0.0.1 --port 8000
```

4. Open the interactive API documentation at `http://127.0.0.1:8000/docs`.

5. Run tests:

```bash
python -m pytest
```

On Android, these commands can be run in a compatible Python terminal environment. Package
availability can vary by Android device and Python distribution.

## Android setup

See [docs/ANDROID_SETUP.md](docs/ANDROID_SETUP.md) for Termux and Pydroid 3 instructions.

## API endpoints

- `GET /health` — process health and version.
- `GET /v1/capabilities` — implemented and planned capabilities.
- `POST /v1/reasoning/plan` — create a structured workflow plan.

Example request:

```json
{
  "task": "Explain how photosynthesis works"
}
```

The planner returns high-level task steps and verification checks. It is workflow
scaffolding, not a claim that the framework independently reasons like a frontier model.

## Design principles

1. Provider-neutral interfaces; use official, documented APIs.
2. No scraping private model data or extracting hidden chain-of-thought.
3. Keep secrets out of source control; use environment variables for local development.
4. Label planned features honestly and test changes before releases.
5. Review third-party licenses and provider terms before integrating dependencies or services.

## Legal and licensing status

This repository is public, but no open-source license has been selected yet. Until a license
is added, the default copyright rules apply; public visibility does not automatically grant
permission to reuse, redistribute, or modify the code.

See [DISCLAIMER.md](DISCLAIMER.md) and [SECURITY.md](SECURITY.md).

## Roadmap

- [x] v0.1.0 foundation: package, API, initial core interfaces, tests.
- [ ] v0.2.0: stronger reasoning workflow configuration and evaluation.
- [ ] v0.3.0: document ingestion and retrieval-based knowledge.
- [ ] v0.4.0: tutoring workflows and learning-progress abstractions.
- [ ] v0.5.0: provider adapters using official APIs and explicit user configuration.
- [ ] Later: persistence, MCP integration, agents, and client applications.

## Independence

AI-CORE INTELLIGENCE is an independent project and is not affiliated with or endorsed by
OpenAI, Google, Anthropic, or other AI providers. Their names and trademarks belong to
their respective owners.
