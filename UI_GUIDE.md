# Voice AI Evaluation Pipeline - Web UI

## 🚀 Quick Start

The Streamlit web interface is now running at:
**http://localhost:8501**

Open your web browser and navigate to the URL above to access the UI.

## 📋 Launch Options

### Option 1: PowerShell Script (Recommended)
```powershell
.\run_ui.ps1
```

### Option 2: Batch File
```cmd
run_ui.bat
```

### Option 3: Manual Launch
```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Start Streamlit
streamlit run app.py
```

## 🎯 Features

### 📤 Single Evaluation Tab
- Upload audio files (WAV, MP3, OGG, FLAC)
- Enter reference transcription and expected LLM response
- Get real-time evaluation with detailed metrics
- View transcription comparison
- See LLM response comparison
- WER breakdown (substitutions, deletions, insertions)

### 📁 Batch Evaluation Tab
- Run evaluation on all audio files in `data/audio/`
- Uses references from `data/references.json`
- View summary table of all results
- Automatic report generation

### 📊 Results Dashboard Tab
- Interactive charts and visualizations
- Metrics comparison across samples
- Latency breakdown (Speech vs LLM)
- Detailed results for each sample
- Export reports (JSON, CSV)

### 📚 Documentation Tab
- Complete usage guide
- Metrics explanation
- Best practices
- Troubleshooting tips

## ⚙️ Configuration

Use the **sidebar** to:
- Select Whisper model (tiny, base, small, medium, large)
- Change LLM model
- Set random seed for reproducibility
- Initialize/reload models

## 📊 Understanding Metrics

### Word Error Rate (WER)
- **Range:** 0.0 (perfect) to 1.0 (completely wrong)
- **Lower is better**
- Measures transcription accuracy

### Semantic Similarity
- **Range:** 0.0 to 1.0
- **Higher is better**
- Measures meaning similarity between expected and generated responses

### Hallucination Rate
- **Range:** 0.0 to 1.0
- **Lower is better**
- Percentage of unsupported information in LLM response

### Latency
- **Speech Latency:** Time for speech-to-text
- **LLM Latency:** Time for LLM response
- **Total Latency:** End-to-end processing time

## 🎨 UI Components

### Header
- Beautiful gradient title
- Configuration in sidebar
- Model initialization button

### Tabs
- Clean tab navigation
- Organized content
- Intuitive layout

### Metrics Cards
- Large, readable metrics
- Color-coded indicators
- Helpful tooltips

### Charts
- Interactive Plotly visualizations
- Hover for details
- Zoom and pan support

### Expanders
- Detailed results on demand
- Clean, organized presentation
- Easy to compare reference vs generated

## 💡 Tips

1. **Initialize Models First:** Click "🔧 Initialize Models" in the sidebar before evaluation
2. **Upload Quality Audio:** Use 16kHz+ sampling rate for best results
3. **Provide Accurate References:** Quality of references affects metric reliability
4. **Save Reports:** Download JSON/CSV for tracking and analysis
5. **Monitor Latency:** Identify bottlenecks in your pipeline

## 🛠️ Troubleshooting

### "Models not initialized"
- Click "🔧 Initialize Models" in the sidebar
- Make sure Ollama is running: `ollama serve`
- Check if model exists: `ollama list`

### "Cannot connect to Ollama"
- Start Ollama service: `ollama serve`
- Verify URL in config: `http://localhost:11434`
- Pull model if needed: `ollama pull llama3`

### Slow evaluation
- Use smaller Whisper model (tiny/base)
- Check hardware resources
- Reduce audio file length

### Port already in use
- Another Streamlit instance is running
- Stop it: `Get-Process streamlit | Stop-Process`
- Or use different port: `streamlit run app.py --server.port 8502`

## 📂 File Structure
```
Voice_AI/
├── app.py                 # Streamlit UI application
├── run_ui.ps1            # PowerShell launcher
├── run_ui.bat            # Batch launcher
├── config/
│   └── config.yaml       # Configuration
├── data/
│   ├── audio/           # Audio files
│   └── references.json  # Reference data
├── pipeline/            # Core components
├── metrics/             # Evaluation metrics
└── results/             # Generated reports
```

## 🎓 Workflow Example

1. **Start the UI:**
   ```powershell
   .\run_ui.ps1
   ```

2. **Initialize Models:**
   - Click "🔧 Initialize Models" in sidebar
   - Wait for models to load

3. **Single Evaluation:**
   - Go to "📤 Single Evaluation" tab
   - Upload audio file
   - Enter reference text and expected response
   - Click "🚀 Evaluate"
   - View results

4. **Batch Evaluation:**
   - Prepare audio files in `data/audio/`
   - Create `data/references.json`
   - Go to "📁 Batch Evaluation" tab
   - Click "🔄 Run Batch Evaluation"
   - View summary and results

5. **Analyze Results:**
   - Go to "📊 Results Dashboard" tab
   - View charts and detailed results
   - Download reports

## 🌟 Features Highlights

- **Real-time Progress:** See evaluation progress with progress bars
- **Interactive Visualizations:** Zoom, pan, and hover on charts
- **Audio Playback:** Listen to uploaded audio directly in browser
- **Expandable Details:** Clean UI with expandable sections
- **Color-Coded Metrics:** Easy to spot good/bad performance
- **Export Options:** JSON and CSV formats
- **Responsive Design:** Works on different screen sizes
- **Clear Documentation:** Built-in help and tooltips

## 🔥 Hot Tips

- Press **R** to reload the app
- Use **Settings** (top-right) for theme and layout options
- **Ctrl+C** in terminal to stop the server
- Check browser console for detailed logs
- Use "Clear Results" button to reset dashboard

---

**Enjoy evaluating your Voice AI system with this beautiful, interactive UI! 🎤✨**
