"""
Evaluation Report Generator

Generates structured JSON reports and summaries from evaluation results.
"""

import json
import logging
from typing import Dict, Any, List
from pathlib import Path
from datetime import datetime

logger = logging.getLogger(__name__)


class ReportGenerator:
    """
    Generates evaluation reports in various formats.
    """
    
    def __init__(self, output_dir: str = "results"):
        """
        Initialize report generator.
        
        Args:
            output_dir: Directory to save reports
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        logger.info(f"Report generator initialized with output dir: {output_dir}")
        
    def generate_individual_report(
        self,
        result: Dict[str, Any],
        output_path: str = None
    ) -> str:
        """
        Generate report for a single evaluation.
        
        Args:
            result: Evaluation result dictionary
            output_path: Optional custom output path
            
        Returns:
            Path to generated report file
        """
        if output_path is None:
            audio_name = Path(result["audio_file"]).stem
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = self.output_dir / f"report_{audio_name}_{timestamp}.json"
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Individual report saved: {output_path}")
        return str(output_path)
        
    def generate_batch_report(
        self,
        results: List[Dict[str, Any]],
        summary: Dict[str, Any],
        dataset_name: str = "voice_eval",
        output_path: str = None
    ) -> str:
        """
        Generate comprehensive report for batch evaluation.
        
        Args:
            results: List of individual evaluation results
            summary: Summary metrics dictionary
            dataset_name: Name of the evaluated dataset
            output_path: Optional custom output path
            
        Returns:
            Path to generated report file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if output_path is None:
            output_path = self.output_dir / f"batch_report_{dataset_name}_{timestamp}.json"
        
        report = {
            "dataset": dataset_name,
            "timestamp": timestamp,
            "summary": summary,
            "individual_results": results
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Batch report saved: {output_path}")
        return str(output_path)
        
    def generate_summary_report(
        self,
        summary: Dict[str, Any],
        dataset_name: str = "voice_eval",
        output_path: str = None
    ) -> str:
        """
        Generate summary-only report.
        
        Args:
            summary: Summary metrics dictionary
            dataset_name: Name of the evaluated dataset
            output_path: Optional custom output path
            
        Returns:
            Path to generated report file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if output_path is None:
            output_path = self.output_dir / f"summary_{dataset_name}_{timestamp}.json"
        
        report = {
            "dataset": dataset_name,
            "timestamp": timestamp,
            "summary": summary
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Summary report saved: {output_path}")
        return str(output_path)
        
    def generate_csv_report(
        self,
        results: List[Dict[str, Any]],
        output_path: str = None
    ) -> str:
        """
        Generate CSV report for easy analysis in spreadsheet tools.
        
        Args:
            results: List of evaluation results
            output_path: Optional custom output path
            
        Returns:
            Path to generated CSV file
        """
        import csv
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if output_path is None:
            output_path = self.output_dir / f"report_{timestamp}.csv"
        
        if not results:
            logger.warning("No results to export to CSV")
            return None
        
        # Define CSV headers
        headers = [
            "audio_file",
            "transcription_reference",
            "transcription_generated",
            "answer_expected",
            "answer_generated",
            "wer",
            "semantic_similarity",
            "hallucination_rate",
            "speech_latency",
            "llm_latency",
            "total_latency"
        ]
        
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            
            for result in results:
                row = {
                    "audio_file": result["audio_file"],
                    "transcription_reference": result["transcription"]["reference"],
                    "transcription_generated": result["transcription"]["generated"],
                    "answer_expected": result["llm_response"]["expected"],
                    "answer_generated": result["llm_response"]["generated"],
                    "wer": result["metrics"]["wer"],
                    "semantic_similarity": result["metrics"]["semantic_similarity"],
                    "hallucination_rate": result["metrics"]["hallucination_rate"],
                    "speech_latency": result["metrics"]["speech_latency"],
                    "llm_latency": result["metrics"]["llm_latency"],
                    "total_latency": result["metrics"]["total_latency"]
                }
                writer.writerow(row)
        
        logger.info(f"CSV report saved: {output_path}")
        return str(output_path)
        
    def print_summary(self, summary: Dict[str, Any]) -> None:
        """
        Print summary metrics to console.
        
        Args:
            summary: Summary metrics dictionary
        """
        print("\n" + "="*60)
        print("VOICE AI EVALUATION SUMMARY")
        print("="*60)
        
        if "total_samples" in summary:
            print(f"\nTotal Samples: {summary['total_samples']}")
        
        if "average_metrics" in summary:
            print("\nAverage Metrics:")
            print("-" * 40)
            metrics = summary["average_metrics"]
            print(f"  WER:                  {metrics.get('wer', 0):.4f}")
            print(f"  Semantic Similarity:  {metrics.get('semantic_similarity', 0):.4f}")
            print(f"  Hallucination Rate:   {metrics.get('hallucination_rate', 0):.4f}")
            print(f"  Speech Latency:       {metrics.get('speech_latency', 0):.4f}s")
            print(f"  LLM Latency:          {metrics.get('llm_latency', 0):.4f}s")
            print(f"  Total Latency:        {metrics.get('total_latency', 0):.4f}s")
        
        if "best_sample" in summary:
            print("\nBest Sample:")
            print(f"  File: {summary['best_sample']['file']}")
            print(f"  WER:  {summary['best_sample']['wer']:.4f}")
        
        if "worst_sample" in summary:
            print("\nWorst Sample:")
            print(f"  File: {summary['worst_sample']['file']}")
            print(f"  WER:  {summary['worst_sample']['wer']:.4f}")
        
        print("\n" + "="*60 + "\n")
