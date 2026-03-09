"""
Voice AI Evaluation Pipeline - Main Entry Point

This script orchestrates the complete evaluation pipeline for Voice AI systems.
"""

import os
import sys
import json
import logging
import argparse
from pathlib import Path
import yaml
import random
import numpy as np
import torch

from evaluation.evaluator import VoiceAIEvaluator
from evaluation.report_generator import ReportGenerator


def setup_logging(config: dict) -> None:
    """
    Configure logging based on configuration.
    
    Args:
        config: Configuration dictionary
    """
    log_config = config.get("logging", {})
    log_level = getattr(logging, log_config.get("level", "INFO"))
    log_file = log_config.get("log_file", "evaluation.log")
    console_output = log_config.get("console_output", True)
    
    handlers = []
    
    # File handler with UTF-8 encoding
    handlers.append(logging.FileHandler(log_file, mode='w', encoding='utf-8'))
    
    # Console handler
    if console_output:
        console_handler = logging.StreamHandler(sys.stdout)
        # Try to set UTF-8 encoding, fall back to default if it fails
        try:
            console_handler.setStream(open(sys.stdout.fileno(), mode='w', encoding='utf-8', buffering=1, closefd=False))
        except (AttributeError, OSError):
            pass  # Use default encoding
        handlers.append(console_handler)
    
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=handlers
    )


def set_seed(seed: int) -> None:
    """
    Set random seeds for reproducibility.
    
    Args:
        seed: Random seed value
    """
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def load_config(config_path: str) -> dict:
    """
    Load configuration from YAML file.
    
    Args:
        config_path: Path to config file
        
    Returns:
        Configuration dictionary
    """
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    return config


def load_references(references_path: str) -> dict:
    """
    Load reference data from JSON file.
    
    Args:
        references_path: Path to references.json
        
    Returns:
        References dictionary
    """
    with open(references_path, 'r', encoding='utf-8') as f:
        references = json.load(f)
    return references


def main():
    """Main evaluation pipeline execution."""
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Voice AI Evaluation Pipeline"
    )
    parser.add_argument(
        "--config",
        type=str,
        default="config/config.yaml",
        help="Path to configuration file"
    )
    parser.add_argument(
        "--audio-dir",
        type=str,
        default=None,
        help="Override audio directory from config"
    )
    parser.add_argument(
        "--references",
        type=str,
        default=None,
        help="Override references file from config"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default=None,
        help="Override output directory from config"
    )
    
    args = parser.parse_args()
    
    # Load configuration
    print("Loading configuration...")
    config = load_config(args.config)
    
    # Setup logging
    setup_logging(config)
    logger = logging.getLogger(__name__)
    logger.info("="*60)
    logger.info("VOICE AI EVALUATION PIPELINE")
    logger.info("="*60)
    
    # Set random seed for reproducibility
    seed = config["evaluation"]["seed"]
    set_seed(seed)
    logger.info(f"Random seed set to: {seed}")
    
    # Override config with command line arguments
    if args.audio_dir:
        config["dataset"]["audio_dir"] = args.audio_dir
    if args.references:
        config["dataset"]["references_file"] = args.references
    if args.output_dir:
        config["output"]["results_dir"] = args.output_dir
    
    # Load references
    references_file = config["dataset"]["references_file"]
    logger.info(f"Loading references from: {references_file}")
    
    if not os.path.exists(references_file):
        logger.error(f"References file not found: {references_file}")
        print(f"\nError: References file not found: {references_file}")
        print("Please create a references.json file in the data directory.")
        return 1
    
    references = load_references(references_file)
    logger.info(f"Loaded {len(references)} reference samples")
    
    # Verify audio directory
    audio_dir = config["dataset"]["audio_dir"]
    if not os.path.exists(audio_dir):
        logger.error(f"Audio directory not found: {audio_dir}")
        print(f"\nError: Audio directory not found: {audio_dir}")
        print("Please create the audio directory and add audio files.")
        return 1
    
    # Initialize evaluator
    logger.info("Initializing Voice AI Evaluator...")
    try:
        evaluator = VoiceAIEvaluator(
            whisper_model=config["models"]["whisper"]["model_name"],
            llm_model=config["models"]["llm"]["model_name"],
            llm_base_url=config["models"]["llm"]["base_url"],
            seed=seed
        )
    except Exception as e:
        logger.error(f"Failed to initialize evaluator: {e}")
        print(f"\nError: Failed to initialize evaluator: {e}")
        return 1
    
    # Check dependencies
    logger.info("Checking dependencies...")
    status = evaluator.check_dependencies()
    for service, available in status.items():
        status_str = "[OK]" if available else "[FAIL]"
        logger.info(f"  {status_str} {service}: {'Available' if available else 'Not Available'}")
    
    if not status["ollama"]:
        logger.warning("Ollama service is not available. Please start Ollama server.")
        print("\nWarning: Ollama service is not available.")
        print("Please start Ollama with: ollama serve")
        print(f"And ensure model '{config['models']['llm']['model_name']}' is installed.")
        return 1
    
    # Run evaluation
    logger.info("\nStarting evaluation...")
    print("\n" + "="*60)
    print("Starting Voice AI Evaluation")
    print("="*60)
    
    try:
        results = evaluator.evaluate_dataset(
            references=references,
            audio_dir=audio_dir,
            system_prompt=config["evaluation"].get("system_prompt")
        )
    except Exception as e:
        logger.error(f"Evaluation failed: {e}", exc_info=True)
        print(f"\nError: Evaluation failed: {e}")
        return 1
    
    if not results:
        logger.error("No results generated")
        print("\nError: No results were generated. Check logs for details.")
        return 1
    
    logger.info(f"Evaluation completed: {len(results)} samples processed")
    
    # Calculate summary metrics
    logger.info("Calculating summary metrics...")
    summary = evaluator.calculate_summary_metrics(results)
    
    # Generate reports
    logger.info("Generating reports...")
    output_dir = config["output"]["results_dir"]
    report_gen = ReportGenerator(output_dir=output_dir)
    
    dataset_name = config["dataset"]["dataset_name"]
    
    # Generate batch report
    batch_report_path = report_gen.generate_batch_report(
        results=results,
        summary=summary,
        dataset_name=dataset_name
    )
    logger.info(f"Batch report saved: {batch_report_path}")
    
    # Generate summary report
    if config["output"].get("generate_summary", True):
        summary_report_path = report_gen.generate_summary_report(
            summary=summary,
            dataset_name=dataset_name
        )
        logger.info(f"Summary report saved: {summary_report_path}")
    
    # Generate CSV report
    if config["output"].get("generate_csv", True):
        csv_report_path = report_gen.generate_csv_report(results)
        logger.info(f"CSV report saved: {csv_report_path}")
    
    # Generate individual reports if requested
    if config["output"].get("generate_individual_reports", False):
        for result in results:
            report_gen.generate_individual_report(result)
    
    # Print summary to console
    report_gen.print_summary(summary)
    
    logger.info("="*60)
    logger.info("EVALUATION COMPLETED SUCCESSFULLY")
    logger.info("="*60)
    
    print(f"\nResults saved to: {output_dir}")
    print(f"Batch report: {batch_report_path}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
