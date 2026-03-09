"""
Semantic Similarity Metric

Measures semantic similarity between expected answer and LLM response
using sentence embeddings.
"""

import logging
from typing import Dict, Any, List
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

logger = logging.getLogger(__name__)


class SemanticSimilarityMetric:
    """
    Semantic Similarity calculator using Sentence Transformers.
    
    Measures how semantically similar the LLM response is to the
    expected answer using dense embeddings and cosine similarity.
    
    Score Range: 0 (completely different) to 1 (identical meaning)
    """
    
    def __init__(
        self,
        model_name: str = "all-MiniLM-L6-v2",
        device: str = None
    ):
        """
        Initialize semantic similarity calculator.
        
        Args:
            model_name: Sentence transformer model name
            device: Device to run on (cuda/cpu), auto-detected if None
        """
        self.model_name = model_name
        logger.info(f"Loading sentence transformer model: {model_name}")
        self.model = SentenceTransformer(model_name, device=device)
        logger.info("Sentence transformer model loaded")
        
    def calculate(
        self,
        expected: str,
        generated: str
    ) -> Dict[str, Any]:
        """
        Calculate semantic similarity between two texts.
        
        Args:
            expected: Expected/reference answer
            generated: Generated LLM response
            
        Returns:
            Dictionary containing:
                - similarity: Cosine similarity score (0-1)
                - expected_length: Length of expected text
                - generated_length: Length of generated text
        """
        if not expected or not generated:
            logger.warning("Empty expected or generated text provided")
            return {
                "similarity": 0.0,
                "expected_length": len(expected) if expected else 0,
                "generated_length": len(generated) if generated else 0
            }
        
        # Generate embeddings
        embeddings = self.model.encode([expected, generated])
        
        # Calculate cosine similarity
        similarity = cosine_similarity(
            embeddings[0].reshape(1, -1),
            embeddings[1].reshape(1, -1)
        )[0][0]
        
        result = {
            "similarity": round(float(similarity), 4),
            "expected_length": len(expected),
            "generated_length": len(generated)
        }
        
        logger.debug(f"Semantic similarity: {similarity:.4f}")
        return result
        
    def calculate_batch(
        self,
        expected_list: List[str],
        generated_list: List[str]
    ) -> Dict[str, Any]:
        """
        Calculate semantic similarity for multiple samples.
        
        Args:
            expected_list: List of expected answers
            generated_list: List of generated responses
            
        Returns:
            Dictionary containing average similarity and stats
        """
        if len(expected_list) != len(generated_list):
            raise ValueError("Number of expected and generated texts must match")
        
        similarities = []
        for expected, generated in zip(expected_list, generated_list):
            result = self.calculate(expected, generated)
            similarities.append(result["similarity"])
        
        return {
            "average_similarity": round(np.mean(similarities), 4),
            "min_similarity": round(np.min(similarities), 4),
            "max_similarity": round(np.max(similarities), 4),
            "std_similarity": round(np.std(similarities), 4),
            "total_samples": len(similarities)
        }
