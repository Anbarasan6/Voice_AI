"""
Hallucination Detection Metric

Detects if the LLM introduces unsupported or irrelevant information
not present in the reference answer.
"""

import logging
from typing import Dict, Any, Set, List
import re

logger = logging.getLogger(__name__)


class HallucinationMetric:
    """
    Hallucination Rate calculator.
    
    Measures the proportion of generated content that is not supported
    by the reference answer. Uses token-level comparison.
    
    Score Range: 0 (no hallucination) to 1 (complete hallucination)
    """
    
    def __init__(self):
        """Initialize hallucination metric calculator."""
        self.stopwords = {
            'a', 'an', 'the', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'should',
            'could', 'may', 'might', 'must', 'can', 'of', 'at', 'by', 'for', 'with',
            'about', 'against', 'between', 'into', 'through', 'during', 'before',
            'after', 'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out',
            'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once',
            'here', 'there', 'when', 'where', 'why', 'how', 'all', 'both', 'each',
            'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not',
            'only', 'own', 'same', 'so', 'than', 'too', 'very', 'that', 'this',
            'these', 'those', 'what', 'which', 'who', 'whom', 'as', 'if', 'or',
            'because', 'while', 'but', 'and', 'it', 'its', 'i', 'you', 'he',
            'she', 'they', 'we', 'my', 'your', 'his', 'her', 'their', 'our'
        }
        
    def _tokenize(self, text: str) -> Set[str]:
        """
        Tokenize text into words, removing punctuation and stopwords.
        
        Args:
            text: Input text
            
        Returns:
            Set of meaningful tokens
        """
        # Convert to lowercase and extract words
        tokens = re.findall(r'\b\w+\b', text.lower())
        
        # Remove stopwords and short tokens
        meaningful_tokens = {
            token for token in tokens 
            if token not in self.stopwords and len(token) > 2
        }
        
        return meaningful_tokens
        
    def calculate(
        self,
        reference: str,
        generated: str,
        strict_mode: bool = False
    ) -> Dict[str, Any]:
        """
        Calculate hallucination rate.
        
        Args:
            reference: Reference/expected answer
            generated: Generated LLM response
            strict_mode: If True, requires exact token matches
            
        Returns:
            Dictionary containing:
                - hallucination_rate: Proportion of unsupported tokens (0-1)
                - unsupported_tokens: Number of unsupported tokens
                - total_tokens: Total number of tokens in generated text
                - supported_tokens: Number of supported tokens
                - unsupported_words: List of unsupported words
        """
        if not reference or not generated:
            logger.warning("Empty reference or generated text provided")
            return {
                "hallucination_rate": 0.0,
                "unsupported_tokens": 0,
                "total_tokens": 0,
                "supported_tokens": 0,
                "unsupported_words": []
            }
        
        reference_tokens = self._tokenize(reference)
        generated_tokens = self._tokenize(generated)
        
        if not generated_tokens:
            return {
                "hallucination_rate": 0.0,
                "unsupported_tokens": 0,
                "total_tokens": 0,
                "supported_tokens": 0,
                "unsupported_words": []
            }
        
        # Find unsupported tokens
        if strict_mode:
            unsupported = generated_tokens - reference_tokens
        else:
            # More lenient: check for partial matches
            unsupported = set()
            for gen_token in generated_tokens:
                is_supported = any(
                    gen_token in ref_token or ref_token in gen_token
                    for ref_token in reference_tokens
                )
                if not is_supported:
                    unsupported.add(gen_token)
        
        supported_count = len(generated_tokens) - len(unsupported)
        hallucination_rate = len(unsupported) / len(generated_tokens)
        
        result = {
            "hallucination_rate": round(hallucination_rate, 4),
            "unsupported_tokens": len(unsupported),
            "total_tokens": len(generated_tokens),
            "supported_tokens": supported_count,
            "unsupported_words": sorted(list(unsupported))
        }
        
        logger.debug(f"Hallucination rate: {hallucination_rate:.4f}")
        return result
        
    def calculate_batch(
        self,
        references: List[str],
        generated_list: List[str],
        strict_mode: bool = False
    ) -> Dict[str, Any]:
        """
        Calculate hallucination rate for multiple samples.
        
        Args:
            references: List of reference answers
            generated_list: List of generated responses
            strict_mode: If True, requires exact token matches
            
        Returns:
            Dictionary containing average metrics
        """
        if len(references) != len(generated_list):
            raise ValueError("Number of references and generated texts must match")
        
        rates = []
        total_unsupported = 0
        total_tokens = 0
        
        for ref, gen in zip(references, generated_list):
            result = self.calculate(ref, gen, strict_mode)
            rates.append(result["hallucination_rate"])
            total_unsupported += result["unsupported_tokens"]
            total_tokens += result["total_tokens"]
        
        return {
            "average_hallucination_rate": round(sum(rates) / len(rates), 4),
            "total_unsupported_tokens": total_unsupported,
            "total_tokens": total_tokens,
            "total_samples": len(rates)
        }
