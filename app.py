"""Serve the Newsdesk classifier and its web interface."""

import argparse
from pathlib import Path

from flask import Flask, render_template, request
import joblib

from newsdesk.data import ARTIFACTS, TOPICS, normalize


MAX_CHARS = 12_000
EXAMPLES = {
    "Business": "Retail stocks rise after quarterly earnings beat Wall Street forecasts",
    "Entertainment": "Film festival unveils its lineup of independent movies and documentaries",
    "Health": "New study links regular exercise to lower risk of heart disease",
    "Science & Technology": "NASA spacecraft sends new images of a distant planet",
}


def classify(model, text):
    text = normalize(text)
    features = model.named_steps["tfidf"].transform([text])
    if features.nnz == 0:
        raise ValueError("No recognized news terms. Try adding a descriptive headline or paragraph.")
    classifier = model.named_steps["classifier"]
    probabilities = classifier.predict_proba(features)[0]
    return sorted(
        [(TOPICS[label], float(score)) for label, score in zip(classifier.classes_, probabilities)],
        key=lambda item: item[1],
        reverse=True,
    )


def create_app(model_path=ARTIFACTS / "classifier.joblib"):
    if not model_path.is_file():
        raise FileNotFoundError(f"Model file missing at {model_path}. Run python -m newsdesk.train.")
    model = joblib.load(model_path)
    app = Flask(__name__)
    # A URL-encoded textarea can expand to twelve bytes per Unicode code point.
    app.config["MAX_CONTENT_LENGTH"] = MAX_CHARS * 12 + 1024

    @app.template_filter("percentage")
    def percentage(score):
        percent = score * 100
        if 0 < percent < 0.1:
            return "<0.1%"
        if 99.9 < percent < 100:
            return ">99.9%"
        return f"{percent:.1f}%"

    @app.route("/", methods=["GET", "POST"])
    def index():
        text, scores, error = "", [], ""
        if request.method == "POST":
            text = request.form.get("news", "")
            if not text.strip():
                error = "Enter a news headline or article to classify."
            elif len(text) > MAX_CHARS:
                error = f"Keep your text to {MAX_CHARS:,} characters or fewer."
            else:
                try:
                    scores = classify(model, text)
                except ValueError as exc:
                    error = str(exc)
        return render_template(
            "index.html", text=text, scores=scores, error=error,
            examples=EXAMPLES, max_chars=MAX_CHARS,
        ), 400 if error else 200

    @app.errorhandler(413)
    def too_large(_error):
        return render_template(
            "index.html", text="", scores=[], examples=EXAMPLES, max_chars=MAX_CHARS,
            error=f"That input was too large. Paste up to {MAX_CHARS:,} characters.",
        ), 413

    return app


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--model", type=Path, default=ARTIFACTS / "classifier.joblib")
    args = parser.parse_args()
    create_app(args.model).run(host="127.0.0.1", port=args.port)
