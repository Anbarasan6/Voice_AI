"""
LLM Inference Pipeline

Handles interaction with local LLM models (Ollama/llama.cpp) with deterministic settings.
"""

import time
import logging
import requests
import json
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class OllamaLLM:
    """
    Interface for Ollama LLM inference with deterministic output.
    
    Ensures reproducible results through:
    - temperature = 0
    - top_p = 1
    - seed = 42
    """
    
    def __init__(
        self,
        model_name: str = "llama3",
        base_url: str = "http://localhost:11434",
        seed: int = 42
    ):
        """
        Initialize Ollama LLM client.
        
        Args:
            model_name: Name of the Ollama model
            base_url: Ollama server URL
            seed: Random seed for reproducibility
        """
        self.model_name = model_name
        self.base_url = base_url
        self.seed = seed
        self.api_url = f"{base_url}/api/generate"
        
        logger.info(f"Initialized Ollama client for model '{model_name}'")
        
    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        max_tokens: int = 512
    ) -> Dict[str, Any]:
        """
        Generate LLM response with deterministic settings.
        
        Args:
            prompt: User prompt/question
            system_prompt: Optional system instruction
            max_tokens: Maximum tokens to generate
            
        Returns:
            Dictionary containing:
                - response: Generated text
                - latency: Processing time in seconds
                - tokens: Number of tokens generated
        """
        logger.debug(f"Generating LLM response for prompt: {prompt[:50]}...")
        
        # Build full prompt
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt}\n\nUser: {prompt}\n\nAssistant:"
        
        # Prepare request payload with deterministic parameters
        payload = {
            "model": self.model_name,
            "prompt": full_prompt,
            "stream": False,
            "options": {
                "temperature": 0.0,  # Deterministic
                "top_p": 1.0,
                "seed": self.seed,
                "num_predict": max_tokens
            }
        }
        
        start_time = time.time()
        
        try:
            response = requests.post(
                self.api_url,
                json=payload,
                timeout=60
            )
            response.raise_for_status()
            
            latency = time.time() - start_time
            result = response.json()
            
            llm_response = {
                "response": result.get("response", "").strip(),
                "latency": round(latency, 4),
                "tokens": result.get("eval_count", 0)
            }
            
            logger.debug(f"LLM response generated in {latency:.2f}s")
            return llm_response
            
        except requests.exceptions.RequestException as e:
            logger.error(f"LLM inference failed: {e}")
            raise
            
    def answer_question(
        self,
        transcription: str,
        system_prompt: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Generate answer for a transcribed question.
        
        Args:
            transcription: Transcribed user speech
            system_prompt: Optional system instruction
            
        Returns:
            LLM response dictionary
        """
        if system_prompt is None:
            system_prompt = (
                "You are a helpful AI assistant. Provide accurate, "
                "concise answers to user questions."
            )
        
        return self.generate(transcription, system_prompt)
        
    def check_availability(self) -> bool:
        """
        Check if Ollama server is available.
        
        Returns:
            True if server is reachable, False otherwise
        """
        try:
            response = requests.get(
                f"{self.base_url}/api/tags",
                timeout=5
            )
            return response.status_code == 200
        except:
            return False
