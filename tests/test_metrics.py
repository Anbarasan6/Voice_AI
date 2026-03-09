"""
Unit tests for Voice AI Evaluation metrics.
"""

import pytest
from metrics.wer import WERMetric
from metrics.semantic_similarity import SemanticSimilarityMetric
from metrics.hallucination import HallucinationMetric


class TestWERMetric:
    """Test Word Error Rate metric."""
    
    def setup_method(self):
        """Setup test fixtures."""
        self.wer_metric = WERMetric()
    
    def test_perfect_match(self):
        """Test WER with identical strings."""
        reference = "what is artificial intelligence"
        hypothesis = "what is artificial intelligence"
        
        result = self.wer_metric.calculate(reference, hypothesis)
        
        assert result["wer"] == 0.0
        assert result["substitutions"] == 0
        assert result["deletions"] == 0
        assert result["insertions"] == 0
    
    def test_complete_mismatch(self):
        """Test WER with completely different strings."""
        reference = "hello world"
        hypothesis = "foo bar"
        
        result = self.wer_metric.calculate(reference, hypothesis)
        
        assert result["wer"] > 0
        assert result["substitutions"] == 2  # Both words substituted
    
    def test_partial_match(self):
        """Test WER with partial match."""
        reference = "the quick brown fox"
        hypothesis = "the quick red fox"
        
        result = self.wer_metric.calculate(reference, hypothesis)
        
        assert result["wer"] == 0.25  # 1 error out of 4 words
        assert result["substitutions"] == 1
    
    def test_empty_strings(self):
        """Test WER with empty strings."""
        result = self.wer_metric.calculate("", "something")
        assert result["wer"] == 1.0
        
        result = self.wer_metric.calculate("something", "")
        assert result["wer"] == 1.0
    
    def test_case_insensitive(self):
        """Test WER with different cases."""
        reference = "Hello World"
        hypothesis = "hello world"
        
        result = self.wer_metric.calculate(reference, hypothesis, normalize=True)
        
        assert result["wer"] == 0.0
    
    def test_punctuation_handling(self):
        """Test WER with punctuation."""
        reference = "What is AI?"
        hypothesis = "what is ai"
        
        result = self.wer_metric.calculate(reference, hypothesis, normalize=True)
        
        assert result["wer"] == 0.0


class TestSemanticSimilarityMetric:
    """Test Semantic Similarity metric."""
    
    def setup_method(self):
        """Setup test fixtures."""
        self.semantic_metric = SemanticSimilarityMetric()
    
    def test_identical_texts(self):
        """Test similarity with identical texts."""
        text = "Artificial intelligence is a field of computer science"
        
        result = self.semantic_metric.calculate(text, text)
        
        assert result["similarity"] >= 0.99  # Should be very close to 1.0
    
    def test_semantically_similar(self):
        """Test similarity with semantically similar texts."""
        expected = "AI is a branch of computer science"
        generated = "Artificial intelligence is a field of computing"
        
        result = self.semantic_metric.calculate(expected, generated)
        
        assert result["similarity"] > 0.7  # Should be fairly similar
    
    def test_dissimilar_texts(self):
        """Test similarity with completely different texts."""
        expected = "The weather is sunny today"
        generated = "Mathematics is an interesting subject"
        
        result = self.semantic_metric.calculate(expected, generated)
        
        assert result["similarity"] < 0.5  # Should be low similarity
    
    def test_empty_texts(self):
        """Test similarity with empty texts."""
        result = self.semantic_metric.calculate("", "something")
        assert result["similarity"] == 0.0
        
        result = self.semantic_metric.calculate("something", "")
        assert result["similarity"] == 0.0
    
    def test_text_lengths(self):
        """Test that text lengths are returned."""
        expected = "short"
        generated = "this is a longer text"
        
        result = self.semantic_metric.calculate(expected, generated)
        
        assert result["expected_length"] == len(expected)
        assert result["generated_length"] == len(generated)


class TestHallucinationMetric:
    """Test Hallucination Detection metric."""
    
    def setup_method(self):
        """Setup test fixtures."""
        self.hallucination_metric = HallucinationMetric()
    
    def test_no_hallucination(self):
        """Test with response fully supported by reference."""
        reference = "Python is a programming language used for data science"
        generated = "Python is used for data science"
        
        result = self.hallucination_metric.calculate(reference, generated)
        
        assert result["hallucination_rate"] == 0.0
    
    def test_complete_hallucination(self):
        """Test with completely unsupported response."""
        reference = "Python is a programming language"
        generated = "JavaScript uses semicolons"
        
        result = self.hallucination_metric.calculate(reference, generated)
        
        assert result["hallucination_rate"] > 0.5
    
    def test_partial_hallucination(self):
        """Test with partially supported response."""
        reference = "artificial intelligence computer science"
        generated = "artificial intelligence quantum physics"
        
        result = self.hallucination_metric.calculate(reference, generated)
        
        # Should detect 'quantum' and 'physics' as unsupported
        assert 0 < result["hallucination_rate"] < 1
    
    def test_empty_texts(self):
        """Test with empty texts."""
        result = self.hallucination_metric.calculate("", "something")
        assert result["hallucination_rate"] == 0.0
        
        result = self.hallucination_metric.calculate("something", "")
        assert result["hallucination_rate"] == 0.0
    
    def test_unsupported_words_list(self):
        """Test that unsupported words are identified."""
        reference = "cat dog bird"
        generated = "cat elephant tiger"
        
        result = self.hallucination_metric.calculate(reference, generated)
        
        unsupported = result["unsupported_words"]
        assert "elephant" in unsupported
        assert "tiger" in unsupported
        assert "cat" not in unsupported
    
    def test_strict_vs_lenient(self):
        """Test strict vs lenient mode."""
        reference = "programming"
        generated = "programmer"
        
        # Lenient mode (default) - should match partial
        result_lenient = self.hallucination_metric.calculate(
            reference, generated, strict_mode=False
        )
        
        # Strict mode - requires exact match
        result_strict = self.hallucination_metric.calculate(
            reference, generated, strict_mode=True
        )
        
        # Lenient should have lower hallucination rate
        assert result_lenient["hallucination_rate"] <= result_strict["hallucination_rate"]


class TestLatencyTracker:
    """Test Latency Tracker."""
    
    def test_latency_tracking(self):
        """Test basic latency tracking."""
        from pipeline.latency_tracker import LatencyTracker
        import time
        
        tracker = LatencyTracker()
        
        # Record some latencies
        tracker.record("stage1", 0.5)
        tracker.record("stage2", 1.0)
        
        assert tracker.get_measurement("stage1") == 0.5
        assert tracker.get_measurement("stage2") == 1.0
        assert tracker.get_total_latency() == 1.5
    
    def test_context_manager(self):
        """Test latency measurement with context manager."""
        from pipeline.latency_tracker import LatencyTracker
        import time
        
        tracker = LatencyTracker()
        
        with tracker.measure("test_stage"):
            time.sleep(0.1)
        
        latency = tracker.get_measurement("test_stage")
        assert latency >= 0.1
        assert latency < 0.2  # Should be close to 0.1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
