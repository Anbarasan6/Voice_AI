# Voice AI Evaluation Pipeline - Architecture Diagram

## System Flow Diagram

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                     VOICE AI EVALUATION PIPELINE                  ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

                              ┌─────────────┐
                              │  main.py    │
                              │  (Entry)    │
                              └──────┬──────┘
                                     │
                                     │ Loads Config
                                     ▼
                              ┌─────────────┐
                              │config.yaml  │
                              └─────────────┘
                                     │
                                     │ Initializes
                                     ▼
     ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
     ┃                  VoiceAIEvaluator                      ┃
     ┃              (evaluation/evaluator.py)                 ┃
     ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
                                     │
                    ┌────────────────┼────────────────┐
                    │                │                │
                    ▼                ▼                ▼
            ┌───────────┐    ┌───────────┐    ┌───────────┐
            │  PIPELINE │    │  METRICS  │    │  TRACKER  │
            └───────────┘    └───────────┘    └───────────┘


═══════════════════════════════════════════════════════════════════
                        STEP 1: AUDIO INPUT
═══════════════════════════════════════════════════════════════════

            ┌──────────────────────────────────────┐
            │        data/audio/sample.wav         │
            │         (User Audio File)            │
            └──────────────────┬───────────────────┘
                               │
                               │ Read
                               ▼
            ┌──────────────────────────────────────┐
            │   data/references.json               │
            │ {                                    │
            │   "sample.wav": {                    │
            │     "reference_transcription": "...", │
            │     "expected_answer": "..."         │
            │   }                                  │
            │ }                                    │
            └──────────────────┬───────────────────┘
                               │
                               │ Provides Reference
                               ▼


═══════════════════════════════════════════════════════════════════
                    STEP 2: SPEECH-TO-TEXT
═══════════════════════════════════════════════════════════════════

            ┌──────────────────────────────────────┐
            │   WhisperTranscriber                 │
            │   (pipeline/transcription.py)        │
            │                                      │
            │   • Model: base/small/medium         │
            │   • Temperature: 0 (deterministic)   │
            │   • Beam Size: 1                     │
            │   • Device: CPU/GPU                  │
            └──────────────────┬───────────────────┘
                               │
                               │ Transcribes
                               ▼
            ┌──────────────────────────────────────┐
            │   Transcription Result               │
            │   {                                  │
            │     "text": "what is AI",            │
            │     "latency": 0.6,                  │
            │     "language": "en"                 │
            │   }                                  │
            └──────────────────┬───────────────────┘
                               │
                               │ Record Latency
                               ▼
            ┌──────────────────────────────────────┐
            │   LatencyTracker                     │
            │   (pipeline/latency_tracker.py)      │
            │   speech_latency: 0.6s               │
            └──────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════
                     STEP 3: LLM INFERENCE
═══════════════════════════════════════════════════════════════════

            ┌──────────────────────────────────────┐
            │   OllamaLLM                          │
            │   (pipeline/llm_inference.py)        │
            │                                      │
            │   • Model: llama3                    │
            │   • Temperature: 0 (deterministic)   │
            │   • Seed: 42                         │
            │   • Server: localhost:11434          │
            └──────────────────┬───────────────────┘
                               │
                               │ Generates Response
                               ▼
            ┌──────────────────────────────────────┐
            │   LLM Response                       │
            │   {                                  │
            │     "response": "AI is...",          │
            │     "latency": 0.8,                  │
            │     "tokens": 45                     │
            │   }                                  │
            └──────────────────┬───────────────────┘
                               │
                               │ Record Latency
                               ▼
            ┌──────────────────────────────────────┐
            │   LatencyTracker                     │
            │   llm_latency: 0.8s                  │
            │   total_latency: 1.4s                │
            └──────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════
                   STEP 4: METRIC CALCULATION
═══════════════════════════════════════════════════════════════════

                    ┌────────────────┐
                    │ METRIC ENGINES │
                    └────────┬───────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼

┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│  WERMetric  │      │  Semantic   │      │Hallucination│
│   (wer.py)  │      │ Similarity  │      │   Metric    │
│             │      │  (semantic_ │      │(hallucination│
│ • jiwer lib │      │ similarity.py)│     │    .py)     │
│ • Text norm │      │             │      │             │
│ • Error     │      │ • Sentence  │      │ • Token     │
│   breakdown │      │   Transformers│     │   comparison│
└─────┬───────┘      │ • Cosine    │      │ • Stopword  │
      │              │   similarity │      │   filtering │
      │              └─────┬───────┘      └─────┬───────┘
      │                    │                    │
      │ Compares           │ Compares           │ Compares
      │ Reference vs       │ Expected vs        │ Expected vs
      │ Generated          │ Generated          │ Generated
      │ Transcription      │ Answer             │ Answer
      │                    │                    │
      ▼                    ▼                    ▼
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│   WER: 0.05 │      │  Sim: 0.92  │      │ Hall: 0.03  │
└─────────────┘      └─────────────┘      └─────────────┘


═══════════════════════════════════════════════════════════════════
                  STEP 5: RESULT AGGREGATION
═══════════════════════════════════════════════════════════════════

                    ┌────────────────┐
                    │ Combine All    │
                    │ Metrics        │
                    └────────┬───────┘
                             │
                             ▼
            ┌──────────────────────────────────────┐
            │   Evaluation Result                  │
            │   {                                  │
            │     "audio_file": "sample.wav",      │
            │     "transcription": {...},          │
            │     "llm_response": {...},           │
            │     "metrics": {                     │
            │       "wer": 0.05,                   │
            │       "semantic_similarity": 0.92,   │
            │       "hallucination_rate": 0.03,    │
            │       "speech_latency": 0.6,         │
            │       "llm_latency": 0.8,            │
            │       "total_latency": 1.4           │
            │     }                                │
            │   }                                  │
            └──────────────────┬───────────────────┘
                               │
                               │ For Multiple Samples
                               ▼
            ┌──────────────────────────────────────┐
            │   Calculate Summary                  │
            │   {                                  │
            │     "total_samples": 50,             │
            │     "average_metrics": {             │
            │       "wer": 0.08,                   │
            │       "semantic_similarity": 0.90,   │
            │       "hallucination_rate": 0.04,    │
            │       "total_latency": 1.32          │
            │     }                                │
            │   }                                  │
            └──────────────────┬───────────────────┘
                               │
                               ▼


═══════════════════════════════════════════════════════════════════
                    STEP 6: REPORT GENERATION
═══════════════════════════════════════════════════════════════════

            ┌──────────────────────────────────────┐
            │   ReportGenerator                    │
            │   (evaluation/report_generator.py)   │
            └──────────────────┬───────────────────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
        ▼                      ▼                      ▼
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│    JSON     │      │     CSV     │      │   CONSOLE   │
│   Reports   │      │   Export    │      │   Summary   │
│             │      │             │      │             │
│ • Individual│      │ • Flat      │      │ • Average   │
│ • Batch     │      │   format    │      │   metrics   │
│ • Summary   │      │ • Spreadsheet│     │ • Best/Worst│
│ • Timestamp │      │   compatible │      │   samples   │
└─────┬───────┘      └─────┬───────┘      └─────┬───────┘
      │                    │                    │
      ▼                    ▼                    ▼
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│ results/    │      │ results/    │      │ Terminal    │
│ batch_*.json│      │ report_*.csv│      │ Output      │
└─────────────┘      └─────────────┘      └─────────────┘


═══════════════════════════════════════════════════════════════════
                      MODULE DEPENDENCIES
═══════════════════════════════════════════════════════════════════

┌────────────────────────────────────────────────────────────────┐
│                          main.py                               │
│                      (Entry Point)                             │
└────────────┬───────────────────────────────────────────────────┘
             │
             ┢━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
             ║                                     ║
             ▼                                     ▼
