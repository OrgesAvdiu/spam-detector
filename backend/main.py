from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict

import pandas as pd
import re

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load spam words from spam.csv at startup
df = pd.read_csv("spam.csv", encoding="latin-1")
spam_texts = df[df['v1'] == 'spam']['v2'].astype(str)
word_freq = {}
for msg in spam_texts:
    words = re.findall(r"\b\w+\b", msg.lower())
    for w in words:
        word_freq[w] = word_freq.get(w, 0) + 1
# Remove common stopwords and short words, and use more spam words
stopwords = set(['the', 'and', 'for', 'you', 'your', 'with', 'this', 'that', 'have', 'from', 'just', 'are', 'now', 'get', 'only', 'our', 'won', 'new', 'text', 'stop', 'call', 'www', 'free', 'claim', 'win', 'prize', 'cash', 'urgent', 'send', 'mobile', 'reply', 'nokia', 'uk', 'txt', 'u', 'ur', 'to', 'a', 'is', 'on', 'of', 'in', 'no', 'or', '1', '2', '4', 's', 't'])
spam_words = set([w for w, c in sorted(word_freq.items(), key=lambda x: -x[1]) if len(w) > 4 and w not in stopwords][:100])


class MessageRequest(BaseModel):
    message: str

@app.post("/api/detect_spam")
def detect_spam(request: MessageRequest) -> Dict[str, str]:
    text = request.message.lower()
    found = [w for w in spam_words if w in text or w[:-1] in text or w[:-2] in text]
    if found:
        return {
            "classification": "Spam",
            "explanation": f"Detected common spam words: {', '.join(found)}"
        }
    else:
        return {
            "classification": "Not Spam",
            "explanation": "No common spam words detected."
        }
