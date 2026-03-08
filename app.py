from flask import Flask, render_template, request
import pickle
import numpy as np

model = pickle.load(open("model/model.pkl", "rb"))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    followers = float(request.form["followers"])
    following = float(request.form["following"])
    posts = float(request.form["posts"])
    private = float(request.form["private"])

    features = np.array([[followers, following, posts, private]])

    prediction = model.predict(features)

    if prediction == 1:
        result = "Fake Profile"
    else:
        result = "Real Profile"

    return render_template("index.html", prediction_text=result)

if __name__ == "__main__":
    app.run(debug=True)