"""
LLM client - abstraction over different LLM providers
"""
import os
import sys
from typing import Optional

import requests  # For Ollama

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

try:
    import anthropic
except ImportError:
    anthropic = None


class LLMClient:
    def __init__(self, config):
        self.config = config
        self._client = None
        self._init_client()
    
    def _init_client(self):
        """Initialize the appropriate LLM client"""
        provider = self.config.provider
        
        if provider == "openai":
            self._init_openai()
        elif provider == "anthropic":
            self._init_anthropic()
        elif provider == "ollama":
            self._init_ollama()
        else:
            raise ValueError(f"Unknown provider: {provider}")
    
    def _init_openai(self):
        """Initialize OpenAI client"""
        if OpenAI is None:
            raise ImportError("openai package not installed. Run: pip install openai")
        
        api_key = self.config.get_api_key()
        if not api_key:
            raise ValueError("OPENAI_API_KEY not set")
        
        self._client = OpenAI(api_key=api_key)
    
    def _init_anthropic(self):
        """Initialize Anthropic client"""
        if anthropic is None:
            raise ImportError("anthropic package not installed. Run: pip install anthropic")
        
        api_key = self.config.get_api_key()
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not set")
        
        self._client = anthropic.Anthropic(api_key=api_key)
    
    def _init_ollama(self):
        """Initialize Ollama - no client needed, use requests directly"""
        self._client = None
    
    def complete(self, prompt: str, **kwargs) -> str:
        """Send prompt to LLM and return response"""
        provider = self.config.provider
        
        if provider == "openai":
            return self._complete_openai(prompt, **kwargs)
        elif provider == "anthropic":
            return self._complete_anthropic(prompt, **kwargs)
        elif provider == "ollama":
            return self._complete_ollama(prompt, **kwargs)
        
        raise ValueError(f"Unknown provider: {provider}")
    
    def _complete_openai(self, prompt: str, **kwargs) -> str:
        """OpenAI completion"""
        model = self.config.get_model()
        
        response = self._client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=kwargs.get("temperature", 0.7),
            max_tokens=kwargs.get("max_tokens", 4096),
        )
        
        return response.choices[0].message.content
    
    def _complete_anthropic(self, prompt: str, **kwargs) -> str:
        """Anthropic completion"""
        model = self.config.get_model()
        
        response = self._client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens", 4096),
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=kwargs.get("temperature", 0.7),
        )
        
        return response.content[0].text
    
    def _complete_ollama(self, prompt: str, **kwargs) -> str:
        """Ollama completion"""
        base_url = self.config.ollama_base_url
        model = self.config.get_model()
        
        url = f"{base_url}/api/generate"
        
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "temperature": kwargs.get("temperature", 0.7),
        }
        
        try:
            response = requests.post(url, json=payload, timeout=120)
            response.raise_for_status()
            result = response.json()
            return result.get("response", "")
        except requests.exceptions.ConnectionError:
            raise ConnectionError(
                f"Could not connect to Ollama at {base_url}. "
                "Make sure Ollama is running: ollama serve"
            )
        except Exception as e:
            raise RuntimeError(f"Ollama request failed: {e}")
