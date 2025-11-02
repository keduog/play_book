"""
Configuration Module
Handles loading and managing chatbot configuration.
"""

import os
import json
from typing import Dict, Any


class Config:
    """Configuration manager for the chatbot."""
    
    def __init__(self, config_file: str = None):
        """
        Initialize configuration from file or environment variables.
        
        Args:
            config_file: Path to JSON configuration file (optional)
        """
        # Default configuration
        self.default_config = {
            "api_url": os.getenv("LLM_API_URL", "https://api.openai.com/v1/chat/completions"),
            "api_key": os.getenv("LLM_API_KEY", ""),
            "model": os.getenv("LLM_MODEL", "gpt-3.5-turbo"),
            "max_tokens": int(os.getenv("LLM_MAX_TOKENS", "1000")),
            "temperature": float(os.getenv("LLM_TEMPERATURE", "0.7")),
            "system_prompt": os.getenv("SYSTEM_PROMPT", "You are a helpful assistant."),
            "timeout": int(os.getenv("LLM_TIMEOUT", "30")),
            "additional_params": {}
        }
        
        # Load from file if provided
        if config_file and os.path.exists(config_file):
            self._load_from_file(config_file)
        elif os.path.exists("config.json"):
            self._load_from_file("config.json")
        else:
            # Use defaults
            self._apply_config(self.default_config)
        
        # Environment variables override file config
        self._apply_env_overrides()
    
    def _load_from_file(self, config_file: str):
        """Load configuration from JSON file."""
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                file_config = json.load(f)
            
            # Merge with defaults
            config = {**self.default_config, **file_config}
            self._apply_config(config)
        except Exception as e:
            print(f"Warning: Could not load config file {config_file}: {e}")
            print("Using default configuration.")
            self._apply_config(self.default_config)
    
    def _apply_config(self, config: Dict[str, Any]):
        """Apply configuration dictionary to this instance."""
        self.api_url = config.get("api_url", self.default_config["api_url"])
        self.api_key = config.get("api_key", self.default_config["api_key"])
        self.model = config.get("model", self.default_config["model"])
        self.max_tokens = config.get("max_tokens", self.default_config["max_tokens"])
        self.temperature = config.get("temperature", self.default_config["temperature"])
        self.system_prompt = config.get("system_prompt", self.default_config["system_prompt"])
        self.timeout = config.get("timeout", self.default_config["timeout"])
        self.additional_params = config.get("additional_params", {})
    
    def _apply_env_overrides(self):
        """Apply environment variable overrides."""
        if os.getenv("LLM_API_URL"):
            self.api_url = os.getenv("LLM_API_URL")
        if os.getenv("LLM_API_KEY"):
            self.api_key = os.getenv("LLM_API_KEY")
        if os.getenv("LLM_MODEL"):
            self.model = os.getenv("LLM_MODEL")
        if os.getenv("LLM_MAX_TOKENS"):
            self.max_tokens = int(os.getenv("LLM_MAX_TOKENS"))
        if os.getenv("LLM_TEMPERATURE"):
            self.temperature = float(os.getenv("LLM_TEMPERATURE"))
        if os.getenv("SYSTEM_PROMPT"):
            self.system_prompt = os.getenv("SYSTEM_PROMPT")
    
    def validate(self) -> bool:
        """Validate that required configuration is present."""
        if not self.api_url:
            raise ValueError("api_url is required in configuration")
        if not self.api_key:
            print("Warning: api_key is not set. API requests may fail.")
        return True
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary (without sensitive data)."""
        return {
            "api_url": self.api_url,
            "model": self.model,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
            "timeout": self.timeout,
            "api_key_set": bool(self.api_key)
        }

