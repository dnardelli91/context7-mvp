# Context7 MVP - Codebase Q&A without RAG

Ask questions about your codebase using long-context LLMs. No vector DB, no embeddings, no RAG pipeline. Just load files directly into the context.

## Why?

- **Simple**: No RAG setup, no vector DB, no chunking logic
- **Fast**: Direct file loading, instant answers
- **Accurate**: Full file context preserved
- **Developer-friendly**: CLI-first, git-aware

## Requirements

- Python 3.10+
- LLM API key (OpenAI, Anthropic, or Ollama)

## Installation

```bash
git clone https://github.com/dnardelli91/context7-mvp.git
cd context7-mvp
pip install -r requirements.txt
```

## Configuration

Set your API key:

```bash
export OPENAI_API_KEY="sk-..."        # For OpenAI
export ANTHROPIC_API_KEY="sk-ant-..." # For Anthropic
export OLLAMA_BASE_URL="http://localhost:11434" # For Ollama
```

Or use the `--provider` flag to select.

## Usage

### Ask about a file
```bash
python main.py ask "src/app.py" "What does this function do?"
```

### Ask about multiple files
```bash
python main.py ask "src/app.py" "src/utils.py" "How do these modules interact?"
```

### Ask about a directory (recursive)
```bash
python main.py ask "src/" "What's the architecture of this project?"
```

### Ask a general question
```bash
python main.py ask "src/" "Find all TODO comments"
```

## Examples

```bash
# Analyze a specific function
python main.py ask "main.py" "Explain the main() function"

# Find security issues
python main.py ask "src/" "Are there any SQL injection vulnerabilities?"

# Understand imports
python main.py ask "app.py" "utils.py" "What dependencies exist between these files?"
```

## Options

```
--provider, -p    LLM provider: openai, anthropic, ollama (default: openai)
--model, -m       Model name (default: gpt-4o)
--max-files, -n   Max files to load (default: 10)
--verbose, -v     Enable verbose output
```

## How It Works

1. **File Discovery**: Recursively find all code files in the target path
2. **Content Loading**: Load full file contents (respects gitignore)
3. **Context Assembly**: Combine file contents into a single prompt
4. **LLM Query**: Send to LLM with your question + file context
5. **Response**: Return the LLM's answer

## Supported File Types

- `.py`, `.js`, `.ts`, `.jsx`, `.tsx`
- `.go`, `.rs`, `.java`, `.c`, `.cpp`, `.h`
- `.rb`, `.php`, `.swift`, `.kt`
- `.json`, `.yaml`, `.yml`, `.toml`
- `.md`, `.txt`

## Architecture

```
context7-mvp/
├── main.py           # CLI entry point
├── config.py         # Configuration & env vars
├── file_loader.py    # File discovery & loading
├── llm_client.py     # LLM provider abstraction
└── prompt.py         # Prompt templates
```

## License

MIT
