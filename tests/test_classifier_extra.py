from reviews import classify, weekly_report

def test_classify_empty_input():
    assert classify([]) == []

def test_classify_returns_correct_number():
    texts = [
        "food was cold",
        "rider shouted at me",
        "app crashed during payment"
    ]

    results = classify(texts)

    assert len(results) == len(texts)

def test_classify_obvious_themes():
    texts = [
        "the biryani was ice cold",
        "rider shouted at me",
        "app crashed during payment"
    ]

    results = classify(texts)

    assert [x["theme"] for x in results] == [
        "cold_food",
        "rude_staff",
        "app_issue"
    ]

def test_weekly_report_tie_order():
    reviews = [
        {
            "date": "2026-10-05",
            "text": "Cold food",
            "theme": "cold_food",
            "sentiment": "negative"
        },
        {
            "date": "2026-10-05",
            "text": "Late order",
            "theme": "late_delivery",
            "sentiment": "negative"
        }
    ]

    result = weekly_report(reviews, "2026-10-05")

    assert result == [
        {
            "theme": "cold_food",
            "count": 1,
            "example": "Cold food"
        },
        {
            "theme": "late_delivery",
            "count": 1,
            "example": "Late order"
        }
    ]

def test_weekly_report_ignores_outside_dates():
    reviews = [
        {
            "date": "2026-10-04",
            "text": "Previous week",
            "theme": "price",
            "sentiment": "negative"
        },
        {
            "date": "2026-10-05",
            "text": "Current week",
            "theme": "price",
            "sentiment": "negative"
        },
        {
            "date": "2026-10-12",
            "text": "Next week",
            "theme": "price",
            "sentiment": "negative"
        }
    ]
    result = weekly_report(reviews, "2026-10-05")

    assert result == [
        {
            "theme": "price",
            "count": 1,
            "example": "Current week"
        }
    ]
