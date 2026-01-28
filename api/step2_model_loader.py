import joblib


def load_model():

    model = joblib.load("models/news_model.pkl")

    return model
