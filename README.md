# F1 AI Agent 🏎️🤖

An AI-powered Formula 1 assistant built with Python and Chainlit.
It’s designed to let you **chat with F1 data** – asking about drivers, teams, races, rules, and strategy in a conversational way.

> 📦 Repo: `https://github.com/Anwesh43/f1_ai_agent`

---

## Table of Contents

* [Overview](#overview)
* [Features](#features)
* [Architecture](#architecture)
* [Tech Stack](#tech-stack)
* [Project Structure](#project-structure)
* [Getting Started](#getting-started)

  * [Prerequisites](#prerequisites)
  * [Installation](#installation)
  * [Running the App](#running-the-app)
* [Configuration](#configuration)
* [Usage Examples](#usage-examples)
* [Testing](#testing)
* [Development Notes](#development-notes)
* [Roadmap](#roadmap)
* [Contributing](#contributing)
* [License](#license)

---

## Overview

**F1 AI Agent** is a conversational agent focused on Formula 1.
It uses an LLM under the hood and a **Chainlit** UI on top, so you can:

* Chat about **drivers, teams, circuits, and seasons**
* Get **explanations of strategies and rules** in plain English
* Experiment with **what-if scenarios** (tyre strategy, pit stops, etc. – depending on how you wire your tools)
* Extend it with your own **data sources and tools** for F1 analytics

This project is meant as a **playground for building F1-specific AI agents** and a starting point to experiment with agentic tooling.

---

## Features

> The exact behaviour depends on how you configure the tools and models in the code, but the project is designed to support:

* 💬 **Interactive Chat UI** via Chainlit
* 🧠 **LLM-backed reasoning** about F1 concepts (drivers, teams, circuits, strategies)
* 📚 **Pluggable data sources** (e.g. F1 APIs, CSVs, your own stats DB)
* 🛠️ **Agent tools** for:

  * Looking up race or season data
  * Comparing drivers / teams
  * Explaining rules, penalties, and strategy terms
* 🧩 **Composable architecture** so you can:

  * Swap model providers (OpenAI, local, etc.)
  * Add new tools (`get_race_results`, `compare_teammates`, etc.)
* 🧪 **Tests** in `tests/` to keep the core logic sane

---

## Architecture

At a high level:

1. **Chainlit UI (`chainlit`)**

   * Renders a chat interface in the browser
   * Sends user messages to your agent entrypoint

2. **Agent Core (`f1_ai_agent`)**

   * Wraps your chosen LLM
   * Registers tools that can call out to F1 data providers
   * Orchestrates:

     * Parse user intent
     * Decide whether to call tools
     * Use tool results + model to generate a final answer

3. **Data / Tools Layer**

   * Functions or classes that:

     * Hit APIs
     * Read local data
     * Perform computations (e.g. simple strategy simulation)

---

## Tech Stack

* **Language:** Python 3.x
* **UI / Chat:** [Chainlit](https://www.chainlit.io/)
* **Packaging:** Poetry (`pyproject.toml`, `poetry.lock`)
* **Testing:** `pytest` (or similar, via `tests/` directory)
* **LLM Provider:** configurable in code (OpenAI, local model, etc.)

---

## Project Structure

> Top-level layout based on the repository contents.

```text
f1_ai_agent/
├── .chainlit/          # Chainlit configuration (UI, theming, etc.)
├── f1_ai_agent/        # Core Python package (agent logic, tools, models)
│   ├── __init__.py
│   ├── ...             # Agent, tools, utility modules
├── tests/              # Test suite for the package
├── chainlit.md         # Chainlit-specific documentation / notes
├── pyproject.toml      # Poetry project definition (dependencies, entry points)
├── poetry.lock         # Locked dependency versions
└── README.md           # You are here 🙂
```

> Note: The exact module breakdown inside `f1_ai_agent/` may evolve as the project grows.

---

## Getting Started

### Prerequisites

Make sure you have:

* **Python** `>= 3.10` (recommended)
* **Poetry** for dependency management
  Install via:

```bash
pip install poetry
```

* (Optional but recommended) A **virtual environment** tool if you don’t want Poetry to manage it for you globally

---

### Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/Anwesh43/f1_ai_agent.git
cd f1_ai_agent

# Install dependencies via Poetry
poetry install
```

If you prefer a classic `pip` workflow, you can generate a `requirements.txt` from Poetry or manually install from `pyproject.toml`.

---

### Running the App

> The app is designed to run as a Chainlit application.

From the repo root:

```bash
# Activate the Poetry env
poetry shell

# Run the Chainlit app
# Replace f1_ai_agent/app.py with the actual entrypoint file if different.
chainlit run f1_ai_agent/app.py -w
```

* `-w` enables **watch mode**, so the server reloads on code changes.
* After starting, open the URL printed in the terminal (usually `http://localhost:8000` or `http://localhost:7860`) in your browser.

If you prefer not to drop into `poetry shell`, you can run:

```bash
poetry run chainlit run f1_ai_agent/app.py -w
```

---

## Configuration

The exact configuration mechanism depends on how the agent is implemented, but a typical setup will use environment variables and/or a config file.

Common patterns:

1. **Environment Variables**

   Create a `.env` file at the project root (or export vars directly):

   ```bash
   export OPENAI_API_KEY="your-api-key"
   export F1_API_KEY="your-f1-data-provider-key"   # if you use an external F1 API
   ```

   Many frameworks and libraries will automatically load `.env` with `python-dotenv` or similar.

2. **Config Module / File**

   You might have a `config.py` or `config.yaml` inside `f1_ai_agent/` that includes:

   ```yaml
   llm:
     provider: openai
     model: gpt-4o-mini
     temperature: 0.2

   data_sources:
     f1_api:
       base_url: https://api.example.com
       api_key_env: F1_API_KEY
   ```

   Adjust this section according to your actual config implementation.

---

## Usage Examples

Once the Chainlit UI is running, you can try prompts like:

* **Rules & Concepts**

  * “Explain the difference between undercut and overcut in F1 strategy.”
  * “How do tyre compounds affect race pace and strategy?”

* **Drivers & Teams**

  * “Compare Max Verstappen and Lewis Hamilton over the 2021 season.”
  * “How did Ferrari perform in the last 5 races?”

* **Races & Circuits**

  * “What makes Suzuka a driver’s circuit?”
  * “Summarise the last race at Monza in simple terms.”

* **What-if / Strategy**

  * “If a safety car comes out around lap 20, how does that change pit strategy on a 1-stop plan?”
  * “Is it better to start on softs or mediums for a 50-lap race at Bahrain?”

> The depth and accuracy of answers depend on how you’ve wired your tools and data.

---

## Testing

Tests live under the `tests/` directory.

Run them with:

```bash
poetry run pytest
```

Or, if using a bare venv:

```bash
pytest
```

Keeping tests green is a good way to ensure refactors don’t break core agent behaviour.

---

## Development Notes

Some useful commands during development:

```bash
# Install deps
poetry install

# Add a new dependency
poetry add <package-name>

# Format / lint (if configured)
poetry run black f1_ai_agent tests
poetry run flake8 f1_ai_agent tests
```

When adding new features:

1. Create new **tools** (e.g. `tools/f1_api.py`) to encapsulate data access.
2. Register tools with the agent (e.g. in an `agent.py` or `app.py`).
3. Add tests for the new tools / logic.
4. Try it in the Chainlit UI and iterate.

---

## Roadmap

Some natural extension ideas for this project:

* 📊 Integrate a real F1 data source (public APIs or your own datasets)
* 🧠 Add richer **tool-using agents** (multi-step reasoning, planning)
* 📈 Visualisations in the UI (charts for lap times, tyre stints, etc.)
* 🧩 Multi-agent setups (e.g. “strategy engineer”, “race engineer”, “commentator”)
* 💾 Persistent memory for season-long analysis per user

If you implement any of these, consider documenting them in this README and adding examples in `chainlit.md`.

---

## Contributing

Contributions, ideas, and issues are welcome!

1. **Fork** the repo

2. Create a feature branch:

   ```bash
   git checkout -b feature/your-feature-name
   ```

3. Commit your changes with clear messages

4. Add/Update tests where relevant

5. Open a **Pull Request** with a brief description and screenshots / clips if applicable

---

## License

Specify your license here, for example:

```text
MIT License

Copyright (c) 2025 Anwesh
```

If you include a `LICENSE` file in the repo, link it here:

> This project is licensed under the **MIT License** – see the `LICENSE` file for details.

---

*🏁 Built for F1 fans and AI tinkerers. Enjoy hacking on it!*
