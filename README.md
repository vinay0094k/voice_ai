# 🎙️ Voice AI Assistant

A Streamlit-based interview preparation app with voice input/output capabilities for technical interview practice.

## Features

- 🎤 **Speech-to-text input** — Click the mic button to speak your questions
- 🔊 **Text-to-speech responses** — Hear AI responses read aloud
- 💬 **Chat history** — Maintain conversation context across messages
- 🤖 **Model selection** — Choose from available OpenAI models
- 🗣️ **Voice selection** — Pick your preferred voice for responses
- ⚙️ **Customizable settings** — Adjust auto-read, model, and voice preferences

## Quick Start

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run locally**
   ```bash
   streamlit run voice_ai_app.py
   ```

3. **Configure settings**
   - Go to the **Settings** tab
   - Enter your OpenAI API key (get one at [platform.openai.com](https://platform.openai.com))
   - Select your preferred model and voice
   - Toggle auto-read if desired

## Model Recommendation

**Use `gpt-4o-mini` for the best and most consistent results.**

This model is optimized for:
- Technical interview Q&A
- Fast response times
- Cost-effective API usage
- High-quality structured answers

The app is pre-configured with `gpt-4o-mini` in `config.json`. If you change models, performance and answer quality may vary.

## API Key Security

- ⚠️ **Never commit your API key** to version control
- 🔐 Use `.streamlit/secrets.toml` for local development (already in `.gitignore`)
- 🌐 When deployed to Streamlit Cloud, users enter their own keys in the Settings tab

## Deployment

### Streamlit Community Cloud

1. Push your repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click "New app" and select your repository
4. App deploys automatically
5. Each user enters their own OpenAI API key in Settings

## Project Structure

```
.
├── voice_ai_app.py      # Main Streamlit application
├── config.json          # Configuration (models, voices, system prompt)
├── .streamlit/
│   └── secrets.toml     # Local secrets (gitignored)
├── run.sh              # Shell script to run the app
└── README.md           # This file
```

## Built With

- **Streamlit** — Web framework
- **OpenAI API** — LLM responses
- **Web Speech API** — Browser speech recognition & synthesis

## License

MIT
