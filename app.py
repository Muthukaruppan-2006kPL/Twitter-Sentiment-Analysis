from flask import Flask, render_template, request
from sentiment_analysis import analyze_sentiment

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    sentiment = ""
    tweet = ""

    if request.method == "POST":
        tweet = request.form["tweet"]
        sentiment = analyze_sentiment(tweet)

    return render_template("index.html", tweet=tweet, sentiment=sentiment)

if __name__ == "__main__":
    app.run(debug=True)