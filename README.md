# 🤖 KAI — Conversational Mood DJ & Virtual Assistant

KAI is a **Flask-based virtual assistant** that can chat naturally and play music from YouTube based on your mood.  
It detects phrases like **“play chill music”** or **“give me afrobeats”** and instantly responds with a curated YouTube playlist — or just chats with you like a friendly AI.

---

## 🌟 Features

- 🎧 **Smart Music Detection** — Detects keywords like “play” or “give” + music genre.
- 💬 **Conversational AI** — Chats naturally with OpenAI’s GPT model.
- 🔄 **Next Song Support** — Type “next”, “another one”, or “skip” to change the music.
- 🧠 **Session Memory** — Remembers your vibe for smoother transitions.
- 🕹️ **Fallback Chat Mode** — If no genre is detected, KAI just chats normally.

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Flask** – Web backend
- **OpenAI API (gpt-4o-mini)** – AI conversation engine
- **HTML / CSS / JavaScript** – Frontend
- **YouTube** – Music playback integration

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/MurphyMont/Kai_Assistant.git
cd Kai_Assistant
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On macOS/Linux
```

### 3️⃣ Install Dependencies

```bash
pip install flask openai
```

### 4️⃣ Add Environment Variables

Create a `.env` file in the project root:

```
OPENAI_API_KEY=your_openai_api_key
FLASK_SECRET_KEY=your_secret_key
```

### 5️⃣ Run the App

```bash
python app.py
```

Then visit → [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 💡 Example Usage

**🗣️ Chat Example:**

```
User: Does music help with learning?
KAI: Yes, music can definitely help with learning! It can improve focus, boost mood, and enhance memory...
```

**🎵 Music Example:**

```
User: Can you play me something chill I can study with?
KAI: (Returns a YouTube link from the 'chill' playlist)
```

**⏭️ Next Song Example:**

```
User: Another one
KAI: (Loads a new unseen YouTube link from the same vibe)
```

---

## 🖼️ Screenshots

### 💬 Chat Interface

## 🖼️ Screenshots

### 💬 Chat Interface

![Chat Screenshot](./screenshots/Screenshot%202025-10-06%20173025.png)

### 🎶 Music Player

![Music Screenshot](./screenshots/Screenshot%202025-10-06%20173048.png)

### 🧠 KAI in Action

![Response Screenshot](./screenshots/Screenshot%202025-10-06%20173115.png)

### 🔄 Next Song Command

![Next Screenshot](./screenshots/Screenshot%202025-10-06%20173137.png)

## 🧠 About KAI

**KAI** stands for _Knowledgeable AI Assistant_.  
It’s built to feel **friendly, relaxed, and emotionally intelligent** — perfect for casual chatting or setting the mood with the right music.

---

## 🪪 License

This project is licensed under the **MIT License** — free for personal and commercial use.

---

### 👨‍💻 Author

**Murphy Mont**  
GitHub: [@MurphyMont](https://github.com/MurphyMont)
