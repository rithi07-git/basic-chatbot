"""
AI-Powered FAQ Chatbot - Quick Demo
------------------------------------
A lightweight, single-file chatbot that uses TF-IDF + cosine similarity
to match user queries against a set of FAQ intents and respond accordingly.

No heavy transformer models needed for this demo, so it runs instantly
on any machine. You can later swap the matching logic for a
Sentence-BERT model for better semantic understanding.

Install dependencies:
    pip install scikit-learn nltk

Run:
    python chatbot_demo.py
"""

import sqlite3
import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------------------------------------------------
# 1. Sample FAQ knowledge base (intent -> patterns -> response)
# ---------------------------------------------------------
FAQ_DATA = [
    {
        "intent": "greeting",
        "patterns": ["hello", "hi", "hey", "good morning", "good evening"],
        "response": "Hello! Welcome to our support chat. How can I help you today?"
    },
    {
        "intent": "order_status",
        "patterns": ["where is my order", "track my order", "order status", "delivery status"],
        "response": "You can track your order using the tracking link sent to your email, or give me your order ID."
    },
    {
        "intent": "return_policy",
        "patterns": ["how do I return an item", "return policy", "can I get a refund", "refund process"],
        "response": "You can return any item within 30 days of delivery for a full refund. Visit the Returns page to start."
    },
    {
        "intent": "payment_issue",
        "patterns": ["payment failed", "card declined", "billing issue", "I was charged twice"],
        "response": "I'm sorry about the payment issue. Please share your transaction ID and we'll resolve it right away."
    },
    {
        "intent": "working_hours",
        "patterns": ["what are your working hours", "when are you open", "support hours"],
        "response": "Our support team is available Monday to Saturday, 9 AM to 7 PM."
    },
    {
        "intent": "goodbye",
        "patterns": ["bye", "goodbye", "see you later", "thanks bye"],
        "response": "Thanks for chatting with us! Have a great day."
    },
]

FALLBACK_RESPONSE = "I'm not sure I understood that. Could you rephrase, or ask about orders, returns, or payments?"
CONFIDENCE_THRESHOLD = 0.25  # below this similarity score, use fallback


# ---------------------------------------------------------
# 2. Build the TF-IDF matcher over all known patterns
# ---------------------------------------------------------
class FAQMatcher:
    def __init__(self, faq_data):
        self.faq_data = faq_data
        self.all_patterns = []
        self.pattern_to_intent = []

        for entry in faq_data:
            for pattern in entry["patterns"]:
                self.all_patterns.append(pattern)
                self.pattern_to_intent.append(entry["intent"])

        self.vectorizer = TfidfVectorizer()
        self.pattern_vectors = self.vectorizer.fit_transform(self.all_patterns)

    def get_response(self, user_input):
        user_vector = self.vectorizer.transform([user_input])
        similarities = cosine_similarity(user_vector, self.pattern_vectors)[0]

        best_idx = similarities.argmax()
        best_score = similarities[best_idx]

        if best_score < CONFIDENCE_THRESHOLD:
            return FALLBACK_RESPONSE, "fallback", float(best_score)

        matched_intent = self.pattern_to_intent[best_idx]
        response = next(e["response"] for e in self.faq_data if e["intent"] == matched_intent)
        return response, matched_intent, float(best_score)


# ---------------------------------------------------------
# 3. Simple SQLite logging of conversation history
# ---------------------------------------------------------
def init_db(db_path="chat_logs.db"):
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS chat_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            user_message TEXT,
            matched_intent TEXT,
            confidence REAL,
            bot_response TEXT
        )
    """)
    conn.commit()
    return conn


def log_interaction(conn, user_message, intent, confidence, response):
    conn.execute(
        "INSERT INTO chat_logs (timestamp, user_message, matched_intent, confidence, bot_response) VALUES (?, ?, ?, ?, ?)",
        (datetime.datetime.now().isoformat(), user_message, intent, confidence, response)
    )
    conn.commit()


# ---------------------------------------------------------
# 4. Command-line chat loop
# ---------------------------------------------------------
def main():
    matcher = FAQMatcher(FAQ_DATA)
    conn = init_db()

    print("FAQ Chatbot Demo (type 'quit' to exit)\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit"):
            print("Bot: Goodbye!")
            break
        if not user_input:
            continue

        response, intent, confidence = matcher.get_response(user_input)
        log_interaction(conn, user_input, intent, confidence, response)

        print(f"Bot ({intent}, confidence={confidence:.2f}): {response}")

    conn.close()


if __name__ == "__main__":
    main()
