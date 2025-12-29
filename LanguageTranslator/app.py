from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""
    error = ""

    if request.method == "POST":
        text = request.form.get("text")
        source = request.form.get("source")
        target = request.form.get("target")

        try:
            translated_text = GoogleTranslator(
                source=source,
                target=target
            ).translate(text)

        except Exception:
            error = "Translation failed. Please try again."

    return render_template(
        "index.html",
        translated_text=translated_text,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
