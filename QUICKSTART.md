# Quick Start Guide - Voice AI Evaluation Pipeline

## Prerequisites Checklist

Before running the evaluation:

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Ollama installed and running
- [ ] Llama3 model downloaded (`ollama pull llama3`)
- [ ] Audio files placed in `data/audio/`
- [ ] References file created (`data/references.json`)

## Step-by-Step Setup

### 1. Install Python Dependencies

```bash
# Activate virtual environment
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 2. Setup Ollama

```bash
# Download Ollama from https://ollama.ai

# Install llama3 model
ollama pull llama3

# Start Ollama server (in a separate terminal)
ollama serve
```

### 3. Prepare Dataset

**Create audio files:**
- Record questions or prompts as WAV files
- Place in `data/audio/` directory
- Name them clearly (e.g., `question_ai.wav`)

**Create references.json:**

```json
{
  "question_ai.wav": {
    "reference_transcription": "What is artificial intelligence",
    "expected_answer": "Artificial intelligence is..."
  }
}
```

### 4. Run Evaluation

```bash
python main.py
```

### 5. View Results

Check the `results/` directory for:
- JSON reports
- CSV export
- Summary statistics

## Quick Test

Want to test without audio files? Run the example script:

```bash
python example_usage.py
```

This demonstrates:
- Individual metric calculations
- Report generation
- Programmatic API usage

## Troubleshooting Quick Fixes

**Ollama not connecting?**
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# If not, start it:
ollama serve
```

**Out of memory?**
```yaml
# Edit config/config.yaml
models:
  whisper:
    model_name: "tiny"  # Use smaller model
```

**Import errors?**
```bash
pip install -r requirements.txt --upgrade
```

## Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Explore [example_usage.py](example_usage.py) for API examples
3. Check [tests/test_metrics.py](tests/test_metrics.py) for test cases
4. Customize [config/config.yaml](config/config.yaml) for your needs

## Configuration Tips

**For faster processing:**
- Use GPU: `device: "cuda"`
- Use smaller Whisper: `model_name: "tiny"`
- Reduce tokens: `max_tokens: 256`

**For better accuracy:**
- Use larger Whisper: `model_name: "medium"`
- Increase tokens: `max_tokens: 1024`
- Adjust system prompt

## Common Use Cases

**1. Transcription Accuracy Testing**
Focus on WER metrics to evaluate speech recognition.

**2. Response Quality Testing**
Focus on semantic similarity and hallucination metrics.

**3. Performance Benchmarking**
Focus on latency metrics across different models.

**4. Production Validation**
Run full evaluation on representative sample set.

## Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific metric tests
pytest tests/test_metrics.py::TestWERMetric -v

# Run with coverage
pytest tests/ --cov=. --cov-report=html
```

## Getting Help

- Check logs: `evaluation.log`
- Review error messages in console
- Examine test cases for usage patterns
- Consult full README for detailed explanations

---

**Ready to start?**

```bash
python main.py
```

Good luck with your Voice AI evaluation! 🚀
