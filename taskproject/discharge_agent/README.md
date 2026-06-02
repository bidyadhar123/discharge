# Discharge Agent Framework

This repository contains a modular clinical discharge summary agent with a clean separation of concerns.

## Architecture

- `data/` - raw clinical text inputs and patient source files.
- `src/` - core framework modules:
  - `ingestion.py` - document ingestion, normalization, and section segmentation.
  - `state.py` - agent state, execution plan, observability trace, and validation tracking.
  - `tools.py` - programmatic tools for safety, escalation, and document query.
  - `agent.py` - the main agent loop and LLM dispatch logic.
  - `templates.py` - system prompts, clinical instruction templates, and schemas.
  - `optimization.py` - simulated reviewer feedback and memory-driven learning loop.
- `output/` - generated summary and execution trace artifacts.
- `main.py` - entrypoint to run the pipeline.

## Setup

1. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

2. Run the pipeline:
   ```bash
   python main.py
   ```

## Design Principles

- Strong modularity and separation of concerns.
- Observability via detailed execution trace records.
- Safety and validation tooling isolated from command flow.
- Extensible prompt template orchestration.
- Clean data ingestion from raw clinical source markers.
