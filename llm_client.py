"""
LLM Client Module
Handles API communication with Fanar LLM or other compatible LLM services.
"""

import requests
import json
from typing import List, Dict, Optional


class LLMClient:
    """Client for interacting with LLM APIs."""
    
    def __init__(self, config):
        """Initialize the LLM client with configuration."""
        self.config = config
        self.api_url = config.api_url
        self.api_key = config.api_key
        self.model = config.model
        self.max_tokens = config.max_tokens
        self.temperature = config.temperature
        
    def generate_response(self, messages: List[Dict], system_prompt: Optional[str] = None) -> str:
        """
        Generate a response from the LLM based on conversation messages.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            system_prompt: Optional system prompt to guide the LLM behavior
            
        Returns:
            str: The generated response from the LLM
        """
        # Prepare messages for API call
        api_messages = []
        
        # Add system prompt if provided
        if system_prompt:
            api_messages.append({
                "role": "system",
                "content": system_prompt
            })
        
        # Add conversation messages
        api_messages.extend(messages)
        
        # Prepare API request payload
        payload = {
            "model": self.model,
            "messages": api_messages,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature
        }
        
        # Add any additional parameters from config
        if hasattr(self.config, 'additional_params'):
            payload.update(self.config.additional_params)
        
        # Make API request
        try:
            response = self._make_api_request(payload)
            return self._extract_response(response)
        except Exception as e:
            raise Exception(f"Failed to generate response: {str(e)}")
    
    def _make_api_request(self, payload: Dict) -> Dict:
        """
        Make the actual API request to the LLM service.
        
        Args:
            payload: The request payload
            
        Returns:
            dict: The API response
        """
        headers = {
            "Content-Type": "application/json"
        }
        
        # Add API key if available
        if self.api_key:
            # Different APIs may use different header names
            if "openai" in self.api_url.lower() or "api.openai" in self.api_url.lower():
                headers["Authorization"] = f"Bearer {self.api_key}"
            elif "fanar" in self.api_url.lower():
                headers["Authorization"] = f"Bearer {self.api_key}"
            else:
                # Try common header formats
                headers["Authorization"] = f"Bearer {self.api_key}"
                headers["X-API-Key"] = self.api_key
        
        response = requests.post(
            self.api_url,
            headers=headers,
            json=payload,
            timeout=self.config.timeout if hasattr(self.config, 'timeout') else 30
        )
        
        # Check for errors
        if response.status_code != 200:
            error_msg = f"API request failed with status {response.status_code}"
            try:
                error_detail = response.json()
                error_msg += f": {error_detail}"
            except:
                error_msg += f": {response.text}"
            raise Exception(error_msg)
        
        return response.json()
    
    def _extract_response(self, api_response: Dict) -> str:
        """
        Extract the text response from the API response.
        
        Args:
            api_response: The JSON response from the API
            
        Returns:
            str: The extracted text response
        """
        # Handle different API response formats
        # OpenAI-compatible format
        if "choices" in api_response and len(api_response["choices"]) > 0:
            return api_response["choices"][0]["message"]["content"].strip()
        
        # Alternative format (some APIs)
        if "message" in api_response:
            if isinstance(api_response["message"], str):
                return api_response["message"].strip()
            if "content" in api_response["message"]:
                return api_response["message"]["content"].strip()
        
        # Direct text response
        if "text" in api_response:
            return api_response["text"].strip()
        
        # Fallback: return first value if single key-value pair
        if len(api_response) == 1:
            value = list(api_response.values())[0]
            if isinstance(value, str):
                return value.strip()
        
        raise Exception(f"Unexpected API response format: {api_response}")


class FanarLLMClient(LLMClient):
    """
    Specialized client for Fanar LLM API.
    Override methods here if Fanar LLM has specific requirements.
    """
    
    def _make_api_request(self, payload: Dict) -> Dict:
        """Override for Fanar-specific API requirements."""
        # Customize this method if Fanar LLM has specific API requirements
        return super()._make_api_request(payload)
    
    def _extract_response(self, api_response: Dict) -> str:
        """Override for Fanar-specific response format."""
        # Customize this method if Fanar LLM returns responses in a specific format
        return super()._extract_response(api_response)

