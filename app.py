from flask import Flask
app= Flask(__name__)
@app.route("/")
def home():
    return "<h1>College FAQ helper</h1><p>It works.</p>"
@app.route("/about")
def about():
    return "<p>Built by Ms A. Abarna Ragsitha</p>"
if __name__=="__main__":
    app.run(debug=True)