import feedparser
import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime ,timezone


# ======================
# FIREBASE INIT
# ======================

cred = credentials.Certificate("../firebase_key.json")
firebase_admin.initialize_app(cred)

db = firestore.client()


# ======================
# RSS FETCHER
# ======================

def fetch_news(topic="finance"):

    url = f"https://news.google.com/rss/search?q={topic}"

    feed = feedparser.parse(url)

    articles = []

    for entry in feed.entries:

        articles.append({
            "title": entry.title,
            "link": entry.link,
            "published": entry.published,
            "source": entry.source.title if "source" in entry else "Google News",
            "fetched_at": datetime.utcnow()
        })

    return articles


# ======================
# SAVE TO FIREBASE
# ======================

def save_news(articles, topic):

    ref = db.collection("news").document(topic)

    batch = db.batch()

    for art in articles:

        doc = ref.collection("articles").document()

        batch.set(doc, art)

    batch.commit()

    print(f"Saved {len(articles)} articles ✅")


# ======================
# MAIN
# ======================

if __name__ == "__main__":

    print("Fetching news (No API)...")

    data = fetch_news("finance")

    save_news(data, "finance")

    print("Done 🎉")
