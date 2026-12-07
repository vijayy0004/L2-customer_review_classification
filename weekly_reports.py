
from datetime import date, timedelta

from reviews import load_reviews, weekly_report


def main():

    # Load all reviews
    reviews = load_reviews()

    if not reviews:
        print("No reviews found.")
        return

    # Find the earliest and latest review dates
    dates = [
        date.fromisoformat(row["date"])
        for row in reviews
        if row.get("date")
    ]

    if not dates:
        print("No valid review dates found.")
        return

    first_date = min(dates)
    last_date = max(dates)

    week_start = first_date

    # Generate a report for every 7-day period
    while week_start <= last_date:

        report = weekly_report(
            reviews,
            week_start.isoformat()
        )

        print("\n" + "=" * 55)
        print("WEEK STARTING:", week_start)
        print("=" * 55)

        if not report:
            print("No negative complaints found.")
        else:
            for item in report:
                print("\nTheme:", item["theme"])
                print("Complaint Count:", item["count"])
                print("Example:", item["example"])

        week_start += timedelta(days=7)


if __name__ == "__main__":
    main()
