# Voice AI Evaluation Pipeline - Example Usage

"""
This script demonstrates how to use the Voice AI Evaluation Pipeline programmatically.
"""

import json
from evaluation.evaluator import VoiceAIEvaluator
from evaluation.report_generator import ReportGenerator


def example_single_evaluation():
    """
    Example: Evaluate a single audio sample
    """
    print("="*60)
    print("Example 1: Single Sample Evaluation")
    print("="*60)
    
    # Initialize evaluator
    evaluator = VoiceAIEvaluator(
        whisper_model="base",
        llm_model="llama3",
        seed=42
    )
    
    # Check if services are available
    status = evaluator.check_dependencies()
    print(f"\nDependency Status:")
    for service, available in status.items():
        print(f"  {service}: {'✓' if available else '✗'}")
    
    if not status["ollama"]:
        print("\nError: Ollama is not available. Please start Ollama server.")
        return
    
    # Evaluate single sample
    result = evaluator.evaluate_sample(
        audio_path="data/audio/sample1.wav",
        reference_transcription="What is artificial intelligence",
        expected_answer="Artificial intelligence is a field of computer science focused on creating intelligent systems."
    )
    
    # Print results
    print(f"\n--- Results ---")
    print(f"Transcription: {result['transcription']['generated']}")
    print(f"LLM Response: {result['llm_response']['generated'][:100]}...")
    print(f"\nMetrics:")
    print(f"  WER: {result['metrics']['wer']:.4f}")
    print(f"  Semantic Similarity: {result['metrics']['semantic_similarity']:.4f}")
    print(f"  Hallucination Rate: {result['metrics']['hallucination_rate']:.4f}")
    print(f"  Total Latency: {result['metrics']['total_latency']:.2f}s")
    
    return result


def example_batch_evaluation():
    """
    Example: Evaluate multiple samples
    """
    print("\n" + "="*60)
    print("Example 2: Batch Evaluation")
    print("="*60)
    
    # Load references
    with open("data/references.json", 'r') as f:
        references = json.load(f)
    
    # Initialize evaluator
    evaluator = VoiceAIEvaluator(
        whisper_model="base",
        llm_model="llama3",
        seed=42
    )
    
    # Evaluate dataset
    results = evaluator.evaluate_dataset(
        references=references,
        audio_dir="data/audio"
    )
    
    # Calculate summary
    summary = evaluator.calculate_summary_metrics(results)
    
    print(f"\nProcessed {len(results)} samples")
    print(f"\nAverage Metrics:")
    avg_metrics = summary["average_metrics"]
    print(f"  WER: {avg_metrics['wer']:.4f}")
    print(f"  Semantic Similarity: {avg_metrics['semantic_similarity']:.4f}")
    print(f"  Hallucination Rate: {avg_metrics['hallucination_rate']:.4f}")
    
    return results, summary


def example_custom_report():
    """
    Example: Generate custom reports
    """
    print("\n" + "="*60)
    print("Example 3: Custom Report Generation")
    print("="*60)
    
    # Initialize report generator
    report_gen = ReportGenerator(output_dir="results")
    
    # Example result (normally from evaluation)
    example_result = {
        "audio_file": "sample1.wav",
        "transcription": {
            "reference": "What is AI",
            "generated": "what is ai"
        },
        "llm_response": {
            "expected": "AI is artificial intelligence",
            "generated": "Artificial intelligence is..."
        },
        "metrics": {
            "wer": 0.05,
            "semantic_similarity": 0.92,
            "hallucination_rate": 0.03,
            "speech_latency": 0.6,
            "llm_latency": 0.8,
            "total_latency": 1.4
        }
    }
    
    # Generate individual report
    report_path = report_gen.generate_individual_report(example_result)
    print(f"\nReport saved: {report_path}")
    
    return report_path


def example_metric_usage():
    """
    Example: Using individual metrics
    """
    print("\n" + "="*60)
    print("Example 4: Individual Metric Usage")
    print("="*60)
    
    from metrics.wer import WERMetric
    from metrics.semantic_similarity import SemanticSimilarityMetric
    from metrics.hallucination import HallucinationMetric
    
    # Test WER
    wer_metric = WERMetric()
    wer_result = wer_metric.calculate(
        reference="what is artificial intelligence",
        hypothesis="what is AI"
    )
    print(f"\nWER Metric:")
    print(f"  Score: {wer_result['wer']:.4f}")
    print(f"  Substitutions: {wer_result['substitutions']}")
    print(f"  Deletions: {wer_result['deletions']}")
    print(f"  Insertions: {wer_result['insertions']}")
    
    # Test Semantic Similarity
    semantic_metric = SemanticSimilarityMetric()
    semantic_result = semantic_metric.calculate(
        expected="Python is a programming language",
        generated="Python is a language for programming"
    )
    print(f"\nSemantic Similarity:")
    print(f"  Score: {semantic_result['similarity']:.4f}")
    
    # Test Hallucination Detection
    hallucination_metric = HallucinationMetric()
    hallucination_result = hallucination_metric.calculate(
        reference="artificial intelligence machine learning",
        generated="artificial intelligence quantum computing blockchain"
    )
    print(f"\nHallucination Detection:")
    print(f"  Rate: {hallucination_result['hallucination_rate']:.4f}")
    print(f"  Unsupported words: {hallucination_result['unsupported_words']}")


if __name__ == "__main__":
    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║       Voice AI Evaluation Pipeline - Example Usage        ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print("\n")
    
    # Run examples
    try:
        # Example 1: Single evaluation
        # Uncomment if you have audio files
        # example_single_evaluation()
        
        # Example 2: Batch evaluation
        # Uncomment if you have audio files
        # example_batch_evaluation()
        
        # Example 3: Custom report generation
        example_custom_report()
        
        # Example 4: Individual metrics
        example_metric_usage()
        
        print("\n" + "="*60)
        print("All examples completed successfully!")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\nError: {e}")
        print("\nNote: Some examples require:")
        print("  1. Audio files in data/audio/")
        print("  2. Ollama server running")
        print("  3. References in data/references.json")
