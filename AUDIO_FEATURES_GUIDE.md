# Audio Features Guide

## 🎤 Voice AI Evaluation - Audio Features

The Voice AI Evaluation Pipeline now supports **two methods** for providing audio input:

### 1. 📤 Upload Audio File

Upload pre-recorded audio files in various formats:
- WAV (.wav)
- MP3 (.mp3)
- OGG (.ogg)
- FLAC (.flac)
- M4A (.m4a)

**How to use:**
1. Open the app: `streamlit run app.py`
2. Go to **📤 Single Evaluation** tab
3. Select **📤 Upload Audio File**
4. Click "Browse files" and select your audio
5. Enter reference transcription and expected response
6. Click **🚀 Evaluate**

### 2. 🎙️ Record Audio (Real-time)

Record audio directly from your microphone in real-time!

**First-time setup:**
```bash
# Windows
.\install_audio_recorder.bat

# Or using PowerShell
.\install_audio_recorder.ps1

# Or manually
pip install audio-recorder-streamlit
```

**How to use:**
1. Open the app: `streamlit run app.py`
2. Go to **📤 Single Evaluation** tab
3. Select **🎙️ Record Audio (Real-time)**
4. Click the 🎤 microphone icon to start recording
5. Speak your audio query
6. Click the microphone again to stop
7. The audio will be saved automatically
8. Enter reference transcription and expected response
9. Click **🚀 Evaluate**

### Browser Compatibility

For best real-time recording experience:
- ✅ **Chrome/Chromium** - Recommended
- ✅ **Microsoft Edge** - Recommended
- ⚠️ **Firefox** - May have issues
- ⚠️ **Safari** - Limited support

### Permissions

The recording feature requires microphone permissions:
1. Your browser will prompt for microphone access
2. Click "Allow" to enable recording
3. If you accidentally denied access, go to browser settings to enable it

### Troubleshooting

**Recording button not appearing?**
- Run the installation script: `.\install_audio_recorder.bat`
- Restart the Streamlit app
- Check terminal for error messages

**No sound recording?**
- Check microphone is connected and working
- Verify browser has microphone permissions
- Try a different browser (Chrome recommended)
- Check system audio settings

**Poor recording quality?**
- Use an external microphone for better quality
- Reduce background noise
- Speak clearly and at a moderate pace
- Keep distance of 6-12 inches from microphone

## Examples

### Example 1: Weather Query
```
Recording: "What is the weather like today?"
Reference: "What is the weather like today?"
Expected: "I don't have access to real-time weather data..."
```

### Example 2: Math Question
```
Recording: "What is 15 times 7?"
Reference: "What is 15 times 7?"
Expected: "15 times 7 equals 105."
```

### Example 3: General Knowledge
```
Recording: "Who invented the telephone?"
Reference: "Who invented the telephone?"
Expected: "Alexander Graham Bell is credited with inventing the telephone..."
```

## Tips for Best Results

1. **Clear Audio**: Record in a quiet environment
2. **Good Microphone**: Use a quality microphone if available
3. **Proper Distance**: Keep 6-12 inches from microphone
4. **Natural Speech**: Speak naturally, not too fast or slow
5. **Accurate References**: Provide exact transcription for best metrics

## Next Steps

- Try both upload and recording methods
- Compare results between different audio sources
- Use batch evaluation for multiple files
- Export results for analysis

For more information, see the **📚 Documentation** tab in the app!
