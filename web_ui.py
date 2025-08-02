# web_ui.py
from flask import Flask, request, render_template
import modal

# Lookup deployed Modal function
remote_classify = modal.Function.from_name("catdog-classifier", "classify")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    if request.method == "POST":
        if "file" not in request.files:
            return "No file uploaded", 400

        file = request.files["file"]
        if file.filename == "":
            return "No selected file", 400

        image_bytes = file.read()
        prediction = remote_classify.remote(image_bytes)

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
