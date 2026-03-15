"""
Configuration management - reads from environment variables
"""
import os


class Config:
    def __init__(self):
        # LLM Provider
        self.provider = os.getenv("LLM_PROVIDER", "openai").lower()
        
        # OpenAI
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.openai_model = os.getenv("OPENAI_MODEL", "gpt-4o")
        
        # Anthropic
        self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
        self.anthropic_model = os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-20241022")
        
        # Ollama
        self.ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.ollama_model = os.getenv("OLLAMA_MODEL", "llama3.2")
        
        # Default model (used when provider is set)
        self.model = None  # Set by CLI or defaults
    
    def get_api_key(self):
        if self.provider == "openai":
            return self.openai_api_key
        elif self.provider == "anthropic":
            return self.anthropic_api_key
        elif self.provider == "ollama":
            return None  # Ollama doesn't need API key
        return None
    
    def get_model(self):
        if self.model:
            return self.model
        if self.provider == "openai":
            return self.openai_model
        elif self.provider == "anthropic":
            return self.anthropic_model
        elif self.provider == "ollama":
            return self.ollama_model
        return "gpt-4o"
