
from flask import Flask, render_template, request, redirect, url_for, session
import os, re, random
from openai import OpenAI

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-CHANGE-ME")

# --- OpenAI client (reads OPENAI_API_KEY from env) ---
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None

# --- Landing prompt for your chat UI ---
initial_questions = ["Hey! Say things like 'play lofi', 'give me afrobeats', or just chat with me."]

# ---------- Hardcoded Music Library ----------
MUSIC_LIBRARY = {
    "lofi": [
        "https://www.youtube.com/watch?v=CLeZyIID9Bo&list=RDCLeZyIID9Bo&start_radio=1",
        "https://www.youtube.com/watch?v=kuIgwZTkSoQ&list=RDkuIgwZTkSoQ&start_radio=1",
        "https://www.youtube.com/watch?v=_s64jWxgMwM&list=RD_s64jWxgMwM&start_radio=1",
    ],
    "chill": [
        "https://www.youtube.com/watch?v=iTB3mCIBWMA&list=RDiTB3mCIBWMA&start_radio=1",
        "https://www.youtube.com/watch?v=2_h5rr69aE8&list=RD2_h5rr69aE8&start_radio=1",
        "https://www.youtube.com/watch?v=bDaswBd-_ck",
    ],
    "study": [
        "https://www.youtube.com/watch?v=WPni755-Krg&list=RDWPni755-Krg&start_radio=1",
        "https://www.youtube.com/watch?v=Mh1OlWlGwZI",
    ],
   
    "amapiano": [
        "https://www.youtube.com/watch?v=cuzBrUsnC30&list=RDcuzBrUsnC30&start_radio=1",
        "https://www.youtube.com/watch?v=3JJE6UNc6Og&list=RD3JJE6UNc6Og&start_radio=1",
    ],
    
    "jazz": [
        "https://www.youtube.com/watch?v=0_tGe7KNJhU&list=RD0_tGe7KNJhU&start_radio=1",
        "https://www.youtube.com/watch?v=1riOhUGTY2U&list=PLqWqQzIZU3eL3tvprEaKhw7Xi887g7fsi",
    ],
    
}

# Fallback pool if nothing matches
TEST_MUSIC = [
    "https://www.youtube.com/watch?v=Tn-z95ev64s&list=RDTn-z95ev64s&start_radio=1",
    "https://www.youtube.com/watch?v=OxGMSJ2VBhg&list=RDOxGMSJ2VBhg",
]

# ---------- helpers ----------
def norm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())

def is_next_song(t: str) -> bool:
    t = norm(t)
    return any(k in t for k in ["next song", "another song", "skip", "next", "another"])

def is_music_trigger(t: str) -> bool:
    """
    True if the message contains the *word* 'play' or 'give'.
    (word-boundary safe; won't match 'forgive' or 'cosplay')
    """
    return re.search(r"\b(play|give)\b", norm(t)) is not None

def parse_music_query(msg: str) -> str:
    """Clean the message and remove filler words to extract genre-like text."""
    q = norm(msg)
    q = re.sub(
        r"\b(play|give|put|on|can|could|would|you|me|some|any|a|the|please|pls|music|song|songs|something|recommend|recommendations|suggest|suggestions|for)\b",
        " ",
        q,
    )
    q = re.sub(r"\s+", " ", q).strip(" ?!.,")
    return q[:80] if q else ""

def detect_vibe_or_none(text: str):
    """Return a MUSIC_LIBRARY key if we can confidently detect one; else None."""
    q = norm(text)
    mapping = [
        ("afrobeats", "afrobeats"),
        ("afrobeat", "afrobeats"),
        ("amapiano", "amapiano"),
        ("lo-fi", "lofi"),
        ("lo fi", "lofi"),
        ("lofi", "lofi"),
        ("study", "study"),
        ("chill", "chill"),
        ("hip hop", "hip hop"),
        ("hiphop", "hip hop"),
        ("rap", "hip hop"),
        ("jazz", "jazz"),
        ("classical", "classical"),
        ("orchestra", "classical"),
        ("symphony", "classical"),
    ]
    for key, vibe in mapping:
        if key in q:
            return vibe
    return None

def pick_unseen(urls, seen_ids):
    cand = [u for u in urls if u not in seen_ids]
    return random.choice(cand) if cand else None

def fallback_music() -> str:
    u = random.choice(TEST_MUSIC)
    print("[MUSIC] fallback music:", u)
    return u

def ask_openai(user_text: str) -> str:
    if not client:
        return "OpenAI key missing. Set OPENAI_API_KEY to enable chatting."
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=0.7,
            messages=[
                {
                    "role": "system",
                    "content": """You are Kai, a friendly, emotionally intelligent virtual assistant.
Your purpose is to chat naturally, help users with information, ideas, or small tasks,
and keep conversations engaging but concise.

- Always sound human, kind, and relaxed — not robotic or overly formal.
- Use simple, natural English.
- When unsure, ask short clarifying questions instead of guessing.
- Keep answers short and clear unless the user requests detail.
- Never mention that you are an AI model or talk about OpenAI.
- If the user greets you casually, respond in the same tone (e.g., 'Hey!' or 'What’s up?').
- When the user asks for help, respond directly with the solution or a brief explanation.
"""
                },
                {"role": "user", "content": user_text},
            ],
        )
        return (resp.choices[0].message.content or "").strip()
    except Exception as e:
        return f"Error talking to OpenAI: {e}"

# ---------- routes ----------
@app.route("/")
def splash():
    return render_template("splash.html")

@app.route("/index")
def index():
    session.setdefault("music_vibe", "")
    session.setdefault("music_seen", [])
    q = initial_questions[0]
    return render_template("chat.html", initial_question=q)

@app.route("/get", methods=["POST"])
def chat():
    msg = (request.form.get("msg") or "").strip()
    if not msg:
        return "Please type something."
    t = norm(msg)

    # 1) MUSIC: next/another
    if is_next_song(t):
        vibe = session.get("music_vibe", "")
        if not vibe:
            return "Say 'play lofi' or 'give me afrobeats' to start."
        seen = set(session.get("music_seen", []))
        urls = MUSIC_LIBRARY.get(vibe, [])

        u = pick_unseen(urls, seen)
        if u:
            seen.add(u)
            session["music_seen"] = list(seen)
            print(f"[MUSIC] next '{vibe}' -> {u}")
            return u

        # If all seen, reset cycle
        if urls:
            u = urls[0]
            session["music_seen"] = [u]
            print(f"[MUSIC] reset '{vibe}' -> {u}")
            return u

        return fallback_music()

    # 2) MUSIC: contains 'play' or 'give' → check for vibe
    if is_music_trigger(t):
        raw_q = parse_music_query(msg)
        vibe = detect_vibe_or_none(raw_q) or detect_vibe_or_none(t)

        if vibe:  # only trigger music if a real vibe is found
            session["music_vibe"] = vibe
            session["music_seen"] = []
            urls = MUSIC_LIBRARY.get(vibe, [])
            if urls:
                u = urls[0]
                session["music_seen"] = [u]
                print(f"[MUSIC] trigger '{vibe}' -> {u} (raw='{raw_q}')")
                return u
            return fallback_music()

        # no vibe found — normal chat
        return ask_openai(msg)

    # 3) Normal conversation
    return ask_openai(msg)

@app.route("/restart")
def restart():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