┌────────────────────────┐            ┌────────────────────────┐
│  evaluation/           │            │  config/               │
│  ├── evaluator.py      │            │  └── config.yaml       │
│  └── report_generator.py│           └────────────────────────┘
└────────┬───────────────┘
         │
         ┢━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
         ║                                 ║
         ▼                                 ▼
┌──────────────────┐            ┌──────────────────┐
│  pipeline/       │            │  metrics/        │
│  ├── transcription.py│        │  ├── wer.py      │
│  ├── llm_inference.py│        │  ├── semantic_   │
│  └── latency_tracker.py│      │  │   similarity.py│
└──────────────────┘            │  └── hallucination.py│
                                └──────────────────┘


═══════════════════════════════════════════════════════════════════
                    EXTERNAL DEPENDENCIES
═══════════════════════════════════════════════════════════════════

┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  OpenAI Whisper │     │     Ollama      │     │    Libraries    │
│                 │     │                 │     │                 │
│ • Speech-to-Text│     │ • LLM Runtime   │     │ • jiwer        │
│ • Local Model   │     │ • Local Server  │     │ • sentence-    │
│ • GPU Support   │     │ • llama3        │     │   transformers │
│                 │     │ • Port 11434    │     │ • torch        │
└─────────────────┘     └─────────────────┘     │ • numpy        │
                                                 │ • scikit-learn │
                                                 └─────────────────┘


═══════════════════════════════════════════════════════════════════
                      DATA FLOW SUMMARY
═══════════════════════════════════════════════════════════════════

1. USER provides:
   • Audio files (WAV)
   • Reference transcriptions
   • Expected answers

2. SYSTEM processes:
   • Transcribes audio → Text
   • Sends text → LLM → Response
   • Compares outputs → Metrics
   • Aggregates results → Reports

3. USER receives:
   • JSON reports (detailed)
   • CSV exports (analysis)
   • Console summaries (quick view)
   • Metric insights (quality assessment)


═══════════════════════════════════════════════════════════════════
                    DETERMINISTIC GUARANTEES
═══════════════════════════════════════════════════════════════════

┌────────────────────────────────────────────────────────────────┐
│                     REPRODUCIBILITY                            │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  Random Seeds:                                                 │
│    • Python random: seed=42                                    │
│    • NumPy: seed=42                                           │
│    • PyTorch: seed=42                                         │
│                                                                │
│  Whisper Settings:                                            │
│    • temperature: 0.0                                         │
│    • beam_size: 1                                             │
│    • best_of: 1                                               │
│                                                                │
│  LLM Settings:                                                │
│    • temperature: 0.0                                         │
│    • seed: 42                                                 │
│    • top_p: 1.0                                               │
│                                                                │
│  Result: IDENTICAL outputs across multiple runs               │
│                                                                │
└────────────────────────────────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════
                         FILE SIZES
═══════════════════════════════════════════════════════════════════

Module                      Lines    Description
─────────────────────────────────────────────────────────────────
main.py                      280     Main orchestration
pipeline/transcription.py    140     Whisper integration
pipeline/llm_inference.py    130     Ollama integration
pipeline/latency_tracker.py   90     Performance tracking
metrics/wer.py               130     Word Error Rate
metrics/semantic_similarity   125     Semantic matching
metrics/hallucination.py     165     Hallucination detection
evaluation/evaluator.py      280     Evaluation engine
evaluation/report_generator  200     Report creation
tests/test_metrics.py        350     Unit tests
example_usage.py             170     Usage examples
─────────────────────────────────────────────────────────────────
TOTAL                      ~2,500+   Production-ready code


═══════════════════════════════════════════════════════════════════

This architecture provides:
  ✓ Clean separation of concerns
  ✓ Modular and extensible design
  ✓ Deterministic and reproducible results
  ✓ Comprehensive evaluation metrics
  ✓ Production-ready code quality

═══════════════════════════════════════════════════════════════════
```
