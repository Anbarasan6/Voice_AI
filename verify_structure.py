"""
Verify Project Structure

This script verifies that all project files and directories are in place.
"""

import os
from pathlib import Path

def check_path(path, path_type="file"):
    """Check if a path exists and return status."""
    exists = os.path.exists(path)
    status = "✓" if exists else "✗"
    item_type = "📁" if path_type == "dir" else "📄"
    print(f"  {status} {item_type} {path}")
    return exists

def main():
    print("\n" + "="*60)
    print("Voice AI Evaluation Pipeline - Structure Verification")
    print("="*60 + "\n")
    
    base_dir = Path(__file__).parent
    
    # Track results
    all_good = True
    
    # Core directories
    print("📁 Core Directories:")
    dirs = [
        "pipeline",
        "metrics",
        "evaluation",
        "tests",
        "config",
        "data",
        "data/audio",
        "results"
    ]
    for d in dirs:
        if not check_path(base_dir / d, "dir"):
            all_good = False
    
    # Pipeline files
    print("\n📄 Pipeline Module:")
    files = [
        "pipeline/__init__.py",
        "pipeline/transcription.py",
        "pipeline/llm_inference.py",
        "pipeline/latency_tracker.py"
    ]
    for f in files:
        if not check_path(base_dir / f):
            all_good = False
    
    # Metrics files
    print("\n📄 Metrics Module:")
    files = [
        "metrics/__init__.py",
        "metrics/wer.py",
        "metrics/semantic_similarity.py",
        "metrics/hallucination.py"
    ]
    for f in files:
        if not check_path(base_dir / f):
            all_good = False
    
    # Evaluation files
    print("\n📄 Evaluation Module:")
    files = [
        "evaluation/__init__.py",
        "evaluation/evaluator.py",
        "evaluation/report_generator.py"
    ]
    for f in files:
        if not check_path(base_dir / f):
            all_good = False
    
    # Test files
    print("\n📄 Test Suite:")
    files = [
        "tests/__init__.py",
        "tests/test_metrics.py"
    ]
    for f in files:
        if not check_path(base_dir / f):
            all_good = False
    
    # Configuration and data
    print("\n📄 Configuration & Data:")
    files = [
        "config/config.yaml",
        "data/references.json"
    ]
    for f in files:
        if not check_path(base_dir / f):
            all_good = False
    
    # Main files
    print("\n📄 Main Files:")
    files = [
        "main.py",
        "requirements.txt",
        "README.md",
        "QUICKSTART.md",
        "PROJECT_OVERVIEW.md",
        "example_usage.py",
        ".gitignore"
    ]
    for f in files:
        if not check_path(base_dir / f):
            all_good = False
    
    # Summary
    print("\n" + "="*60)
    if all_good:
        print("✓ All project files and directories are in place!")
        print("="*60)
        print("\nNext steps:")
        print("  1. Run setup script: ./setup.ps1 (Windows) or ./setup.sh (Linux/Mac)")
        print("  2. Or manually: pip install -r requirements.txt")
        print("  3. Install Ollama and pull llama3 model")
        print("  4. Add audio files to data/audio/")
        print("  5. Run: python main.py")
    else:
        print("✗ Some files or directories are missing!")
        print("="*60)
        print("\nPlease check the output above for missing items.")
    print("\n")
    
    return 0 if all_good else 1

if __name__ == "__main__":
    exit(main())
