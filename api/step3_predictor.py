def predict_news(model, text):

    prediction = model.predict([text])[0]

    label = "Reuters" if prediction == 1 else "Other"

    return {
        "title": text,
        "prediction": label
    }
