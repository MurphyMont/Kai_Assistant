# youtube_test.py
import os, sys, requests
API_KEY = os.getenv("YOUTUBE_API_KEY")
q = " ".join(sys.argv[1:]) or "learn python for beginners"
params = {
    "key": API_KEY, "part":"snippet", "q": q,
    "type":"video", "videoEmbeddable":"true", "maxResults": 3,
    "order":"relevance", "safeSearch":"moderate",
}
r = requests.get("https://www.googleapis.com/youtube/v3/search", params=params, timeout=10)
print("STATUS:", r.status_code)
data = r.json()
for it in data.get("items", []):
    vid = it["id"]["videoId"]
    title = it["snippet"]["title"]
    print(f"- {title}\n  https://www.youtube.com/watch?v={vid}\n")
