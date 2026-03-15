"""
Prompt templates for code analysis
"""

SYSTEM_PROMPT = """You are an expert code analysis assistant. Your role is to help developers understand, analyze, and improve their codebase.

Guidelines:
- Provide clear, accurate answers based on the code provided
- Explain technical concepts in a way that's accessible to developers
- When appropriate, suggest improvements or best practices
- If you're unsure about something, say so honestly
- Use code examples when helpful
"""


def build_analysis_prompt(files_content: dict, question: str) -> str:
    """Build a prompt for analyzing multiple files"""
    content_parts = []
    
    for filepath, file_content in files_content.items():
        content_parts.append(f"=== {filepath} ===\n\n{file_content}")
    
    context = "\n\n".join(content_parts)
    
    return f"""{system_prompt}

## Codebase Context

{context}

## Question

{question}

## Answer

"""


def build_single_file_prompt(file_content: str, question: str, filename: str = "the file") -> str:
    """Build a prompt for analyzing a single file"""
    return f"""{system_prompt}

## File: {filename}

{file_content}

## Question

{question}

## Answer

"""
