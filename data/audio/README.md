# Voice AI Evaluation Pipeline - Sample Audio Files

This directory should contain your audio files in WAV format.

## Directory Structure

```
audio/
  sample1.wav
  sample2.wav
  sample3.wav
  ...
```

## Audio File Requirements

- **Format**: WAV (recommended)
- **Sample Rate**: 16kHz or higher recommended
- **Channels**: Mono or Stereo
- **Encoding**: PCM

## Adding Audio Files

1. Place your audio files in this directory
2. Ensure filenames match those in `../references.json`
3. Each audio file should contain clear spoken questions or prompts

## Example Recording Command (ffmpeg)

To convert audio files to the recommended format:

```bash
ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav
```

## Generating Test Audio

For testing purposes, you can:

1. **Record your own audio** using a microphone
2. **Use text-to-speech** to generate audio from text
3. **Download sample datasets** from:
   - Common Voice (Mozilla)
   - LibriSpeech
   - Custom recordings

## Note

This repository does not include audio files due to size constraints.
Please add your own audio files before running the evaluation pipeline.

For quick testing, you can create a simple audio file with:
- Recording apps (Windows Voice Recorder, Audacity, etc.)
- Python libraries like `pyttsx3` for text-to-speech
- Online TTS services

Make sure the content of the audio matches the test scenarios you want to evaluate.
