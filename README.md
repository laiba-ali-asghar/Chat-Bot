# 🍳 Chef Gordon AI – Cooking Assistant Chatbot

An AI-powered cooking assistant built using **Python**, **Gradio**, and the **Groq API**. The chatbot helps users with recipes, cooking techniques, ingredient substitutions, and kitchen tips through natural language conversations.

The application features three distinct personalities, allowing users to choose between a friendly cooking mentor, a professional chef, or the iconic Gordon Ramsay-inspired style.

---

## 🚀 Features

* 🍽️ AI-powered cooking assistant
* 💬 Interactive conversational chatbot
* 🎭 Three selectable chef personalities
* ⚡ Fast responses using the Groq API
* 🌐 Simple and responsive Gradio interface
* ☁️ Easy deployment on Hugging Face Spaces
* 🔒 Secure API key management using Hugging Face Secrets

---

## 📖 Personalities

Choose how Chef Gordon responds:

### 😊 Friendly & Helpful

Provides encouraging guidance and beginner-friendly explanations.

### 👨‍🍳 Strict & Professional

Delivers concise, professional, and technically accurate cooking advice.

### 🔥 Gordon Ramsay Style

Responds with a humorous, energetic, and Gordon Ramsay-inspired personality while still providing useful cooking guidance.

---

## 🏗️ System Architecture

```text
User
   │
   ▼
Gradio Interface
   │
   ▼
Select Personality
   │
   ▼
User Prompt
   │
   ▼
Groq API
(Llama 3.1 8B Instant)
   │
   ▼
AI Response
   │
   ▼
Displayed in Chat Interface
```

---

## ⚙️ Technology Stack

| Category             | Technology           |
| -------------------- | -------------------- |
| Programming Language | Python               |
| Frontend             | Gradio               |
| AI Model             | Llama 3.1 8B Instant |
| AI Provider          | Groq API             |
| HTTP Client          | Requests             |
| Deployment           | Hugging Face Spaces  |

---

## 📂 Project Structure

```text
chef-gordon-chatbot/
│
├── app.py
├── requirements.txt
├── README.md
└── assets/
```

---

## 💡 How It Works

1. Launch the application.
2. Select one of the available chef personalities.
3. Enter a cooking-related question.
4. The prompt is sent to the Groq API.
5. The Llama 3.1 8B Instant model generates a response based on the selected personality.
6. The answer is displayed in the chat window.

---

## 📸 Example Questions

* How do I make fluffy pancakes?
* What can I substitute for eggs in baking?
* Why is my steak tough?
* How do I make homemade pizza dough?
* What's the best way to cook pasta?
* How can I fix a sauce that's too salty?

---

## 🛠️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/chef-gordon-chatbot.git
```

Move into the project directory

```bash
cd chef-gordon-chatbot
```

Install the required packages

```bash
pip install -r requirements.txt
```

---

## 📦 Requirements

Install the dependencies listed in `requirements.txt`.

```text
gradio
requests
```

---

## 🔑 API Configuration

Create a Groq API key from the Groq Console.

Set the environment variable:

```bash
GROQ_API_KEY=your_api_key
```

If deploying on **Hugging Face Spaces**, add the key under **Repository Settings → Secrets** with the name:

```text
GROQ_API_KEY
```

---

## ▶️ Running the Application

Start the chatbot using:

```bash
python app.py
```

The Gradio interface will launch in your browser.

---

## 🌍 Deployment

This chatbot is designed for deployment on **Hugging Face Spaces** using Gradio.

Deployment includes:

* Automatic dependency installation
* Secure API key management
* Public web access
* Cloud-hosted AI chatbot

---

## 📄 License

This project is developed for educational and learning purposes.

