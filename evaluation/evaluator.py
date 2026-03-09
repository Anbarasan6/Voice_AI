"""
Voice AI Evaluation Engine

Orchestrates the complete evaluation pipeline:
1. Audio transcription
2. LLM inference
3. Metric calculation
4. Result aggregation
"""

import os
import logging
from typing import Dict, Any, List, Optional
from pathlib import Path

from pipeline.transcription import WhisperTranscriber
from pipeline.llm_inference import OllamaLLM
from pipeline.latency_tracker import LatencyTracker
from metrics.wer import WERMetric
from metrics.semantic_similarity import SemanticSimilarityMetric
from metrics.hallucination import HallucinationMetric

logger = logging.getLogger(__name__)


class VoiceAIEvaluator:
    """
    Complete Voice AI evaluation system.
    
    Processes audio files, generates LLM responses, and computes
    comprehensive evaluation metrics.
    """
    
    def __init__(
        self,
        whisper_model: str = "base",
        llm_model: str = "llama3",
        llm_base_url: str = "http://localhost:11434",
        seed: int = 42
    ):
        """
        Initialize Voice AI evaluator.
        
        Args:
            whisper_model: Whisper model size
            llm_model: LLM model name
            llm_base_url: Ollama server URL
            seed: Random seed for reproducibility
        """
        self.seed = seed
        
        logger.info("Initializing Voice AI Evaluator")
        
        # Initialize pipeline components
        self.transcriber = WhisperTranscriber(
            model_name=whisper_model,
            seed=seed
        )
        
        self.llm = OllamaLLM(
            model_name=llm_model,
            base_url=llm_base_url,
            seed=seed
        )
        
        # Initialize metrics
        self.wer_metric = WERMetric()
        self.semantic_metric = SemanticSimilarityMetric()
        self.hallucination_metric = HallucinationMetric()
        
        logger.info("Voice AI Evaluator initialized successfully")
        
    def evaluate_sample(
        self,
        audio_path: str,
        reference_transcription: str,
        expected_answer: str,
        system_prompt: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Evaluate a single audio sample through the complete pipeline.
        
        Args:
            audio_path: Path to audio file
            reference_transcription: Ground truth transcription
            expected_answer: Expected LLM response
            system_prompt: Optional system instruction for LLM
            
        Returns:
            Complete evaluation result dictionary
        """
        logger.info(f"Evaluating sample: {audio_path}")
        
        tracker = LatencyTracker()
        
        # Step 1: Transcription
        logger.debug("Step 1: Speech-to-text transcription")
        transcription_result = self.transcriber.transcribe(audio_path)
        tracker.record("speech_to_text", transcription_result["latency"])
        
        transcribed_text = transcription_result["text"]
        logger.debug(f"Transcription: {transcribed_text}")
        
        # Step 2: LLM Inference
        logger.debug("Step 2: LLM inference")
        llm_result = self.llm.answer_question(
            transcription=transcribed_text,
            system_prompt=system_prompt
        )
        tracker.record("llm_inference", llm_result["latency"])
        
        llm_response = llm_result["response"]
        logger.debug(f"LLM Response: {llm_response[:100]}...")
        
        # Step 3: Calculate Metrics
        logger.debug("Step 3: Calculating evaluation metrics")
        
        # WER (transcription accuracy)
        wer_result = self.wer_metric.calculate(
            reference=reference_transcription,
            hypothesis=transcribed_text
        )
        
        # Semantic Similarity (answer quality)
        semantic_result = self.semantic_metric.calculate(
            expected=expected_answer,
            generated=llm_response
        )
        
        # Hallucination Detection
        hallucination_result = self.hallucination_metric.calculate(
            reference=expected_answer,
            generated=llm_response
        )
        
        # Compile results
        evaluation_result = {
            "audio_file": os.path.basename(audio_path),
            "audio_path": audio_path,
            "transcription": {
                "reference": reference_transcription,
                "generated": transcribed_text,
                "language": transcription_result.get("language", "en")
            },
            "llm_response": {
                "expected": expected_answer,
                "generated": llm_response,
                "tokens": llm_result.get("tokens", 0)
            },
            "metrics": {
                "wer": wer_result["wer"],
                "wer_details": wer_result,
                "semantic_similarity": semantic_result["similarity"],
                "semantic_details": semantic_result,
                "hallucination_rate": hallucination_result["hallucination_rate"],
                "hallucination_details": hallucination_result,
                "speech_latency": tracker.get_measurement("speech_to_text"),
                "llm_latency": tracker.get_measurement("llm_inference"),
                "total_latency": tracker.get_total_latency()
            }
        }
        
        logger.info(f"Evaluation completed for {os.path.basename(audio_path)}")
        return evaluation_result
        
    def evaluate_dataset(
        self,
        references: Dict[str, Dict[str, str]],
        audio_dir: str,
        system_prompt: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Evaluate multiple audio samples.
        
        Args:
            references: Dictionary mapping audio filenames to references
                {
                    "sample1.wav": {
                        "reference_transcription": "...",
                        "expected_answer": "..."
                    }
                }
            audio_dir: Directory containing audio files
            system_prompt: Optional system instruction for LLM
            
        Returns:
            List of evaluation results
        """
        logger.info(f"Evaluating dataset with {len(references)} samples")
        
        results = []
        for audio_filename, reference_data in references.items():
            audio_path = os.path.join(audio_dir, audio_filename)
            
            if not os.path.exists(audio_path):
                logger.warning(f"Audio file not found: {audio_path}")
                continue
            
            try:
                result = self.evaluate_sample(
                    audio_path=audio_path,
                    reference_transcription=reference_data["reference_transcription"],
                    expected_answer=reference_data["expected_answer"],
                    system_prompt=system_prompt
                )
                results.append(result)
            except Exception as e:
                logger.error(f"Failed to evaluate {audio_filename}: {e}")
                continue
        
        logger.info(f"Dataset evaluation completed: {len(results)}/{len(references)} samples")
        return results
        
    def calculate_summary_metrics(
        self,
        results: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Calculate aggregate metrics across all samples.
        
        Args:
            results: List of individual evaluation results
            
        Returns:
            Summary metrics dictionary
        """
        if not results:
            return {}
        
        metrics = [r["metrics"] for r in results]
        
        summary = {
            "total_samples": len(results),
            "average_metrics": {
                "wer": round(sum(m["wer"] for m in metrics) / len(metrics), 4),
                "semantic_similarity": round(
                    sum(m["semantic_similarity"] for m in metrics) / len(metrics), 4
                ),
                "hallucination_rate": round(
                    sum(m["hallucination_rate"] for m in metrics) / len(metrics), 4
                ),
                "speech_latency": round(
                    sum(m["speech_latency"] for m in metrics) / len(metrics), 4
                ),
                "llm_latency": round(
                    sum(m["llm_latency"] for m in metrics) / len(metrics), 4
                ),
                "total_latency": round(
                    sum(m["total_latency"] for m in metrics) / len(metrics), 4
                )
            },
            "best_sample": {
                "file": min(results, key=lambda x: x["metrics"]["wer"])["audio_file"],
                "wer": min(m["wer"] for m in metrics)
            },
            "worst_sample": {
                "file": max(results, key=lambda x: x["metrics"]["wer"])["audio_file"],
                "wer": max(m["wer"] for m in metrics)
            }
        }
        
        return summary
        
    def check_dependencies(self) -> Dict[str, bool]:
        """
        Check if all required services are available.
        
        Returns:
            Dictionary of service availability status
        """
        status = {
            "whisper": True,  # Already loaded
            "ollama": self.llm.check_availability(),
            "metrics": True   # Local computation
        }
        
        return status
