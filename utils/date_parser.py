from datetime import datetime, timedelta, date
from dateutil.parser import parse


def normalize_date(date_text):

    if not date_text:
        return None

    text = date_text.lower().strip()

    if text == "tomorrow":
        return (
            datetime.now() + timedelta(days=1)
        ).strftime("%Y-%m-%d")

    weekdays = [
        "monday", "tuesday", "wednesday",
        "thursday", "friday", "saturday", "sunday"
    ]

    for i, day_name in enumerate(weekdays):
        if text in (f"next {day_name}", day_name):
            today = datetime.now()
            days_ahead = i - today.weekday()
            if days_ahead <= 0:
                days_ahead += 7
            return (
                today + timedelta(days=days_ahead)
            ).strftime("%Y-%m-%d")

    try:
        parsed = parse(
            date_text,
            fuzzy=True,
            default=datetime.now()
        )
        # If the parsed date is in the past, shift to next year
        if parsed.date() < date.today():
            parsed = parsed.replace(year=parsed.year + 1)
        return parsed.strftime("%Y-%m-%d")

    except Exception:
        return None