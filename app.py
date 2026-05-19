from flask import Flask, render_template, request
from transformers import pipeline

app = Flask(__name__)

# Load AI summarizer
summarizer = pipeline("summarization")

@app.route("/", methods=["GET", "POST"])
def home():

    summary = ""

    if request.method == "POST":

        text = request.form["text"]

        result = summarizer(
            text,
            max_length=200,
            min_length=20,
            do_sample=False
        )

        summary = result[0]['summary_text']

    return render_template("index.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)

