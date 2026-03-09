"""
Speech-to-Text Pipeline using OpenAI Whisper

This module handles audio transcription with deterministic settings.
"""

import time
import logging
from typing import Dict, Any, Optional
import whisper
import torch
import numpy as np

logger = logging.getLogger(__name__)


class WhisperTranscriber:
    """
    Handles speech-to-text transcription using OpenAI Whisper.
    
    Ensures deterministic output through fixed parameters:
    - temperature = 0
    - beam_size = 1
    - best_of = 1
    """
    
    def __init__(
        self,
        model_name: str = "base",
        device: Optional[str] = None,
        seed: int = 42
    ):
        """
        Initialize Whisper transcriber.
        
        Args:
            model_name: Whisper model size (tiny, base, small, medium, large)
            device: Device to run on (cuda/cpu). Auto-detected if None
            seed: Random seed for reproducibility
        """
        self.model_name = model_name
        self.seed = seed
        
        # Set random seeds for reproducibility
        torch.manual_seed(seed)
        np.random.seed(seed)
        
        # Determine device
        if device is None:
            self.device = "cuda" if torch.cuda.is_available() else "cpu"
        else:
            self.device = device
            
        logger.info(f"Loading Whisper model '{model_name}' on {self.device}")
        self.model = whisper.load_model(model_name, device=self.device)
        logger.info("Whisper model loaded successfully")
        
    def transcribe(
        self,
        audio_path: str,
        language: str = "en"
    ) -> Dict[str, Any]:
        """
        Transcribe audio file to text with deterministic settings.
        
        Args:
            audio_path: Path to audio file
            language: Language code (default: en)
            
        Returns:
            Dictionary containing:
                - text: Transcribed text
                - latency: Processing time in seconds
                - language: Detected/specified language
        """
        logger.debug(f"Transcribing audio: {audio_path}")
        
        start_time = time.time()
        
        try:
            # Transcribe with deterministic parameters
            result = self.model.transcribe(
                audio_path,
                language=language,
                temperature=0.0,  # Deterministic decoding
                beam_size=1,      # No beam search
                best_of=1,        # Single candidate
                fp16=(self.device == "cuda"),  # Use FP16 on GPU
                verbose=False
            )
            
            latency = time.time() - start_time
            
            transcription = {
                "text": result["text"].strip(),
                "latency": round(latency, 4),
                "language": result.get("language", language)
            }
            
            logger.debug(f"Transcription completed in {latency:.2f}s")
            return transcription
            
        except Exception as e:
            logger.error(f"Transcription failed: {e}")
            raise
            
    def transcribe_batch(
        self,
        audio_paths: list,
        language: str = "en"
    ) -> list:
        """
        Transcribe multiple audio files.
        
        Args:
            audio_paths: List of audio file paths
            language: Language code
            
        Returns:
            List of transcription results
        """
        results = []
        for audio_path in audio_paths:
            result = self.transcribe(audio_path, language)
            results.append(result)
        return results
