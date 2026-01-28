import json
import firebase_admin
from firebase_admin import credentials, firestore


# ======================
# INIT FIREBASE
# ======================

cred = credentials.Certificate("../firebase_key.json")

# Prevent re-initialization error
if not firebase_admin._apps:
    firebase_admin.initialize_app(cred)

db = firestore.client()


# ======================
# FETCH DATA
# ======================

def fetch_news(topic="finance"):

    articles_ref = (
        db.collection("news")
          .document(topic)
          .collection("articles")
    )

    docs = articles_ref.stream()

    results = []

    for doc in docs:
        data = doc.to_dict()
        data["id"] = doc.id
        results.append(data)

    return results


# ======================
# SAVE TO FILE
# ======================

def save_to_json(data, topic):

    filename = "../data/finance_news_downloaded.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=str)

    print(f"Saved locally: {filename} ✅")


# ======================
# MAIN
# ======================

if __name__ == "__main__":

    topic = "finance"   # change if needed

    print("Downloading from Firebase...")

    news = fetch_news(topic)

    print(f"Fetched {len(news)} articles")

    save_to_json(news, topic)

    print("Done 🎉")
