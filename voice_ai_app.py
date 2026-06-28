
import streamlit as st
import requests
import json
import time
import os

# ─── Load Config ────────────────────────────────────────────
config_path = os.path.join(os.path.dirname(__file__), "config.json")
with open(config_path, "r") as f:
    config = json.load(f)

# ─── Page Config ─────────────────────────────────────────────
st.set_page_config(
    page_title="Voice AI Assistant",
    page_icon="🎙️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─── Custom CSS for Mobile-First Design ──────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    .stApp {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        min-height: 100vh;
    }

    /* Header */
    .app-header {
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(10px);
        border-bottom: 1px solid rgba(255,255,255,0.1);
        padding: 16px 20px;
        position: sticky;
        top: 0;
        z-index: 100;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    .app-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #fff;
        margin: 0;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* Toggle Switch */
    .toggle-wrapper {
        display: flex;
        align-items: center;
        gap: 8px;
        background: rgba(255,255,255,0.1);
        padding: 6px 14px;
        border-radius: 20px;
        cursor: pointer;
        transition: all 0.3s;
    }

    .toggle-wrapper:hover {
        background: rgba(255,255,255,0.15);
    }

    .toggle-label {
        color: #fff;
        font-size: 0.8rem;
        font-weight: 500;
    }

    /* Chat Container */
    .chat-area {
        padding: 16px;
        padding-bottom: 220px;
        max-width: 600px;
        margin: 0 auto;
    }

    /* Fixed Input Container */
    .fixed-input-container {
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        background: linear-gradient(180deg, rgba(26, 26, 46, 0.95) 0%, rgba(26, 26, 46, 0.98) 100%);
        backdrop-filter: blur(20px);
        border-top: 1px solid rgba(255,255,255,0.1);
        padding: 12px 16px 20px;
        z-index: 999;
        max-width: 100%;
    }

    .input-wrapper-fixed {
        max-width: 600px;
        margin: 0 auto;
    }

    /* Message Bubbles */
    .msg-row {
        display: flex;
        margin-bottom: 16px;
        animation: slideUp 0.3s ease-out;
    }

    @keyframes slideUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .msg-row.user {
        justify-content: flex-end;
    }

    .msg-row.assistant {
        justify-content: flex-start;
    }

    .msg-bubble {
        max-width: 80%;
        padding: 12px 16px;
        border-radius: 20px;
        font-size: 0.95rem;
        line-height: 1.5;
        word-wrap: break-word;
    }

    .msg-bubble.user {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-bottom-right-radius: 4px;
    }

    .msg-bubble.assistant {
        background: rgba(255,255,255,0.1);
        color: #e0e0e0;
        border-bottom-left-radius: 4px;
        backdrop-filter: blur(10px);
    }

    /* Audio Button in Message */
    .audio-btn-inline {
        background: rgba(255,255,255,0.1);
        border: none;
        border-radius: 50%;
        width: 32px;
        height: 32px;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        margin-left: 8px;
        transition: all 0.2s;
        color: #fff;
        font-size: 0.9rem;
    }

    .audio-btn-inline:hover {
        background: rgba(255,255,255,0.2);
        transform: scale(1.1);
    }

    /* Input Area - Fixed Bottom */
    .input-container {
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        background: rgba(26, 26, 46, 0.95);
        backdrop-filter: blur(20px);
        border-top: 1px solid rgba(255,255,255,0.1);
        padding: 12px 16px 24px;
        z-index: 1000;
        max-width: 600px;
        margin: 0 auto;
    }

    .input-wrapper {
        display: flex;
        align-items: center;
        gap: 10px;
        background: rgba(255,255,255,0.1);
        border-radius: 28px;
        padding: 4px;
        padding-left: 16px;
    }

    .mic-btn {
        width: 44px;
        height: 44px;
        border-radius: 50%;
        border: none;
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        font-size: 1.2rem;
        cursor: pointer;
        transition: all 0.3s;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }

    .mic-btn:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 15px rgba(238, 90, 36, 0.4);
    }

    .mic-btn.recording {
        animation: micPulse 1.2s infinite;
        background: linear-gradient(135deg, #ff4757 0%, #c0392b 100%);
    }

    @keyframes micPulse {
        0% { box-shadow: 0 0 0 0 rgba(255, 71, 87, 0.6); }
        70% { box-shadow: 0 0 0 12px rgba(255, 71, 87, 0); }
        100% { box-shadow: 0 0 0 0 rgba(255, 71, 87, 0); }
    }

    .send-btn {
        width: 44px;
        height: 44px;
        border-radius: 50%;
        border: none;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 1.1rem;
        cursor: pointer;
        transition: all 0.3s;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }

    .send-btn:hover {
        transform: scale(1.05);
    }

    /* Status indicator */
    .status-bar {
        text-align: center;
        padding: 4px;
        font-size: 0.75rem;
        color: rgba(255,255,255,0.5);
        margin-bottom: 4px;
    }

    /* Settings Panel */
    .settings-panel {
        background: rgba(255,255,255,0.05);
        border-radius: 16px;
        padding: 16px;
        margin: 16px;
        border: 1px solid rgba(255,255,255,0.1);
    }

    /* Typing indicator */
    .typing-dots {
        display: flex;
        gap: 4px;
        padding: 12px 16px;
    }

    .typing-dots span {
        width: 8px;
        height: 8px;
        background: rgba(255,255,255,0.5);
        border-radius: 50%;
        animation: typingBounce 1.4s infinite ease-in-out;
    }

    .typing-dots span:nth-child(1) { animation-delay: 0s; }
    .typing-dots span:nth-child(2) { animation-delay: 0.2s; }
    .typing-dots span:nth-child(3) { animation-delay: 0.4s; }

    @keyframes typingBounce {
        0%, 80%, 100% { transform: scale(0.6); opacity: 0.5; }
        40% { transform: scale(1); opacity: 1; }
    }

    /* Hide Streamlit defaults */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}

    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 4px;
    }
    ::-webkit-scrollbar-track {
        background: transparent;
    }
    ::-webkit-scrollbar-thumb {
        background: rgba(255,255,255,0.2);
        border-radius: 4px;
    }

    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
        background: rgba(255,255,255,0.05);
        padding: 8px;
        border-radius: 12px;
    }

    .stTabs [data-baseweb="tab"] {
        background: rgba(255,255,255,0.08);
        border-radius: 8px;
        padding: 10px 20px;
        color: rgba(255,255,255,0.7);
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }

    /* Mobile Responsiveness */
    @media (max-width: 768px) {
        .stApp {
            padding: 0;
        }

        .app-header {
            padding: 12px 16px;
        }

        .app-title {
            font-size: 1.1rem;
        }

        .chat-area {
            padding: 12px;
            padding-bottom: 140px;
        }

        .msg-bubble {
            max-width: 90%;
            font-size: 0.9rem;
            padding: 10px 14px;
        }

        .status-bar {
            font-size: 0.7rem;
            padding: 2px;
        }

        .input-wrapper {
            padding: 2px;
            gap: 6px;
        }

        .mic-btn, .send-btn {
            width: 40px;
            height: 40px;
            font-size: 1rem;
        }

        .stTabs [data-baseweb="tab"] {
            padding: 8px 12px;
            font-size: 0.85rem;
        }

        /* Improve column layout on mobile */
        .stColumn {
            width: 100% !important;
        }
    }

    @media (max-width: 480px) {
        .msg-bubble {
            max-width: 95%;
            font-size: 0.85rem;
            padding: 8px 12px;
        }

        .mic-btn, .send-btn {
            width: 36px;
            height: 36px;
            font-size: 0.9rem;
        }

        .stTabs [data-baseweb="tab"] {
            padding: 6px 10px;
            font-size: 0.75rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# ─── Session State ───────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "auto_read" not in st.session_state:
    st.session_state.auto_read = True
if "api_key" not in st.session_state:
    st.session_state.api_key = ""
if "voice_name" not in st.session_state:
    st.session_state.voice_name = config.get("default_voice", "Google US English")
if "selected_model" not in st.session_state:
    st.session_state.selected_model = config.get("default_model", "gpt-4o-mini")
if "is_processing" not in st.session_state:
    st.session_state.is_processing = False

# ─── JavaScript Bridge for Web Speech API ────────────────────
# This injects the browser's native speech capabilities
st.markdown("""
<script>
// ─── Text-to-Speech ────────────────────────────────────────
window.speakText = function(text, voicePref) {
    if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.rate = 1;
        utterance.pitch = 1;
        utterance.volume = 1;

        const voices = window.speechSynthesis.getVoices();
        const voice = voices.find(v => v.name.includes(voicePref)) || voices[0];
        if (voice) utterance.voice = voice;

        window.speechSynthesis.speak(utterance);
        return true;
    }
    return false;
};

window.stopSpeaking = function() {
    if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
    }
};

// ─── Speech-to-Text (Speech Recognition) ───────────────────
window.SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

window.startListening = function() {
    if (!window.SpeechRecognition) {
        console.error('Speech Recognition not supported');
        return false;
    }

    const recognition = new window.SpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = true;
    recognition.lang = 'en-US';

    window.currentRecognition = recognition;

    recognition.onresult = function(event) {
        let finalTranscript = '';
        for (let i = event.resultIndex; i < event.results.length; i++) {
            if (event.results[i].isFinal) {
                finalTranscript += event.results[i][0].transcript;
            }
        }
        if (finalTranscript) {
            // Store in sessionStorage for Streamlit to read
            sessionStorage.setItem('voice_input', finalTranscript);
            sessionStorage.setItem('voice_time', Date.now());
            // Trigger page reload to pick up the input
            window.location.reload();
        }
    };

    recognition.onerror = function(event) {
        console.error('Speech recognition error:', event.error);
        sessionStorage.setItem('voice_error', event.error);
    };

    recognition.onend = function() {
        sessionStorage.setItem('listening', 'false');
    };

    recognition.start();
    sessionStorage.setItem('listening', 'true');
    return true;
};

window.stopListening = function() {
    if (window.currentRecognition) {
        window.currentRecognition.stop();
    }
};

// Auto-speak on page load if there's a pending message
window.addEventListener('load', function() {
    const pendingSpeak = sessionStorage.getItem('pending_speak');
    const pendingVoice = sessionStorage.getItem('pending_voice') || 'Google US English';
    if (pendingSpeak) {
        setTimeout(() => {
            window.speakText(pendingSpeak, pendingVoice);
            sessionStorage.removeItem('pending_speak');
        }, 500);
    }
});
</script>
""", unsafe_allow_html=True)

# ─── Header Section ──────────────────────────────────────────
st.markdown("""
<div class="app-header" style="justify-content: space-between;">
    <div style="display: flex; align-items: center; gap: 8px;">
        <span style="font-size: 1.5rem;">🎙️</span>
        <span style="font-size: 1.2rem; font-weight: 700; color: #fff;">Voice AI</span>
    </div>
    <div style="display: flex; align-items: center; gap: 12px;">
        <span style="color: rgba(255,255,255,0.6); font-size: 0.85rem;">Interview Prep Mode</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── Main Tabs ───────────────────────────────────────────────
chat_tab, settings_tab, about_tab = st.tabs(["💬 Chat", "⚙️ Settings", "📖 About"])

# ─── Settings Tab ────────────────────────────────────────────
with settings_tab:
    st.subheader("Configuration")
    st.caption("🎙️ Voice AI Assistant | Built with Streamlit | Uses Web Speech API")
    st.markdown("---")

    api_key = st.text_input(
        "🔑 OpenAI API Key",
        type="password",
        value=st.session_state.api_key,
        placeholder="sk-...",
        help="Required for AI responses. Get one at platform.openai.com"
    )
    st.session_state.api_key = api_key

    # Auto-Read Toggle
    auto_read = st.toggle(
        "🔊 Auto-Read",
        value=st.session_state.auto_read,
        key="auto_read_toggle",
        help="ON = Responses read aloud automatically | OFF = Tap speaker icon to listen"
    )
    st.session_state.auto_read = auto_read

    col1, col2 = st.columns(2)
    with col1:
        model_name = st.selectbox(
            "🤖 Model",
            config.get("models", []),
            index=config.get("models", []).index(st.session_state.selected_model) if st.session_state.selected_model in config.get("models", []) else 0
        )
        st.session_state.selected_model = model_name

    with col2:
        voice_options = config.get("voices", ["Google US English"])
        voice_name = st.selectbox(
            "🗣️ Voice",
            voice_options,
            index=voice_options.index(st.session_state.voice_name) if st.session_state.voice_name in voice_options else 0
        )
        st.session_state.voice_name = voice_name

    st.markdown("---")
    if st.button("🧹 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.is_processing = False
        st.rerun()

    if not api_key:
        st.warning("⚠️ Please enter your OpenAI API key to start chatting")

# ─── About Tab ───────────────────────────────────────────────
with about_tab:
    st.subheader("About This App")
    st.write("""
    ### 🎙️ Voice AI Interview Prep

    Prepare for technical interviews with an AI coach that provides:
    - **Interview-style answers** in simple English
    - **Structured responses**: Definition → How it works → Example
    - **Voice input/output** for hands-free practice
    - **Multiple models** to choose from

    ### ✨ Features
    - 🎤 Speech-to-text input
    - 🔊 Text-to-speech responses
    - 💬 Chat history
    - 🤖 Model selection
    - 🗣️ Voice selection

    ### 🚀 Quick Start
    1. Enter your OpenAI API key in Settings
    2. Select your preferred model and voice
    3. Start asking technical questions
    4. Use the mic button to speak or type your questions

    **Built with**: Streamlit | **APIs**: OpenAI, Web Speech API
    """)

# ─── Helper: Get LLM Response ────────────────────────────────
def get_llm_response(user_message):
    """Call OpenAI API for response"""
    if not st.session_state.api_key:
        return "⚠️ Please enter your OpenAI API key in Settings above."

    try:
        headers = {
            "Authorization": f"Bearer {st.session_state.api_key}",
            "Content-Type": "application/json"
        }

        # Build conversation history
        messages = [{"role": "system", "content": config.get("system_prompt", "")}]
        for msg in st.session_state.messages[-6:]:  # Last 6 messages for context
            messages.append({"role": msg["role"], "content": msg["content"]})
        messages.append({"role": "user", "content": user_message})

        payload = {
            "model": st.session_state.selected_model,
            "messages": messages
        }

        # Set model parameters
        payload["max_tokens"] = config.get("max_output_tokens", 450)
        payload["temperature"] = config.get("temperature", 0.7)

        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=30
        )

        if response.status_code == 200:
            result = response.json()["choices"][0]["message"]["content"]
            return result
        else:
            error = response.json().get("error", {}).get("message", "Unknown error")
            return f"❌ Error: {error}"

    except requests.exceptions.Timeout:
        return "⏱️ Request timed out. Please try again."
    except Exception as e:
        return f"❌ Error: {str(e)}"

# ─── Helper: Trigger TTS ─────────────────────────────────────
def trigger_tts(text, auto=False):
    """Trigger browser text-to-speech via JavaScript"""
    voice = st.session_state.voice_name
    js = f"""
    <script>
    if ({'true' if auto else 'false'} || !{json.dumps(st.session_state.auto_read)}) {{
        window.speakText({json.dumps(text)}, {json.dumps(voice)});
    }}
    </script>
    """
    # For auto-read, we use sessionStorage to persist across reruns
    if auto and st.session_state.auto_read:
        js = f"""
        <script>
        sessionStorage.setItem('pending_speak', {json.dumps(text)});
        sessionStorage.setItem('pending_voice', {json.dumps(voice)});
        window.speakText({json.dumps(text)}, {json.dumps(voice)});
        </script>
        """
    st.markdown(js, unsafe_allow_html=True)

# ─── Chat Tab Content ────────────────────────────────────────
with chat_tab:
    # ─── Check for Voice Input from JavaScript ───────────────────
    # Read voice input from sessionStorage via a hidden component
    voice_input_html = """
    <script>
    const voiceInput = sessionStorage.getItem('voice_input');
    const voiceTime = sessionStorage.getItem('voice_time');
    const now = Date.now();

    if (voiceInput && voiceTime && (now - parseInt(voiceTime)) < 5000) {
        // Clear it so it doesn't repeat
        sessionStorage.removeItem('voice_input');
        sessionStorage.removeItem('voice_time');
        // Store for Streamlit
        document.cookie = "voice_input=" + encodeURIComponent(voiceInput) + ";path=/;max-age=5";
    }
    </script>
    """
    st.markdown(voice_input_html, unsafe_allow_html=True)

    # ─── Chat Display Area ───────────────────────────────────────

    # Display all messages
    for idx, msg in enumerate(st.session_state.messages):
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
            if msg["role"] == "assistant":
                if st.button("🔊", key=f"tts_{idx}", help="Read aloud"):
                    trigger_tts(msg["content"], auto=False)
                    st.toast("🔊 Reading response...")

    # Typing indicator
    if st.session_state.is_processing:
        with st.chat_message("assistant"):
            st.write("⏳ Thinking...")

    # ─── Input Area ──────────────────────────────────────────

    # Status bar
    status_text = "🎙️ Tap mic to speak" if not st.session_state.is_processing else "🤔 Thinking..."
    if st.session_state.auto_read:
        status_text += " | 🔊 Auto-read ON"
    else:
        status_text += " | 🔇 Auto-read OFF"
    st.caption(status_text)

    # Show centered welcome message if no messages yet
    if not st.session_state.messages:
        st.markdown("""
        <div style='display: flex; justify-content: center; align-items: center; min-height: 300px; flex-direction: column; gap: 20px;'>
            <div style='font-size: 3rem;'>🎙️</div>
            <div style='text-align: center; color: rgba(255,255,255,0.6);'>
                <p style='font-size: 1.1rem; margin: 0;'>Start Your Interview Prep</p>
                <p style='font-size: 0.9rem; margin: 5px 0 0 0;'>Click the button or type to begin</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Fixed input area at bottom
    st.markdown("""
    <div class='fixed-input-container'>
        <div class='input-wrapper-fixed'>
    """, unsafe_allow_html=True)

    # Voice input button - centered
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        mic_clicked = st.button("🎙️ Click to Speak", key="mic_button", use_container_width=True, help="Click and start speaking")

    # Trigger voice listening
    if mic_clicked:
        st.markdown("""
        <script>
        window.startListening();
        </script>
        """, unsafe_allow_html=True)
        st.rerun()

    # Input row - Type message box
    user_input = st.chat_input("Type a message...")

    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ─── Handle Text Input ───────────────────────────────────────
    if user_input and not st.session_state.is_processing:
        st.session_state.messages.append({"role": "user", "content": user_input})
        st.session_state.is_processing = True
        st.rerun()

    # ─── Handle AI Response (after user message added) ───────────
    if st.session_state.is_processing and st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
        user_msg = st.session_state.messages[-1]["content"]

        with st.spinner(""):
            ai_response = get_llm_response(user_msg)

        st.session_state.messages.append({"role": "assistant", "content": ai_response})
        st.session_state.is_processing = False

        # Auto-read if enabled
        if st.session_state.auto_read and st.session_state.api_key:
            trigger_tts(ai_response, auto=True)

        st.rerun()

    # ─── Voice Input Handler (from cookie/sessionStorage) ────────
    # Check if there's voice input to process
    import urllib.parse
    voice_cookie = st.query_params.get("voice_input", "")
    if voice_cookie:
        # Process voice input
        voice_text = urllib.parse.unquote(str(voice_cookie))
        st.session_state.messages.append({"role": "user", "content": voice_text})
        st.session_state.is_processing = True
        # Clear the parameter
        st.query_params.clear()
        st.rerun()
