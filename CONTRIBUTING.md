# Contributing to Voice AI Evaluation Pipeline

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, etc.)
- Error messages or logs

### Suggesting Enhancements

We welcome feature suggestions! Please:
- Check if the feature already exists
- Describe the use case clearly
- Explain how it would benefit users
- Consider implementation complexity

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/Voice_AI.git
   cd Voice_AI
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the existing code style
   - Add tests for new functionality
   - Update documentation as needed
   - Ensure all tests pass

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: descriptive commit message"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request**
   - Provide a clear description
   - Link related issues
   - Explain what changed and why

## 💻 Development Setup

### Prerequisites

- Python 3.8+
- Git
- Ollama (for testing LLM integration)

### Setup Development Environment

```bash
# Clone your fork
git clone https://github.com/yourusername/Voice_AI.git
cd Voice_AI

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest pytest-cov black flake8

# Run tests
pytest tests/
```

## 📝 Code Style

### Python Guidelines

- Follow PEP 8 style guide
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and small
- Use type hints where appropriate

### Example

```python
def calculate_metric(
    reference: str,
    hypothesis: str,
    normalize: bool = True
) -> Dict[str, float]:
    """
    Calculate evaluation metric between reference and hypothesis.
    
    Args:
        reference: Ground truth text
        hypothesis: Generated text to evaluate
        normalize: Whether to normalize text before comparison
        
    Returns:
        Dictionary containing metric scores
    """
    # Implementation
    pass
```

### Formatting

We recommend using `black` for code formatting:

```bash
black .
```

### Linting

Run flake8 before committing:

```bash
flake8 --max-line-length=100 --ignore=E203,W503
```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_metrics.py

# Run specific test
pytest tests/test_metrics.py::test_wer_calculation
```

### Writing Tests

- Add tests for all new functionality
- Use descriptive test names
- Mock external dependencies (Whisper, Ollama)
- Test edge cases and error handling

Example test:

```python
def test_wer_metric():
    """Test WER calculation with sample data."""
    metric = WERMetric()
    result = metric.calculate(
        reference="hello world",
        hypothesis="hello world"
    )
    assert result['wer'] == 0.0
```

## 📚 Documentation

### When to Update Documentation

Update documentation when you:
- Add new features
- Change existing functionality
- Fix important bugs
- Improve performance
- Change configuration options

### Documentation Files

- **README.md**: Overview and quick start
- **QUICKSTART.md**: Step-by-step tutorial
- **UI_GUIDE.md**: Web interface documentation
- **ARCHITECTURE.md**: System design details
- **AUDIO_FEATURES_GUIDE.md**: Audio input documentation
- Docstrings: In-code documentation

## 🎯 Contribution Ideas

Looking for ways to contribute? Try:

### Beginner-Friendly
- Improve documentation
- Add more test cases
- Fix typos or formatting
- Improve error messages
- Add examples

### Intermediate
- Add new evaluation metrics
- Improve UI/UX
- Optimize performance
- Add data export formats
- Enhance logging

### Advanced
- Support for additional STT models
- Integration with other LLM providers
- Distributed evaluation
- Real-time streaming evaluation
- Advanced visualization features

## 📋 Commit Message Guidelines

Use clear, descriptive commit messages:

- `Add:` New feature or file
- `Fix:` Bug fix
- `Update:` Modify existing feature
- `Refactor:` Code restructuring
- `Docs:` Documentation changes
- `Test:` Add or update tests
- `Style:` Formatting changes

Examples:
```
Add: Real-time audio recording feature
Fix: WER calculation for empty transcriptions
Update: Streamlit UI with better error handling
Docs: Add audio features guide
Test: Add unit tests for hallucination metric
```

## 🔍 Code Review Process

All submissions require review. We look for:
- Code quality and style
- Test coverage
- Documentation updates
- Breaking changes (should be avoided)
- Performance implications

## ❓ Questions?

If you have questions:
- Check existing documentation
- Search closed issues
- Open a discussion issue
- Ask in pull request comments

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Voice AI Evaluation Pipeline! 🎉
