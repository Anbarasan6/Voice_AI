"""
Voice AI Evaluation Pipeline - Streamlit UI

A modern web interface for evaluating voice AI systems with real-time metrics,
interactive visualizations, and comprehensive reporting.
"""

import streamlit as st
import sys
import json
import time
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import io
import wave
import numpy as np

# Try to import audio recorder
try:
    from audio_recorder_streamlit import audio_recorder
    AUDIO_RECORDER_AVAILABLE = True
except ImportError:
    AUDIO_RECORDER_AVAILABLE = False
    print("Warning: audio-recorder-streamlit not available. Recording feature disabled.")

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from pipeline.transcription import WhisperTranscriber
from pipeline.llm_inference import OllamaLLM
from metrics.wer import WERMetric
from metrics.semantic_similarity import SemanticSimilarityMetric
from metrics.hallucination import HallucinationMetric
from evaluation.evaluator import VoiceAIEvaluator
from evaluation.report_generator import ReportGenerator

# Page configuration
st.set_page_config(
    page_title="Voice AI Evaluation Pipeline",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #667eea;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 0.25rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        border-radius: 0.25rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 0.25rem;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'evaluator' not in st.session_state:
    st.session_state.evaluator = None
if 'results' not in st.session_state:
    st.session_state.results = []
if 'config' not in st.session_state:
    st.session_state.config = None


def load_config():
    """Load configuration from config.yaml."""
    import yaml
    config_path = Path("config/config.yaml")
    if config_path.exists():
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    return None


def initialize_evaluator(config):
    """Initialize the Voice AI Evaluator."""
    if st.session_state.evaluator is None:
        with st.spinner("🔧 Initializing AI models... This may take a minute..."):
            try:
                evaluator = VoiceAIEvaluator(
                    whisper_model=config["models"]["whisper"]["model_name"],
                    llm_model=config["models"]["llm"]["model_name"],
                    llm_base_url=config["models"]["llm"]["base_url"],
                    seed=config["evaluation"]["seed"]
                )
                st.session_state.evaluator = evaluator
                st.success("✅ Models loaded successfully!")
                return evaluator
            except Exception as e:
                st.error(f"❌ Failed to initialize evaluator: {str(e)}")
                return None
    return st.session_state.evaluator


def create_latency_chart(results):
    """Create latency breakdown visualization."""
    if not results:
        return None
        
    files = [r['audio_file'] for r in results]
    speech_latency = [r['metrics']['speech_latency'] for r in results]
    llm_latency = [r['metrics']['llm_latency'] for r in results]
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Speech-to-Text',
        x=files,
        y=speech_latency,
        marker_color='#10b981'
    ))
    
    fig.add_trace(go.Bar(
        name='LLM Inference',
        x=files,
        y=llm_latency,
        marker_color='#8b5cf6'
    ))
    
    fig.update_layout(
        title="Latency Breakdown",
        xaxis_title="Audio File",
        yaxis_title="Time (seconds)",
        barmode='stack',
        height=400
    )
    
    return fig


def create_metrics_chart(results):
    """Create interactive metrics visualization."""
    if not results:
        return None
    
    # Prepare data
    files = [r['audio_file'] for r in results]
    wer = [r['metrics']['wer'] for r in results]
    similarity = [r['metrics']['semantic_similarity'] for r in results]
    hallucination = [r['metrics']['hallucination_rate'] for r in results]
    
    # Create subplots
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='WER (lower is better)',
        x=files,
        y=wer,
        marker_color='#ef4444'
    ))
    
    fig.add_trace(go.Bar(
        name='Semantic Similarity',
        x=files,
        y=similarity,
        marker_color='#3b82f6'
    ))
    
    fig.add_trace(go.Bar(
        name='Hallucination Rate',
        x=files,
        y=hallucination,
        marker_color='#f59e0b'
    ))
    
    fig.update_layout(
        title="Evaluation Metrics Comparison",
        xaxis_title="Audio Files",
        yaxis_title="Score",
        barmode='group',
        height=400,
        hovermode='x unified'
    )
    
    return fig


def create_latency_chart(results):
    """Create latency breakdown chart."""
    if not results:
        return None
    
    files = [r['audio_file'] for r in results]
    speech_latency = [r['metrics']['speech_latency'] for r in results]
    llm_latency = [r['metrics']['llm_latency'] for r in results]
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Speech Recognition',
        x=files,
        y=speech_latency,
        marker_color='#10b981'
    ))
    
    fig.add_trace(go.Bar(
        name='LLM Inference',
        x=files,
        y=llm_latency,
        marker_color='#8b5cf6'
    ))
    
    fig.update_layout(
        title="Latency Breakdown (seconds)",
        xaxis_title="Audio Files",
        yaxis_title="Time (s)",
        barmode='stack',
        height=400,
        hovermode='x unified'
    )
    
    return fig


