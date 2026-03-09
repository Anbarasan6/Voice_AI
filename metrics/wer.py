"""
Word Error Rate (WER) Metric

Measures transcription accuracy by comparing generated transcription 
with reference transcription.
"""

import logging
from typing import Dict, Any
import jiwer

logger = logging.getLogger(__name__)


class WERMetric:
    """
    Word Error Rate (WER) calculator.
    
    WER measures the accuracy of speech recognition by comparing
    the transcribed text with a reference transcription.
    
    Score Range: 0 (perfect) to 1 (completely wrong)
    """
    
    def __init__(self):
        """Initialize WER metric calculator."""
        self.transformation = jiwer.Compose([
            jiwer.ToLowerCase(),
            jiwer.RemovePunctuation(),
            jiwer.RemoveWhiteSpace(replace_by_space=True),
            jiwer.RemoveMultipleSpaces(),
            jiwer.Strip()
        ])
        
    def calculate(
        self,
        reference: str,
        hypothesis: str,
        normalize: bool = True
    ) -> Dict[str, Any]:
        """
        Calculate Word Error Rate.
        
        Args:
            reference: Ground truth transcription
            hypothesis: Generated transcription
            normalize: Apply text normalization
            
        Returns:
            Dictionary containing:
                - wer: Word Error Rate (0-1)
                - mer: Match Error Rate
                - wil: Word Information Lost
                - substitutions: Number of substitutions
                - deletions: Number of deletions
                - insertions: Number of insertions
        """
        if not reference or not hypothesis:
            logger.warning("Empty reference or hypothesis provided")
            return {
                "wer": 1.0,
                "mer": 1.0,
                "wil": 1.0,
                "substitutions": 0,
                "deletions": 0,
                "insertions": 0
            }
        
        # Apply normalization if requested
        if normalize:
            reference = self.transformation(reference)
            hypothesis = self.transformation(hypothesis)
        
        # Calculate all measures in one call using process_words
        output = jiwer.process_words(reference, hypothesis)
        
        result = {
            "wer": round(output.wer, 4),
            "mer": round(output.mer, 4),
            "wil": round(output.wil, 4),
            "substitutions": output.substitutions,
            "deletions": output.deletions,
            "insertions": output.insertions
        }
        
        logger.debug(f"WER calculated: {output.wer:.4f}")
        return result
        
    def calculate_batch(
        self,
        references: list,
        hypotheses: list,
        normalize: bool = True
    ) -> Dict[str, Any]:
        """
        Calculate WER for multiple samples.
        
        Args:
            references: List of reference transcriptions
            hypotheses: List of generated transcriptions
            normalize: Apply text normalization
            
        Returns:
            Dictionary containing average metrics
        """
        if len(references) != len(hypotheses):
            raise ValueError("Number of references and hypotheses must match")
        
        results = []
        for ref, hyp in zip(references, hypotheses):
            result = self.calculate(ref, hyp, normalize)
            results.append(result)
        
        # Calculate averages
        avg_result = {
            "wer": round(sum(r["wer"] for r in results) / len(results), 4),
            "mer": round(sum(r["mer"] for r in results) / len(results), 4),
            "wil": round(sum(r["wil"] for r in results) / len(results), 4),
            "total_samples": len(results)
        }
        
        return avg_result
