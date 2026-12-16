
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    question = ""
    result = None

    if request.method == "POST":

        question = request.form.get("question", "").strip()

        if question:
            result = {
                "answer": "Your FAQ application is working! Your question is: " + question,
                "mode": "faq",
                "source": "Test"
            }
        else:
            result = {
                "answer": "Please enter your question.",
                "mode": "faq",
                "source": ""
            }

    return render_template(
        "index.html",
        question=question,
        result=result
    )


@app.route("/about")
def about():
    return "<h1>About College FAQ Helper</h1><p>Ask questions about your college.</p>"


if __name__ == "__main__":
    app.run(debug=True)
