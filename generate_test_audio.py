"""
Generate Test Audio Files

This script creates sample WAV audio files from text using text-to-speech.
Run this if you don't have audio files yet and want to test the pipeline.

Requirements: pyttsx3 (pip install pyttsx3)
"""

import sys
import json
from pathlib import Path

def check_tts_available():
    """Check if text-to-speech is available."""
    try:
        import pyttsx3
        return True, pyttsx3
    except ImportError:
        return False, None

def generate_audio_files():
    """Generate test audio files from references.json."""
    
    # Check TTS availability
    available, pyttsx3 = check_tts_available()
    
    if not available:
        print("\n" + "="*60)
        print("ERROR: pyttsx3 not installed")
        print("="*60)
        print("\nTo generate test audio files, install pyttsx3:")
        print("  pip install pyttsx3")
        print("\nAlternatively:")
        print("  1. Record your own audio files")
        print("  2. Use online TTS services")
        print("  3. Download sample audio datasets")
        print()
        return False
    
    # Load references
    references_file = Path("data/references.json")
    if not references_file.exists():
        print(f"ERROR: {references_file} not found!")
        return False
    
    with open(references_file, 'r', encoding='utf-8') as f:
        references = json.load(f)
    
    # Initialize TTS engine
    print("\n" + "="*60)
    print("Generating Test Audio Files")
    print("="*60)
    print(f"\nFound {len(references)} samples to generate\n")
    
    engine = pyttsx3.init()
    
    # Set slower speaking rate for better clarity
    engine.setProperty('rate', 150)
    
    # Create audio directory
    audio_dir = Path("data/audio")
    audio_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate audio files
    success_count = 0
    for filename, data in references.items():
        transcription = data.get("reference_transcription", "")
        if not transcription:
            print(f"  [SKIP] {filename} - no transcription found")
            continue
        
        output_path = audio_dir / filename
        
        try:
            print(f"  [GEN]  {filename}")
            print(f"         Text: {transcription[:60]}...")
            
            engine.save_to_file(transcription, str(output_path))
            engine.runAndWait()
            
            if output_path.exists():
                size_kb = output_path.stat().st_size / 1024
                print(f"         ✓ Created ({size_kb:.1f} KB)")
                success_count += 1
            else:
                print(f"         ✗ Failed to create file")
            
        except Exception as e:
            print(f"         ✗ Error: {e}")
        
        print()
    
    # Summary
    print("="*60)
    print(f"Generated {success_count}/{len(references)} audio files")
    print("="*60)
    print()
    
    if success_count > 0:
        print("✓ Audio files created successfully!")
        print("\nYou can now run the evaluation:")
        print("  python main.py")
        print("  or")
        print("  .\\run.ps1")
    else:
        print("✗ No audio files were generated.")
    
    print()
    return success_count > 0


def main():
    """Main entry point."""
    print("\n" + "="*60)
    print("Voice AI Test Audio Generator")
    print("="*60)
    
    # Check if audio files already exist
    audio_dir = Path("data/audio")
    if audio_dir.exists():
        wav_files = list(audio_dir.glob("*.wav"))
        if wav_files:
            print(f"\nFound {len(wav_files)} existing audio files:")
            for f in wav_files:
                print(f"  - {f.name}")
            
            response = input("\nRegenerate audio files? (y/N): ").strip().lower()
            if response != 'y':
                print("\nCancelled. Keeping existing files.")
                return 0
    
    # Generate audio files
    success = generate_audio_files()
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
