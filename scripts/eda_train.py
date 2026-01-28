"""
Project: News Analysis - EDA + Basic ML Model
Author: ChatGPT

This script:
1. Loads news data downloaded from Firebase
2. Performs basic EDA
3. Cleans text
4. Trains a simple ML model (TF-IDF + Logistic Regression)
5. Saves trained model

Prerequisites:
    pip install pandas matplotlib scikit-learn nltk wordcloud
"""

import json
import re
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
import joblib

import nltk
nltk.download("stopwords")
from nltk.corpus import stopwords


# =============================
# CONFIG
# =============================

DATA_FILE = "../data/finance_news_downloaded.json"   # Your downloaded file
MODEL_FILE = "../models/news_model.pkl"

STOPWORDS = set(stopwords.words("english"))


# =============================
# TEXT CLEANING
# =============================

def clean_text(text):

    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z ]", " ", text)
    text = re.sub(r"\s+", " ", text)

    words = text.split()
    words = [w for w in words if w not in STOPWORDS]

    return " ".join(words)


# =============================
# LOAD DATA
# =============================

def load_data():

    print("Loading data...")

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data)

    return df


# =============================
# EDA
# =============================

def perform_eda(df):

    print("\n===== BASIC INFO =====")
    print(df.info())

    print("\n===== SAMPLE DATA =====")
    print(df[["title", "source"]].head())

    print("\n===== SOURCE COUNT =====")
    print(df["source"].value_counts().head(10))


    # Articles per source
    plt.figure()
    df["source"].value_counts().head(10).plot(kind="bar")
    plt.title("Top News Sources")
    plt.show()


    # WordCloud
    text = " ".join(df["title"].dropna())

    wc = WordCloud(width=800, height=400, background_color="white").generate(text)

    plt.figure(figsize=(12, 6))
    plt.imshow(wc)
    plt.axis("off")
    plt.title("Word Cloud (Titles)")
    plt.show()


# =============================
# FEATURE ENGINEERING
# =============================

def prepare_features(df):

    print("Cleaning text...")

    df["clean_title"] = df["title"].apply(clean_text)

    # Create dummy labels (Source based)
    # For demo: classify Reuters vs Others

    df["label"] = df["source"].apply(
        lambda x: 1 if "reuters" in str(x).lower() else 0
    )

    return df


# =============================
# MODEL TRAINING
# =============================

def train_model(df):

    X = df["clean_title"]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))


    model = Pipeline([
        ("tfidf", TfidfVectorizer(max_features=5000)),
        ("clf", LogisticRegression(max_iter=1000))
    ])


    print("Training model...")

    model.fit(X_train, y_train)


    print("Evaluating...")

    y_pred = model.predict(X_test)

    print(classification_report(y_test, y_pred))


    print("Saving model...")

    joblib.dump(model, MODEL_FILE)

    print(f"Model saved as {MODEL_FILE} ✅")


# =============================
# MAIN PIPELINE
# =============================

def main():

    df = load_data()

    perform_eda(df)

    df = prepare_features(df)

    train_model(df)

    print("\nPipeline completed successfully 🎉")


if __name__ == "__main__":
    main()