def save_recorded_audio(audio_bytes, filename="recorded_audio.wav"):
    """Save recorded audio bytes to file."""
    audio_path = Path("temp") / filename
    audio_path.parent.mkdir(exist_ok=True)
    
    with open(audio_path, 'wb') as f:
        f.write(audio_bytes)
    
    return audio_path


def evaluate_audio(audio_file, reference_text, expected_response, evaluator, config):
    """Evaluate a single audio file."""
    # Save uploaded file temporarily
    audio_path = Path("temp") / audio_file.name
    audio_path.parent.mkdir(exist_ok=True)
    
    with open(audio_path, 'wb') as f:
        f.write(audio_file.getbuffer())
    
    try:
        # Create reference data
        references = {
            audio_file.name: {
                "reference_transcription": reference_text,
                "expected_response": expected_response
            }
        }
        
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Transcription
        status_text.text("🎤 Transcribing audio...")
        progress_bar.progress(20)
        result = {
            'audio_file': audio_file.name,
            'audio_path': str(audio_path)
        }
        
        transcription = evaluator.transcriber.transcribe(str(audio_path))
        result['transcription'] = {
            'reference': reference_text,
            'generated': transcription['text'],
            'language': transcription.get('language', 'en')
        }
        progress_bar.progress(40)
        
        # LLM inference
        status_text.text("🤖 Generating LLM response...")
        question = transcription['text']
        llm_start = time.time()
        system_prompt = config['evaluation'].get('system_prompt')
        max_tokens = config['models']['llm'].get('max_tokens', 512)
        llm_response = evaluator.llm.generate(question, system_prompt=system_prompt, max_tokens=max_tokens)
        llm_latency = time.time() - llm_start
        
        result['llm_response'] = {
            'expected': expected_response,
            'generated': llm_response['response'],
            'tokens': llm_response.get('tokens', 0)
        }
        progress_bar.progress(60)
        
        # Calculate metrics
        status_text.text("📊 Calculating metrics...")
        
        # WER
        wer_result = evaluator.wer_metric.calculate(
            reference_text,
            transcription['text']
        )
        
        # Semantic Similarity
        semantic_result = evaluator.semantic_metric.calculate(
            expected_response,
            llm_response['response']
        )
        
        # Hallucination Detection
        hallucination_result = evaluator.hallucination_metric.calculate(
            question,
            expected_response,
            llm_response['response']
        )
        
        result['metrics'] = {
            'wer': wer_result['wer'],
            'wer_details': wer_result,
            'semantic_similarity': semantic_result['similarity'],
            'semantic_details': semantic_result,
            'hallucination_rate': hallucination_result['hallucination_rate'],
            'hallucination_details': hallucination_result,
            'speech_latency': transcription.get('inference_time', 0),
            'llm_latency': llm_latency,
            'total_latency': transcription.get('inference_time', 0) + llm_latency
        }
        
        progress_bar.progress(100)
        status_text.text("✅ Evaluation completed!")
        time.sleep(0.5)
        progress_bar.empty()
        status_text.empty()
        
        return result
        
    except Exception as e:
        st.error(f"❌ Error during evaluation: {str(e)}")
        return None
    finally:
        # Cleanup
        if audio_path.exists():
            audio_path.unlink()


