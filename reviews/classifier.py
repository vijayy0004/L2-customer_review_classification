"""Theme and sentiment classification for TiffinRocket reviews."""

from __future__ import annotations

import csv
from pathlib import Path
from datetime import date, timedelta
from functools import lru_cache

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression


THEMES = (
    "late_delivery",
    "cold_food",
    "wrong_item",
    "rude_staff",
    "price",
    "app_issue",
    "other",
)

SENTIMENTS = ("positive", "negative", "neutral")

DATA = Path(__file__).resolve().parents[1] / "data" / "reviews.csv"


def load_reviews(path: str | Path = DATA) -> list[dict]:
    """Load all reviews from the CSV file."""

    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


@lru_cache(maxsize=1)
def _load_models():
    """
    Train and cache theme and sentiment models.

    Models are trained using all labelled reviews.
    """

    rows = load_reviews()

    labelled = [
        row for row in rows
        if row.get("text", "").strip()
        and row.get("theme", "").strip()
        and row.get("sentiment", "").strip()
        and row["theme"] in THEMES
        and row["sentiment"] in SENTIMENTS
    ]

    if not labelled:
        raise ValueError("No labelled reviews found in reviews.csv")

    texts = [row["text"] for row in labelled]
    themes = [row["theme"] for row in labelled]
    sentiments = [row["sentiment"] for row in labelled]

    def make_model():
        return Pipeline([
            (
                "tfidf",
                TfidfVectorizer(
                    ngram_range=(1, 2),
                    min_df=1,
                    sublinear_tf=True
                )
            ),
            (
                "classifier",
                LogisticRegression(
                    max_iter=2000,
                    class_weight="balanced"
                )
            )
        ])

    theme_model = make_model()
    sentiment_model = make_model()

    theme_model.fit(texts, themes)
    sentiment_model.fit(texts, sentiments)

    return theme_model, sentiment_model


def classify(texts: list[str]) -> list[dict]:
    """
    Return one theme and sentiment prediction per review.

    Output order matches input order.
    """

    if not texts:
        return []

    cleaned_texts = [
        "" if text is None else str(text)
        for text in texts
    ]

    theme_model, sentiment_model = _load_models()

    predicted_themes = theme_model.predict(cleaned_texts)
    predicted_sentiments = sentiment_model.predict(cleaned_texts)

    results = []

    for theme, sentiment in zip(
        predicted_themes,
        predicted_sentiments
    ):
        results.append({
            "theme": str(theme),
            "sentiment": str(sentiment)
        })

    return results


def weekly_report(
    reviews: list[dict],
    week_start: str
) -> list[dict]:
    """
    Return the top three negative complaint themes for a week.

    The week includes week_start and the following six days.
    """

    start_date = date.fromisoformat(week_start)
    end_date = start_date + timedelta(days=6)

    selected_reviews = []
    missing_label_indices = []
    missing_label_texts = []

    for index, review in enumerate(reviews):

        try:
            review_date = date.fromisoformat(
                review.get("date", "")
            )
        except (ValueError, TypeError):
            continue

        if not (start_date <= review_date <= end_date):
            continue

        theme = review.get("theme", "")
        sentiment = review.get("sentiment", "")

        selected_reviews.append({
            "index": index,
            "date": review_date,
            "text": review.get("text", ""),
            "theme": theme,
            "sentiment": sentiment
        })

        if not theme or not sentiment:
            missing_label_indices.append(len(selected_reviews) - 1)
            missing_label_texts.append(
                review.get("text", "")
            )

    if missing_label_texts:

        predictions = classify(missing_label_texts)

        for selected_index, prediction in zip(
            missing_label_indices,
            predictions
        ):
            selected_reviews[selected_index]["theme"] = (
                prediction["theme"]
            )

            selected_reviews[selected_index]["sentiment"] = (
                prediction["sentiment"]
            )

    complaints = {}

    for review in selected_reviews:

        theme = review["theme"]
        sentiment = review["sentiment"]

        if sentiment != "negative":
            continue

        if theme == "other" or theme not in THEMES:
            continue

        if theme not in complaints:
            complaints[theme] = []

        complaints[theme].append(review)

    sorted_themes = sorted(
        complaints.items(),
        key=lambda item: (-len(item[1]), item[0])
    )

    report = []

    for theme, theme_reviews in sorted_themes[:3]:
        example_review = min(
            theme_reviews,
            key=lambda review: (
                review["date"],
                review["index"]
            )
        )

        report.append({
            "theme": theme,
            "count": len(theme_reviews),
            "example": example_review["text"]
        })

    return report
