# RepoTrace

RepoTrace is an LLM-powered troubleshooting assistant for Python projects.
It retrieves relevant GitHub issues and documentation, then uses those
sources to suggest troubleshooting steps with citations.

## Run locally

Start Ollama and download the model:

```bash
ollama pull qwen2.5:3b-instruct
```

Run the demo from the repository root:

```bash
python3 prompt_demo.py
```

When prompted, enter `Read timed out`. RepoTrace retrieves a relevant
source, asks the local model for troubleshooting guidance, and checks
the citation ID before displaying the answer and source link.

## Run retrieval tests

```bash
python3 -m unittest -v test_retrieval
```

The retrieval tests run independently of Ollama.