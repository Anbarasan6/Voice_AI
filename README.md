# Voice AI Evaluation Pipeline

A comprehensive Python-based evaluation framework for Voice AI systems that process spoken input and generate LLM responses. This pipeline provides deterministic, repeatable evaluation with multiple metrics to assess both transcription accuracy and LLM response quality.

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/streamlit-1.31.0-red)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20Mac-lightgrey)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Quick Start](#quick-start)
  - [Streamlit Web UI](#option-1-streamlit-web-ui-recommended-)
  - [Command Line Interface](#option-2-command-line-interface)
- [Streamlit Features](#streamlit-ui-features)
- [Configuration](#configuration)
- [Evaluation Metrics](#evaluation-metrics)
- [Project Structure](#project-structure)
- [Usage Examples](#usage-examples)
- [Dataset Format](#dataset-format)
- [Output Reports](#output-reports)
- [Testing](#testing)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

---

## 🎯 Overview

The Voice AI Evaluation Pipeline is designed to evaluate end-to-end Voice AI systems through a systematic approach:

1. **Audio Input** → Accepts WAV audio files
2. **Speech-to-Text** → Transcribes using OpenAI Whisper
3. **LLM Inference** → Generates responses using local LLM (Ollama)
4. **Metric Calculation** → Computes WER, semantic similarity, hallucination rate
5. **Report Generation** → Produces structured JSON and CSV reports

### Key Benefits

✅ **Deterministic Evaluation** - Reproducible results across runs  
✅ **Multiple Metrics** - Comprehensive quality assessment  
✅ **Local Execution** - No external API dependencies  
✅ **Extensible Architecture** - Easy to add new metrics  
✅ **Production-Ready** - Clean code with logging and error handling

---

## ✨ Features

### Core Capabilities

- 🌐 **Modern Web UI**: Beautiful Streamlit interface with real-time evaluation
- 🎤 **Audio Input**: Upload files (WAV, MP3, OGG, FLAC, M4A) or record in real-time
- 🎙️ **Real-time Recording**: Built-in microphone recording with instant playback
- 🗣️ **Speech Recognition**: OpenAI Whisper with deterministic settings
- 🤖 **LLM Integration**: Ollama support for local inference
- 📊 **Comprehensive Metrics**:
  - Word Error Rate (WER)
  - Semantic Similarity
  - Hallucination Detection
  - Latency Measurements
- 📈 **Report Generation**: JSON, CSV, and summary reports
- 📉 **Interactive Visualizations**: Plotly charts for metrics comparison
- 🧪 **Unit Testing**: Full test coverage
- ⚙️ **Configuration**: YAML-based configuration
- 🔄 **Reproducibility**: Seed-based deterministic execution
- 💻 **Dual Interface**: Web UI and Command Line options

---

## 🏗️ Architecture

```
┌─────────────┐
│ Audio Input │
│  (WAV file) │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│  Whisper STT    │  ← Deterministic (temp=0, beam=1)
│  Transcription  │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│   LLM Inference │  ← Ollama (temp=0, seed=42)
│   (Ollama/llama3)│
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Metric Calculation │
│  • WER          │
│  • Semantic Sim │
│  • Hallucination│
│  • Latency      │
└──────┬──────────┘
       │
       ▼
┌─────────────────┐
│ Report Generator│
│  • JSON         │
│  • CSV          │
│  • Summary      │
└─────────────────┘
```

### Module Organization

- **pipeline/**: Audio processing and LLM inference
  - `transcription.py` - Whisper STT
  - `llm_inference.py` - Ollama integration
  - `latency_tracker.py` - Performance monitoring

- **metrics/**: Evaluation metrics
  - `wer.py` - Word Error Rate
  - `semantic_similarity.py` - Sentence embeddings
  - `hallucination.py` - Content validation

- **evaluation/**: Orchestration and reporting
  - `evaluator.py` - Main evaluation engine
  - `report_generator.py` - Report creation

---

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- CUDA-capable GPU (optional, for faster processing)
- Ollama installed and running

### Step 1: Clone Repository

```bash
cd Voice_AI
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Core Dependencies:**
- `openai-whisper` - Speech-to-text
- `torch` / `torchaudio` - Deep learning framework
- `sentence-transformers` - Semantic similarity
- `requests` - HTTP client for Ollama
- `jiwer` - WER calculation
- `PyYAML` - Configuration parsing

**Web UI Dependencies:**
- `streamlit` - Modern web framework
- `plotly` - Interactive visualizations
- `pandas` - Data manipulation
- `audio-recorder-streamlit` - Real-time audio recording

**Optional: Install Audio Recording Feature**

```bash
# Windows
.\install_audio_recorder.bat

# PowerShell
.\install_audio_recorder.ps1

# Manual
pip install audio-recorder-streamlit
```

### Step 4: Install Ollama

Download and install Ollama from [https://ollama.ai](https://ollama.ai)

```bash
# Install Ollama (Windows/Mac/Linux)
# Follow instructions at: https://ollama.ai/download

# Pull the llama3 model
ollama pull llama3

# Start Ollama server
ollama serve
```

### Step 5: Verify Installation

```bash
python -c "import whisper; import torch; print('✓ Installation successful')"
```

---

## 🚀 Quick Start

### Option 1: Streamlit Web UI (Recommended) 🌟

The **easiest and most powerful** way to use the pipeline is through the modern Streamlit web interface:

#### Quick Launch

```bash
# Windows (PowerShell)
.\run_ui.ps1

# Windows (Command Prompt)
run_ui.bat

# Or directly
streamlit run app.py
```

Then open your browser to **http://localhost:8501**

#### 🎨 Streamlit UI Features

**🎤 Dual Audio Input Methods:**
- **Upload Files**: Drag & drop audio files (WAV, MP3, OGG, FLAC, M4A)
- **Real-time Recording**: Record directly from your microphone with one click
  - Visual recording indicator
  - Instant playback preview
  - Automatic file saving

**📊 Interactive Dashboard:**
- Real-time evaluation progress
- Live metric calculations
- Interactive Plotly visualizations
- Comparison charts across samples
- Latency breakdown analysis

**🔧 Configuration Panel (Sidebar):**
- Model selection (Whisper: tiny/base/small/medium/large)
- LLM model configuration
- Random seed for reproducibility
- One-click model initialization

**📈 Results & Reports:**
- Detailed metrics display
- WER, Semantic Similarity, Hallucination Rate
- Transcription comparison view
- LLM response comparison
- Download reports (JSON/CSV formats)
- Clear and restart functionality

**📚 Built-in Documentation:**
- Complete user guide in the app
- Metric explanations
- Quick reference examples
- Troubleshooting tips

**🎯 Four Main Tabs:**
1. **📤 Single Evaluation**: Evaluate one audio file (upload or record)
2. **📁 Batch Evaluation**: Process multiple files at once
3. **📊 Results Dashboard**: View metrics, charts, and aggregate statistics
4. **📚 Documentation**: Complete in-app help and guides

#### 🎙️ How to Use Audio Recording

1. Go to **Single Evaluation** tab
2. Select **"🎙️ Record Audio (Real-time)"**
3. Click the microphone icon to start recording
4. Speak your audio query
5. Click microphone again to stop
6. Listen to the playback
7. Enter reference data
8. Click "🚀 Evaluate"

**Browser Compatibility:**
- ✅ Chrome/Edge (Recommended)
- ⚠️ Firefox (May have issues)
- ⚠️ Safari (Limited support)

See [UI_GUIDE.md](UI_GUIDE.md) and [AUDIO_FEATURES_GUIDE.md](AUDIO_FEATURES_GUIDE.md) for detailed documentation.

### Option 2: Command Line Interface

For automated workflows and batch processing:

### 1. Prepare Your Dataset

```bash
# Place audio files in data/audio/
data/audio/
  sample1.wav
  sample2.wav
  sample3.wav
```

### 2. Create References File

Edit `data/references.json`:

```json
{
  "sample1.wav": {
    "reference_transcription": "What is artificial intelligence",
    "expected_answer": "Artificial intelligence is a field of computer science..."
  }
}
```

### 3. Run Evaluation

```bash
python main.py
```

### 4. View Results

Results are saved in the `results/` directory:
- `batch_report_*.json` - Complete evaluation results
- `summary_*.json` - Aggregate metrics
- `report_*.csv` - Spreadsheet-compatible format

---

## 🎨 Streamlit UI Features

### Interface Overview

The Streamlit web UI provides a modern, interactive interface with four main tabs:

#### 📤 Tab 1: Single Evaluation

**Audio Input Options:**
- **Upload Mode**: Drag & drop files (WAV, MP3, OGG, FLAC, M4A)
- **Recording Mode**: Real-time microphone recording
  - Click-to-record interface
  - Live recording indicator
  - Instant audio playback
  - Automatic file management

**Evaluation Process:**
1. Choose input method (upload or record)
2. Provide audio input
3. Enter reference transcription
4. Enter expected LLM response
5. Click "🚀 Evaluate"
6. View detailed results instantly

**Results Display:**
- Metric cards (WER, Similarity, Hallucination, Latency)
- Transcription comparison
- LLM response comparison
- Detailed breakdowns with expandable sections

#### 📁 Tab 2: Batch Evaluation

Process multiple audio files at once using `data/references.json`:
- Load all samples automatically
- Progress tracking for each file
- Aggregate statistics
- Summary table view
- Download batch reports

#### 📊 Tab 3: Results Dashboard

Interactive visualizations and analytics:
- **Overall Performance Metrics**: Average WER, Similarity, Hallucination, Latency
- **Metrics Comparison Chart**: Bar chart comparing all metrics across samples
- **Latency Breakdown**: Stacked bar chart showing STT vs LLM time
- **Detailed Results Table**: Sortable, filterable data view
- **Export Options**: Download JSON or CSV reports

#### 📚 Tab 4: Documentation

Built-in comprehensive help:
- Getting started guide
- Metrics explanations  
- Feature walkthroughs
- Troubleshooting tips
- Best practices
- File format requirements

### ⚙️ Sidebar Configuration

**Model Settings:**
- Whisper model selection (tiny → large)
- LLM model name configuration
- Base URL for Ollama server

**Evaluation Settings:**
- Random seed for reproducibility
- System prompt customization

**Quick Actions:**
- Initialize models button
- Status indicators
- About section

### 🎙️ Audio Recording Feature

**Requirements:**
```bash
pip install audio-recorder-streamlit
```

**Usage:**
1. Select "🎙️ Record Audio (Real-time)"
2. Click microphone icon to start
3. Speak your query
4. Click icon again to stop
5. Review playback
6. Proceed with evaluation

**Browser Support:**
- ✅ **Chrome** - Full support (Recommended)
- ✅ **Edge** - Full support (Recommended)
- ⚠️ **Firefox** - Partial support
- ⚠️ **Safari** - Limited support

**Permissions:**
- Browser will request microphone access
- Click "Allow" when prompted
- Check browser settings if blocked

### 📈 Visualization Features

**Interactive Charts (Plotly):**
- Hover for detailed values
- Zoom and pan
- Download as PNG
- Responsive design

**Metric Comparison:**
- Bar charts for multi-sample comparison
- Color-coded by metric type
- Automatic scaling

**Latency Analysis:**
- Stacked charts showing pipeline stages
- Individual component timing
- Total end-to-end latency

### 💡 Quick Examples in UI

**Example 1: Math Query**
```
Recording: "What is 15 times 7?"
Reference: "What is 15 times 7?"
Expected: "15 times 7 equals 105."
```

**Example 2: Knowledge Question**
```
Recording: "Who invented the telephone?"
Reference: "Who invented the telephone?"
Expected: "Alexander Graham Bell invented the telephone."
```

### 🚀 Running the Streamlit App

**Standard Launch:**
```bash
streamlit run app.py
```

**Custom Port:**
```bash
streamlit run app.py --server.port 8502
```

**Network Access:**
```bash
streamlit run app.py --server.address 0.0.0.0
```

**Development Mode:**
```bash
streamlit run app.py --server.runOnSave true
```

See [UI_GUIDE.md](UI_GUIDE.md) for complete Streamlit documentation.

---

## ⚙️ Configuration

Edit `config/config.yaml` to customize the pipeline:

```yaml
# Model Configuration
models:
  whisper:
    model_name: "base"  # tiny, base, small, medium, large
    device: null  # auto-detect or specify "cuda"/"cpu"
  
  llm:
    model_name: "llama3"
    base_url: "http://localhost:11434"
    max_tokens: 512

# Evaluation Settings
evaluation:
  seed: 42  # For reproducibility
  system_prompt: "You are a helpful AI assistant..."

# Dataset Configuration
dataset:
  audio_dir: "data/audio"
  references_file: "data/references.json"
  dataset_name: "voice_eval_v1"

# Output Configuration
output:
  results_dir: "results"
  generate_csv: true
  generate_summary: true
```

### Command Line Overrides

```bash
python main.py --config custom_config.yaml
python main.py --audio-dir path/to/audio
python main.py --output-dir custom_results
```

---

## 📊 Evaluation Metrics

### 1. Word Error Rate (WER)

Measures transcription accuracy by comparing generated vs. reference transcription.

**Formula**: `WER = (S + D + I) / N`
- S = Substitutions
- D = Deletions
- I = Insertions
- N = Total words

**Range**: 0 (perfect) to 1 (completely wrong)

**Library**: `jiwer`

### 2. Semantic Similarity

Evaluates how semantically similar the LLM response is to the expected answer.

**Method**: Sentence embeddings + cosine similarity

**Model**: `all-MiniLM-L6-v2` (Sentence Transformers)

**Range**: 0 (completely different) to 1 (identical meaning)

### 3. Hallucination Rate

Detects if the LLM introduces unsupported information.

**Method**: Token-level comparison with stopword filtering

**Calculation**: `unsupported_tokens / total_tokens`

**Range**: 0 (no hallucination) to 1 (complete hallucination)

### 4. Latency Metrics

Measures processing time for each pipeline stage:

- **speech_latency**: Time for speech-to-text
- **llm_latency**: Time for LLM inference
- **total_latency**: End-to-end processing time

**Unit**: Seconds

---

## 📁 Project Structure

```
Voice_AI/
│
├── 📱 Main Applications
│   ├── app.py                      # Streamlit Web UI (with audio recording)
│   ├── main.py                     # Command Line Interface
│   └── requirements.txt            # Python dependencies
│
├── 🔧 Core Modules
│   ├── pipeline/                   # Audio & LLM Processing
│   │   ├── __init__.py
│   │   ├── transcription.py        # Whisper Speech-to-Text
│   │   ├── llm_inference.py        # Ollama LLM Integration
│   │   └── latency_tracker.py      # Performance Monitoring
│   │
│   ├── metrics/                    # Evaluation Metrics
│   │   ├── __init__.py
│   │   ├── wer.py                  # Word Error Rate
│   │   ├── semantic_similarity.py  # Semantic Matching
│   │   └── hallucination.py        # Hallucination Detection
│   │
│   └── evaluation/                 # Orchestration & Reporting
│       ├── __init__.py
│       ├── evaluator.py            # Main Evaluation Engine
│       └── report_generator.py     # Report Generation
│
├── ⚙️ Configuration
│   └── config/
│       └── config.yaml             # Pipeline Configuration
│
├── 📊 Data
│   └── data/
│       ├── audio/                  # Audio Files (WAV, MP3, etc.)
│       │   └── README.md
│       └── references.json         # Ground Truth Data
│
├── 📈 Results
│   └── results/                    # Generated Reports
│       └── README.md
│
├── 🧪 Testing
│   └── tests/
│       ├── __init__.py
│       └── test_metrics.py         # Unit Tests
│
├── 🚀 Launch Scripts
│   ├── run_ui.bat                  # Launch Web UI (Windows)
│   ├── run_ui.ps1                  # Launch Web UI (PowerShell)
│   ├── run.bat                     # Run CLI (Windows)
│   ├── run.ps1                     # Run CLI (PowerShell)
│   ├── setup.ps1                   # Setup Environment (PowerShell)
│   ├── setup.sh                    # Setup Environment (Linux/Mac)
│   ├── install_audio_recorder.bat  # Install Audio Recording
│   └── install_audio_recorder.ps1  # Install Audio Recording
│
├── 🛠️ Utilities
│   ├── generate_test_audio.py      # Generate Test Audio Files
│   ├── example_usage.py            # Usage Examples
│   └── verify_structure.py         # Verify Project Structure
│
├── 📚 Documentation
│   ├── README.md                   # Main Documentation (This File)
│   ├── QUICKSTART.md               # Quick Start Guide
│   ├── UI_GUIDE.md                 # Web UI Documentation
│   ├── AUDIO_FEATURES_GUIDE.md     # Audio Features Guide
│   ├── NEW_FEATURES.md             # Latest Features
│   ├── ARCHITECTURE.md             # System Architecture
│   ├── IMPLEMENTATION_SUMMARY.md   # Implementation Details
│   ├── PROJECT_OVERVIEW.md         # Project Overview
│   ├── CONTRIBUTING.md             # Contribution Guidelines
│   ├── LICENSE                     # MIT License
│   └── example_output_report.json  # Sample Output
│
└── 🔒 Git Configuration
    └── .gitignore                  # Git Ignore Rules
```

### Key Directories

- **`app.py`**: Modern Streamlit web interface with audio recording
- **`main.py`**: Command-line interface for batch processing
- **`pipeline/`**: Core audio processing and LLM inference logic
- **`metrics/`**: Evaluation metric implementations
- **`evaluation/`**: High-level orchestration and reporting
- **`config/`**: YAML configuration files
- **`data/`**: Input audio files and reference data
- **`results/`**: Output reports (JSON, CSV, summaries)
- **`tests/`**: Unit tests for metrics and components
- **Documentation**: Comprehensive guides for all features

---

## 💡 Usage Examples

### Basic Evaluation

```bash
python main.py
```

### Custom Configuration

```bash
python main.py --config config/custom_config.yaml
```

### Specify Audio Directory

```bash
python main.py --audio-dir /path/to/audio --references /path/to/references.json
```

### Custom Output Location

```bash
python main.py --output-dir /path/to/results
```

### Programmatic Usage

```python
from evaluation.evaluator import VoiceAIEvaluator
from evaluation.report_generator import ReportGenerator

# Initialize evaluator
evaluator = VoiceAIEvaluator(
    whisper_model="base",
    llm_model="llama3",
    seed=42
)

# Evaluate single sample
result = evaluator.evaluate_sample(
    audio_path="data/audio/sample1.wav",
    reference_transcription="What is AI",
    expected_answer="AI is artificial intelligence..."
)

# Generate report
report_gen = ReportGenerator(output_dir="results")
report_gen.generate_individual_report(result)
```

---

## 📋 Dataset Format

### References JSON Structure

```json
{
  "audio_filename.wav": {
    "reference_transcription": "Ground truth transcription",
    "expected_answer": "Expected LLM response"
  },
  "another_file.wav": {
    "reference_transcription": "Another transcription",
    "expected_answer": "Another expected answer"
  }
}
```

### Audio File Requirements

- **Format**: WAV (recommended)
- **Sample Rate**: 16kHz+ (recommended)
- **Channels**: Mono or Stereo
- **Encoding**: PCM

### Creating Test Audio

```python
# Using pyttsx3 for text-to-speech
import pyttsx3

engine = pyttsx3.init()
engine.save_to_file("What is artificial intelligence", "sample1.wav")
engine.runAndWait()
```

---

## 📄 Output Reports

### 1. Batch Report (`batch_report_*.json`)

Complete evaluation results for all samples:

```json
{
  "dataset": "voice_eval_v1",
  "timestamp": "20260308_143022",
  "summary": {
    "total_samples": 50,
    "average_metrics": {
      "wer": 0.08,
      "semantic_similarity": 0.90,
      "hallucination_rate": 0.04,
      "total_latency": 1.32
    }
  },
  "individual_results": [...]
}
```

### 2. Individual Result Format

```json
{
  "audio_file": "sample1.wav",
  "transcription": {
    "reference": "What is artificial intelligence",
    "generated": "what is artificial intelligence",
    "language": "en"
  },
  "llm_response": {
    "expected": "AI is...",
    "generated": "Artificial intelligence is...",
    "tokens": 45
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
```

### 3. CSV Report

Spreadsheet-compatible format with columns:
- audio_file
- transcription_reference
- transcription_generated
- answer_expected
- answer_generated
- wer
- semantic_similarity
- hallucination_rate
- speech_latency
- llm_latency
- total_latency

---

## 🧪 Testing

### Run All Tests

```bash
pytest tests/ -v
```

### Run Specific Test File

```bash
pytest tests/test_metrics.py -v
```

### Run with Coverage

```bash
pytest tests/ --cov=. --cov-report=html
```

### Test Structure

- `test_metrics.py` - Tests for all evaluation metrics
  - WER calculation
  - Semantic similarity
  - Hallucination detection
  - Latency tracking

---

## 🔧 Troubleshooting

### Issue: Ollama Connection Failed

**Error**: `Ollama service is not available`

**Solution**:
```bash
# Start Ollama server
ollama serve

# Verify it's running
curl http://localhost:11434/api/tags
```

### Issue: CUDA Out of Memory

**Error**: `CUDA out of memory`

**Solution**:
```yaml
# Edit config/config.yaml
models:
  whisper:
    model_name: "tiny"  # Use smaller model
    device: "cpu"  # Force CPU
```

### Issue: Audio File Not Found

**Error**: `Audio file not found`

**Solution**:
- Verify file exists in `data/audio/`
- Check filename matches entry in `references.json`
- Ensure correct path separators for your OS

### Issue: Import Errors

**Error**: `ModuleNotFoundError`

**Solution**:
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### Issue: Slow Performance

**Optimization Tips**:
1. Use GPU if available (`device: "cuda"`)
2. Use smaller Whisper model (`tiny` or `base`)
3. Reduce `max_tokens` for LLM
4. Process files in batches

---

## 🎓 Detailed Metric Explanations

### Understanding WER

**Example**:
- Reference: "the cat sat on the mat"
- Hypothesis: "the cat sit on mat"
- Errors: 1 substitution (sat→sit), 1 deletion (the)
- WER = 2/6 = 0.33

**Interpreting WER**:
- < 0.05: Excellent transcription
- 0.05-0.15: Good transcription
- 0.15-0.30: Acceptable transcription
- \> 0.30: Poor transcription

### Understanding Semantic Similarity

**Example**:
- Expected: "Paris is the capital of France"
- Generated: "France's capital city is Paris"
- Similarity: ~0.95 (high semantic overlap)

**Interpreting Similarity**:
- > 0.90: Semantically equivalent
- 0.70-0.90: Similar meaning
- 0.50-0.70: Partially related
- < 0.50: Different meaning

### Understanding Hallucination Rate

**Example**:
- Reference: "Python is a programming language"
- Generated: "Python is a programming language created by aliens"
- Hallucination: "aliens" is unsupported
- Rate: 1/7 meaningful tokens = 0.14

**Interpreting Hallucination**:
- < 0.10: Minimal hallucination
- 0.10-0.30: Moderate hallucination
- \> 0.30: High hallucination

---

## 🚀 Advanced Usage

### Custom Metrics

Add your own metrics by creating a new file in `metrics/`:

```python
# metrics/custom_metric.py
class CustomMetric:
    def calculate(self, reference, generated):
        # Your metric logic
        return {"score": 0.95}
```

Then integrate in `evaluation/evaluator.py`.

### Different LLM Backends

**Using llama.cpp**:

Modify `pipeline/llm_inference.py` to add llama.cpp support.

**Using Hugging Face**:

```python
from transformers import pipeline

class HuggingFaceLLM:
    def __init__(self, model_name):    19 passed in 39.48s   ← All WER, Semantic, Hallucination, Latency tests
        self.pipe = pipeline("text generation", model=model_name)
    
    def generate(self, prompt):
        return self.pipe(prompt)[0]['generated_text']
```

### Batch Processing Optimization

```python
# Process multiple samples in parallel
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(
        evaluator.evaluate_sample,
        audio_paths
    ))
```

---

## 📚 References

- **Whisper**: [OpenAI Whisper Paper](https://arxiv.org/abs/2212.04356)
- **Sentence Transformers**: [SBERT Documentation](https://www.sbert.net/)
- **Ollama**: [Ollama Documentation](https://ollama.ai/docs)
- **Word Error Rate**: [jiwer Library](https://github.com/jitsi/jiwer)

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Add tests for new features
4. Submit a pull request

---

## 📝 License

This project is licensed under the MIT License.

---

## 👥 Authors

Senior AI Engineer & Software Architect

---

## 🙏 Acknowledgments

- OpenAI for Whisper
- Ollama team for local LLM runtime
- Sentence Transformers community
- jiwer contributors

---

## 📧 Support

For issues and questions:
- Open an issue on GitHub
- Check the Troubleshooting section
- Review the test cases for usage examples

---

## 🗺️ Roadmap

- [ ] Add support for multiple audio formats (MP3, FLAC, etc.)
- [ ] Implement real-time evaluation mode
- [ ] Add web dashboard for visualization
- [ ] Support for multi-language evaluation
- [ ] Integration with more LLM backends
- [ ] Automated dataset generation tools
- [ ] Performance benchmarking suite
- [ ] Docker containerization

---

**Built with ❤️ for Voice AI Evaluation**
