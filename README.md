# Learn Agentic AI

Examples for learning about LangChain, Gemini, Groq, vector databases, and
health report analysis. The project includes Jupyter notebooks and a
Streamlit blood-work analyzer.

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and
use Python 3.12 or newer. From the project root, run:

```bash
uv sync
```

This creates `.venv` if necessary and installs the dependencies from
`pyproject.toml`. Run `uv sync` again after changing dependencies.

To create the environment separately before installing packages, use
`uv venv` followed by `uv sync`.

For examples that call Gemini or Groq, add the relevant API keys to a `.env`
file in the project root:

```dotenv
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
```

Keep `.env` private and do not commit it.

## Run the notebooks

Start Jupyter from the project root:

```bash
uv run jupyter notebook
```

Open a notebook in the browser, or open one in VS Code and select the
project's `.venv` Python interpreter as its kernel.

## Run the Streamlit app

Start the app from its directory so Streamlit loads its local configuration:

```bash
cd 2_health_analysis/streamlit_app
uv run streamlit run app.py
```

The health analysis is for learning purposes and is not medical advice.