def main():
    """Main Streamlit application."""
    
    # Header
    st.markdown('<h1 class="main-header">🎤 Voice AI Evaluation Pipeline</h1>', unsafe_allow_html=True)
    
    # Load configuration
    if st.session_state.config is None:
        st.session_state.config = load_config()
    
    config = st.session_state.config
    
    if config is None:
        st.error("❌ Configuration file not found. Please ensure config/config.yaml exists.")
        return
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Model settings
        st.subheader("🤖 Models")
        whisper_model = st.selectbox(
            "Whisper Model",
            ["tiny", "base", "small", "medium", "large"],
            index=1
        )
        config['models']['whisper']['model_name'] = whisper_model
        
        llm_model = st.text_input("LLM Model", value=config['models']['llm']['model_name'])
        config['models']['llm']['model_name'] = llm_model
        
        # Evaluation settings
        st.subheader("🎯 Evaluation")
        seed = st.number_input("Random Seed", value=config['evaluation']['seed'], min_value=0)
        config['evaluation']['seed'] = seed
        
        # Initialize evaluator button
        if st.button("🔧 Initialize Models", type="primary", use_container_width=True):
            st.session_state.evaluator = None
            initialize_evaluator(config)
        
        st.divider()
        
        # Info
        st.subheader("ℹ️ About")
        st.info("""
        **Voice AI Evaluation Pipeline**
        
        Evaluate voice AI systems with:
        - 🎤 Speech-to-text (Whisper)
        - 🤖 LLM inference (Ollama)
        - 📊 Multiple metrics
        - 📈 Interactive visualizations
        - 🎙️ Real-time audio recording
        """)
    
    # Main content - Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📤 Single Evaluation", "📁 Batch Evaluation", "📊 Results Dashboard", "📚 Documentation"])
    
    # Tab 1: Single Evaluation
    with tab1:
        st.header("Single Audio File Evaluation")
        
        # Audio input method selection
        st.subheader("🎤 Choose Input Method")
        input_method = st.radio(
            "Select how to provide audio:",
            ["📤 Upload Audio File", "🎙️ Record Audio (Real-time)"],
            horizontal=True,
            key="input_method"
        )
        
        st.divider()
        
        audio_file = None
        audio_bytes = None
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            if input_method == "📤 Upload Audio File":
                st.subheader("📤 Upload Audio")
                audio_file = st.file_uploader(
                    "Upload Audio File",
                    type=['wav', 'mp3', 'ogg', 'flac', 'm4a'],
                    help="Upload an audio file to evaluate"
                )
                
                if audio_file:
                    st.audio(audio_file, format='audio/wav')
                    st.success(f"✅ Loaded: {audio_file.name}")
            
            else:  # Recording mode
                st.subheader("🎙️ Record Audio")
                
                if not AUDIO_RECORDER_AVAILABLE:
                    st.error("❌ Audio recorder not available. Install with: `pip install audio-recorder-streamlit`")
                else:
                    st.info("🎤 Click the microphone to start/stop recording")
                    
                    audio_bytes = audio_recorder(
                        text="",
                        recording_color="#e74c3c",
                        neutral_color="#3498db",
                        icon_name="microphone",
                        icon_size="3x",
                        key="audio_recorder"
                    )
                    
                    if audio_bytes:
                        st.audio(audio_bytes, format='audio/wav')
                        st.success("✅ Audio recorded successfully!")
                        
                        # Save to session state
                        if 'recorded_audio' not in st.session_state or st.session_state.recorded_audio != audio_bytes:
                            st.session_state.recorded_audio = audio_bytes
                            # Create a file-like object for the recorded audio
                            audio_path = save_recorded_audio(audio_bytes, f"recorded_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav")
                            
                            # Create a file-like object to pass to evaluation
                            class AudioFileWrapper:
                                def __init__(self, path, bytes_data):
                                    self.name = path.name
                                    self._bytes = bytes_data
                                
                                def getbuffer(self):
                                    return self._bytes
                            
                            audio_file = AudioFileWrapper(audio_path, audio_bytes)
        
        with col2:
            st.subheader("📝 Reference Data")
            reference_text = st.text_area(
                "Reference Transcription",
                placeholder="Enter the expected transcription...",
                height=100,
                help="The ground truth text that should be transcribed from the audio"
            )
            
            expected_response = st.text_area(
                "Expected LLM Response",
                placeholder="Enter the expected response...",
                height=100,
                help="The expected response that the LLM should generate"
            )
        
        # Quick Reference Examples
        with st.expander("💡 Quick Examples", expanded=False):
            st.markdown("""
            **Example 1: Weather Query**
            - *Reference Transcription*: "What is the weather like today?"
            - *Expected Response*: "I don't have access to real-time weather data..."
            
            **Example 2: Math Question**
            - *Reference Transcription*: "What is 15 times 7?"
            - *Expected Response*: "15 times 7 equals 105."
            
            **Example 3: General Knowledge**
            - *Reference Transcription*: "Who was the first president of the United States?"
            - *Expected Response*: "George Washington was the first president of the United States."
            """)
        
        st.divider()
        
        # Evaluation button
        has_audio = audio_file is not None or audio_bytes is not None
        
        if st.button("🚀 Evaluate", type="primary", use_container_width=True, disabled=not has_audio):
            if not reference_text or not expected_response:
                st.warning("⚠️ Please provide both reference transcription and expected response.")
            else:
                evaluator = initialize_evaluator(config)
                if evaluator:
                    result = evaluate_audio(audio_file, reference_text, expected_response, evaluator, config)
                    if result:
                        st.session_state.results.append(result)
                        
                        # Display results
                        st.success("✅ Evaluation completed!")
                        
                        # Metrics cards
                        st.subheader("📊 Metrics")
                        col1, col2, col3, col4 = st.columns(4)
                        
                        with col1:
                            st.metric("WER", f"{result['metrics']['wer']:.4f}", 
                                     help="Word Error Rate (lower is better)")
                        with col2:
                            st.metric("Similarity", f"{result['metrics']['semantic_similarity']:.4f}",
                                     help="Semantic similarity score")
                        with col3:
                            st.metric("Hallucination", f"{result['metrics']['hallucination_rate']:.2%}",
                                     help="Hallucination rate")
                        with col4:
                            st.metric("Total Latency", f"{result['metrics']['total_latency']:.2f}s",
                                     help="Total processing time")
                        
                        # Detailed results
                        with st.expander("🔍 Detailed Results", expanded=True):
                            col1, col2 = st.columns(2)
                            
                            with col1:
                                st.markdown("**🎤 Transcription**")
                                st.info(f"**Reference:** {result['transcription']['reference']}")
                                st.success(f"**Generated:** {result['transcription']['generated']}")
                            
                            with col2:
                                st.markdown("**⏱️ Latency Breakdown**")
                                st.metric("Speech Recognition", f"{result['metrics']['speech_latency']:.2f}s")
                                st.metric("LLM Inference", f"{result['metrics']['llm_latency']:.2f}s")
                            
                            st.markdown("**🤖 LLM Response**")
                            col1, col2 = st.columns(2)
                            with col1:
                                st.markdown("*Expected:*")
                                st.text_area("", result['llm_response']['expected'], height=200, key="exp1", disabled=True)
                            with col2:
                                st.markdown("*Generated:*")
                                st.text_area("", result['llm_response']['generated'], height=200, key="gen1", disabled=True)
                            
                            # WER Details
                            st.markdown("**📝 WER Details**")
                            wer_details = result['metrics']['wer_details']
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.metric("Substitutions", wer_details['substitutions'])
                            with col2:
                                st.metric("Deletions", wer_details['deletions'])
                            with col3:
                                st.metric("Insertions", wer_details['insertions'])
    
    # Tab 2: Batch Evaluation
    with tab2:
        st.header("Batch Evaluation")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
            Upload multiple audio files and run batch evaluation using the references from `data/references.json`.
            """)
        
        with col2:
            if st.button("🔄 Run Batch Evaluation", type="primary", use_container_width=True):
                evaluator = initialize_evaluator(config)
                if evaluator:
                    # Load references
                    references_path = Path("data/references.json")
                    if not references_path.exists():
                        st.error("❌ references.json not found in data/ directory")
                    else:
                        with open(references_path, 'r', encoding='utf-8') as f:
                            references = json.load(f)
                        
                        st.info(f"📁 Found {len(references)} reference samples")
                        
                        # Run evaluation
                        with st.spinner("🔄 Running batch evaluation..."):
                            results = evaluator.evaluate_dataset("data/audio", references)
                            
                            if results:
                                st.session_state.results = results
                                st.success(f"✅ Evaluated {len(results)} samples successfully!")
                                
                                # Generate report
                                report_gen = ReportGenerator(config)
                                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                                dataset_name = config['evaluation']['dataset_name']
                                
                                batch_report = report_gen.generate_batch_report(
                                    results,
                                    dataset_name,
                                    timestamp
                                )
                                
                                # Display summary
                                st.subheader("📊 Batch Summary")
                                summary = batch_report['summary']
                                
                                col1, col2, col3, col4 = st.columns(4)
                                with col1:
                                    st.metric("Total Samples", summary['total_samples'])
                                with col2:
                                    st.metric("Avg WER", f"{summary['average_metrics']['wer']:.4f}")
                                with col3:
                                    st.metric("Avg Similarity", f"{summary['average_metrics']['semantic_similarity']:.4f}")
                                with col4:
                                    st.metric("Avg Hallucination", f"{summary['average_metrics']['hallucination_rate']:.2%}")
                            else:
                                st.error("❌ No results generated. Check if audio files exist.")
        
        # Display existing results if any
        if st.session_state.results:
            st.divider()
            st.subheader("📁 Current Results")
            
            # Create summary table
            summary_data = []
            for r in st.session_state.results:
                summary_data.append({
                    'File': r['audio_file'],
                    'WER': f"{r['metrics']['wer']:.4f}",
                    'Similarity': f"{r['metrics']['semantic_similarity']:.4f}",
                    'Hallucination': f"{r['metrics']['hallucination_rate']:.2%}",
                    'Latency (s)': f"{r['metrics']['total_latency']:.2f}"
                })
            
            df = pd.DataFrame(summary_data)
            st.dataframe(df, use_container_width=True)
    
    # Tab 3: Results Dashboard
    with tab3:
        st.header("Results Dashboard")
        
        if not st.session_state.results:
            st.info("📊 No results yet. Run an evaluation first!")
        else:
            results = st.session_state.results
            
            # Summary metrics
            st.subheader("📈 Overall Performance")
            col1, col2, col3, col4 = st.columns(4)
            
            avg_wer = sum(r['metrics']['wer'] for r in results) / len(results)
            avg_similarity = sum(r['metrics']['semantic_similarity'] for r in results) / len(results)
            avg_hallucination = sum(r['metrics']['hallucination_rate'] for r in results) / len(results)
            avg_latency = sum(r['metrics']['total_latency'] for r in results) / len(results)
            
            with col1:
                st.metric("Average WER", f"{avg_wer:.4f}")
            with col2:
                st.metric("Average Similarity", f"{avg_similarity:.4f}")
            with col3:
                st.metric("Average Hallucination", f"{avg_hallucination:.2%}")
            with col4:
                st.metric("Average Latency", f"{avg_latency:.2f}s")
            
            # Charts
            col1, col2 = st.columns(2)
            
            with col1:
                metrics_chart = create_metrics_chart(results)
                if metrics_chart:
                    st.plotly_chart(metrics_chart, use_container_width=True)
            
            with col2:
                latency_chart = create_latency_chart(results)
                if latency_chart:
                    st.plotly_chart(latency_chart, use_container_width=True)
            
            # Detailed results table
            st.subheader("📋 Detailed Results")
            
            for idx, result in enumerate(results):
                with st.expander(f"📄 {result['audio_file']}", expanded=False):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**🎤 Transcription**")
                        st.info(f"**Ref:** {result['transcription']['reference']}")
                        st.success(f"**Gen:** {result['transcription']['generated']}")
                        
                        st.markdown("**📊 Metrics**")
                        metrics_df = pd.DataFrame({
                            'Metric': ['WER', 'Similarity', 'Hallucination', 'Latency'],
                            'Value': [
                                f"{result['metrics']['wer']:.4f}",
                                f"{result['metrics']['semantic_similarity']:.4f}",
                                f"{result['metrics']['hallucination_rate']:.2%}",
                                f"{result['metrics']['total_latency']:.2f}s"
                            ]
                        })
                        st.dataframe(metrics_df, hide_index=True, use_container_width=True)
                    
                    with col2:
                        st.markdown("**🤖 LLM Response**")
                        st.text_area("Expected", result['llm_response']['expected'], height=150, key=f"exp_{idx}", disabled=True)
                        st.text_area("Generated", result['llm_response']['generated'][:500] + "...", height=150, key=f"gen_{idx}", disabled=True)
            
            # Download reports
            st.divider()
            st.subheader("💾 Export Reports")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                # JSON report
                json_data = json.dumps(results, indent=2)
                st.download_button(
                    label="📥 Download JSON Report",
                    data=json_data,
                    file_name=f"evaluation_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json",
                    use_container_width=True
                )
            
            with col2:
                # CSV report
                csv_data = []
                for r in results:
                    csv_data.append({
                        'audio_file': r['audio_file'],
                        'wer': r['metrics']['wer'],
                        'semantic_similarity': r['metrics']['semantic_similarity'],
                        'hallucination_rate': r['metrics']['hallucination_rate'],
                        'speech_latency': r['metrics']['speech_latency'],
                        'llm_latency': r['metrics']['llm_latency'],
                        'total_latency': r['metrics']['total_latency']
                    })
                df = pd.DataFrame(csv_data)
                csv = df.to_csv(index=False)
                
                st.download_button(
                    label="📥 Download CSV Report",
                    data=csv,
                    file_name=f"evaluation_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
            
            with col3:
                if st.button("🗑️ Clear Results", use_container_width=True):
                    st.session_state.results = []
                    st.rerun()
    
    # Tab 4: Documentation
    with tab4:
        st.header("📚 Documentation")
        
        st.markdown("""
        ## 🎯 Overview
        
        The Voice AI Evaluation Pipeline provides comprehensive evaluation of voice AI systems including:
        - Speech-to-text accuracy (Word Error Rate)
        - Semantic similarity between expected and generated responses
        - Hallucination detection in LLM outputs
        - Latency measurements for all components
        
        ## 🚀 Getting Started
        
        ### 1. Single Evaluation
        
        #### Option A: Upload Audio File
        1. Click on the **📤 Single Evaluation** tab
        2. Select **📤 Upload Audio File**
        3. Upload an audio file (.wav, .mp3, .ogg, .flac, .m4a)
        4. Enter the reference transcription and expected LLM response
        5. Click **🚀 Evaluate**
        6. View detailed metrics and results
        
        #### Option B: Record Audio (Real-time)
        1. Click on the **📤 Single Evaluation** tab
        2. Select **🎙️ Record Audio (Real-time)**
        3. Click the microphone icon to start recording
        4. Speak your query
        5. Click the microphone again to stop recording
        6. Enter the reference transcription and expected LLM response
        7. Click **🚀 Evaluate**
        8. View detailed metrics and results
        
        ### 2. Batch Evaluation
        1. Prepare your audio files in `data/audio/` directory
        2. Create reference data in `data/references.json`
        3. Click on the **📁 Batch Evaluation** tab
        4. Click **🔄 Run Batch Evaluation**
        5. View aggregated results and download reports
        
        ## 📊 Metrics Explained
        
        ### Word Error Rate (WER)
        - Measures transcription accuracy
        - Range: 0 (perfect) to 1 (completely wrong)
        - Formula: `(S + D + I) / N` where S=substitutions, D=deletions, I=insertions, N=total words
        
        ### Semantic Similarity
        - Measures meaning similarity between expected and generated responses
        - Range: 0 (completely different) to 1 (identical meaning)
        - Uses sentence embeddings and cosine similarity
        
        ### Hallucination Rate
        - Detects unsupported information in LLM responses
        - Range: 0 (no hallucination) to 1 (completely hallucinated)
        - Compares generated tokens against context + expected response
        
        ### Latency
        - **Speech Latency**: Time for Whisper to transcribe audio
        - **LLM Latency**: Time for LLM to generate response
        - **Total Latency**: End-to-end processing time
        
        ## ⚙️ Configuration
        
        Use the sidebar to configure:
        - **Whisper Model**: Choose from tiny, base, small, medium, large
        - **LLM Model**: Specify Ollama model (default: llama3)
        - **Random Seed**: For deterministic evaluation
        
        ## 📁 File Structure
        
        ```
        Voice_AI/
        ├── app.py                 # Streamlit UI (this file)
        ├── main.py               # CLI interface
        ├── config/
        │   └── config.yaml       # Configuration
        ├── data/
        │   ├── audio/           # Audio files
        │   └── references.json  # Reference data
        ├── pipeline/            # Core components
        ├── metrics/             # Evaluation metrics
        ├── evaluation/          # Evaluator & reporter
        └── results/             # Generated reports
        ```
        
        ## 🎓 Best Practices
        
        1. **Use high-quality audio**: 16kHz+ sampling rate for best results
        2. **Provide accurate references**: Quality of references affects metric reliability
        3. **Run batch evaluations**: More samples = more reliable statistics
        4. **Save reports**: Download JSON/CSV for analysis and tracking
        5. **Monitor latency**: Identify bottlenecks in your pipeline
        
        ## 🐛 Troubleshooting
        
        **Audio Recording not working?**
        - Install the audio recorder package: `pip install audio-recorder-streamlit`
        - Check browser permissions for microphone access
        - Try using Chrome/Edge for best compatibility
        - Restart the Streamlit app after installing the package
        
        **Models not loading?**
        - Ensure Ollama is running: `ollama serve`
        - Check if the model is available: `ollama list`
        - Install required model: `ollama pull llama3`
        
        **High WER?**
        - Check audio quality (noise, clarity)
        - Try different Whisper model sizes
        - Verify reference transcription accuracy
        
        **Slow evaluation?**
        - Use smaller Whisper models (tiny/base)
        - Upgrade hardware (GPU recommended)
        - Reduce audio file length
        
        ## 📞 Support
        
        For issues, improvements, or questions:
        - Check documentation in `docs/` folder
        - Run tests: `pytest tests/`
        - Review logs in console output
        """)


if __name__ == "__main__":
    main()
