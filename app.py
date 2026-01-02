import gradio as gr
import os
import requests

# ==========================
# Configuration
# ==========================
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL_NAME = "llama-3.1-8b-instant"

# ==========================
# Query Function
# ==========================
def query_groq(user_input, chat_history, personality):
    if not GROQ_API_KEY:
        return "❌ GROQ_API_KEY not set in Secrets!"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    # System prompt using selected personality
    system_prompt = f"You are Chef Gordon, a world-class cooking assistant. Personality: {personality}."

    # Build messages list in the correct format
    messages = [{"role": "system", "content": system_prompt}]
    for msg in chat_history:
        messages.append(msg)  # already dict with role/content

    messages.append({"role": "user", "content": user_input})

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "temperature": 0.7
    }

    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=20)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except requests.exceptions.HTTPError as e:
        return f"⚠ HTTP Error: {e.response.status_code} - {e.response.text}"
    except Exception as e:
        return f"⚠ Connection/Error: {str(e)}"

# ==========================
# Response Handler
# ==========================
def respond(user_input, chat_history, personality):
    reply = query_groq(user_input, chat_history, personality)

    # Append messages in dict format for Groq
    chat_history = chat_history + [
        {"role": "user", "content": user_input},
        {"role": "assistant", "content": reply}
    ]

    return "", chat_history

# ==========================
# Gradio UI
# ==========================
with gr.Blocks() as demo:
    gr.Markdown("# 🍳 Chef Gordon's Kitchen")

    # Personality selector
    personality = gr.Dropdown(
        choices=[
            "Friendly & Helpful",
            "Strict & Professional",
            "Gordon Ramsay Style (Angry, spicy)"
        ],
        value="Friendly & Helpful",
        label="Select Chef's Personality"
    )

    # Chatbot display
    chatbot = gr.Chatbot()
    user_input = gr.Textbox(
        label="Ask Chef Gordon a question",
        placeholder="Type your cooking question or recipe problem here..."
    )
    clear = gr.Button("Clear Chat")

    # Initial empty chat history (list of dicts)
    state = gr.State([])

    # Connect input to respond
    user_input.submit(respond, [user_input, state, personality], [user_input, chatbot])
    clear.click(lambda: [], None, chatbot)

demo.launch()
