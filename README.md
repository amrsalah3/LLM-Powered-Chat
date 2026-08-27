# LLM-Powered-Chat

A small Streamlit chat app built on top of Google's Gemini API.

This is a **learning project**, not a production app. It exists so I could get hands-on with the basics of building an LLM chat interface: managing conversation state, injecting a system prompt, exposing generation parameters, and handling API keys across local and cloud environments.

## What it does

- Chat UI built with `st.chat_message` / `st.chat_input`
- Conversation history kept in `st.session_state` and replayed to the model on every turn
- A temperature slider in the sidebar (0.0 – 2.0) so you can see how it changes the output
- A system prompt that gives the assistant two rules: prefix every reply with `"Amr says: "`, and censor insults with asterisks
- API key loaded from Streamlit secrets, falling back to a local `.env` file

## Project structure

```
app.py            # Streamlit UI + Gemini call
functions.py      # get_secret() helper (Streamlit secrets -> .env fallback)
requirements.txt  # streamlit, google-generativeai, python-dotenv
.devcontainer/    # dev container config
```

## Running it locally

1. Clone and install dependencies:

   ```bash
   git clone https://github.com/amrsalah3/LLM-Powered-Chat.git
   cd LLM-Powered-Chat
   pip install -r requirements.txt
   ```

2. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

3. Create a `.env` file in the project root:

   ```
   API_KEY=your_key_here
   ```

4. Run:

   ```bash
   streamlit run app.py
   ```

The app opens at `http://localhost:8501`.

## Running on Streamlit Cloud

Instead of a `.env` file, add the key under **App settings → Secrets**:

```toml
API_KEY = "your_key_here"
```

`get_secret()` tries `st.secrets` first and only falls back to `.env`, so the same code works in both places.

## Known limitations

Things I left as-is because this is a learning exercise:

- **No streaming.** Responses appear all at once instead of token by token.
- **The system prompt is appended to the user message** rather than passed as a proper system instruction, so it gets re-sent on every turn and ends up stored in the history.
- **The full history is resent on every call**, with no trimming or summarization. Long conversations will keep growing the token count.
- **No error handling** around the API call — a network failure or quota error will surface as a raw traceback.
- **History is redrawn only when a message is sent**, so the transcript can flicker or reorder on rerun.
- **No rate limiting, no auth, no persistence.** State is lost on refresh.
- Output caps at 1000 tokens.

## Things I'd try next

- Switch to `model.start_chat()` and streaming responses
- Move the system prompt into `system_instruction` on the model
- Model picker in the sidebar
- Basic error handling and a retry button
- Trim or summarize old turns to keep the context window in check

## Notes

The model name in `app.py` is hardcoded. If the API returns a "model not found" error, check the [current model list](https://ai.google.dev/gemini-api/docs/models) and update the string.

Don't commit your API key.
