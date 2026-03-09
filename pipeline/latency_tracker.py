"""
Latency Tracking Utilities

Provides timing utilities for measuring performance across the pipeline.
"""

import time
import logging
from typing import Dict, Any, Optional
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class LatencyTracker:
    """
    Tracks latency measurements across pipeline stages.
    """
    
    def __init__(self):
        """Initialize latency tracker."""
        self.measurements: Dict[str, float] = {}
        
    def record(self, stage: str, latency: float) -> None:
        """
        Record latency for a pipeline stage.
        
        Args:
            stage: Name of the pipeline stage
            latency: Latency in seconds
        """
        self.measurements[stage] = round(latency, 4)
        logger.debug(f"Recorded latency for '{stage}': {latency:.4f}s")
        
    @contextmanager
    def measure(self, stage: str):
        """
        Context manager for measuring execution time.
        
        Args:
            stage: Name of the stage being measured
            
        Usage:
            with tracker.measure("processing"):
                # code to measure
        """
        start_time = time.time()
        try:
            yield
        finally:
            latency = time.time() - start_time
            self.record(stage, latency)
            
    def get_measurement(self, stage: str) -> Optional[float]:
        """
        Get latency measurement for a specific stage.
        
        Args:
            stage: Name of the stage
            
        Returns:
            Latency in seconds, or None if not found
        """
        return self.measurements.get(stage)
        
    def get_all_measurements(self) -> Dict[str, float]:
        """
        Get all latency measurements.
        
        Returns:
            Dictionary of stage names to latencies
        """
        return self.measurements.copy()
        
    def get_total_latency(self) -> float:
        """
        Calculate total pipeline latency.
        
        Returns:
            Sum of all latencies in seconds
        """
        return round(sum(self.measurements.values()), 4)
        
    def reset(self) -> None:
        """Clear all measurements."""
        self.measurements.clear()
        
    def get_summary(self) -> Dict[str, Any]:
        """
        Get summary of latency measurements.
        
        Returns:
            Dictionary containing individual and total latencies
        """
        return {
            "stages": self.get_all_measurements(),
            "total_latency": self.get_total_latency()
        }
