"""
Context7 MVP - Codebase Q&A without RAG
CLI entry point
"""
import argparse
import os
import sys
from pathlib import Path

from file_loader import FileLoader
from llm_client import LLMClient
from config import Config


def main():
    parser = argparse.ArgumentParser(
        description="Context7 MVP - Ask questions about your codebase using long-context LLMs"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Ask command
    ask_parser = subparsers.add_parser("ask", help="Ask a question about your codebase")
    ask_parser.add_argument("paths", nargs="+", help="File(s) or directory(ies) to analyze")
    ask_parser.add_argument("question", help="Your question")
    ask_parser.add_argument("--provider", "-p", default="openai", 
                           choices=["openai", "anthropic", "ollama"],
                           help="LLM provider")
    ask_parser.add_argument("--model", "-m", default="gpt-4o", help="Model name")
    ask_parser.add_argument("--max-files", "-n", type=int, default=10, 
                           help="Max files to load")
    ask_parser.add_argument("--verbose", "-v", action="store_true",
                           help="Enable verbose output")

    args = parser.parse_args()

    if args.command == "ask":
        run_ask(args)


def run_ask(args):
    config = Config()
    
    # Override config with CLI args
    if args.provider:
        config.provider = args.provider
    if args.model:
        config.model = args.model
    
    # Load files
    loader = FileLoader(max_files=args.max_files)
    context = ""
    
    for path in args.paths:
        p = Path(path)
        if not p.exists():
            print(f"Error: Path '{path}' does not exist", file=sys.stderr)
            sys.exit(1)
        
        if args.verbose:
            print(f"Loading: {path}")
        
        content = loader.load(path)
        context += f"\n\n=== {path} ===\n\n{content}"
    
    # Build prompt
    prompt = f"""You are a code analysis assistant. Analyze the following codebase and answer the user's question.

{context}

---

User Question: {args.question}

Provide a clear, accurate answer based on the code above."""

    if args.verbose:
        print(f"\nContext size: {len(prompt)} chars")
        print(f"Provider: {config.provider}")
        print(f"Model: {config.model}")
        print("\n--- Asking LLM ---\n")

    # Query LLM
    client = LLMClient(config)
    response = client.complete(prompt)
    
    print(response)


if __name__ == "__main__":
    main()
