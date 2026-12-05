from datetime import date


def parse_date(value):
    """Parse NYC's former month-first dates and current year-first timestamps."""
    day = (value or "").strip().split(" ", 1)[0].split("T", 1)[0]
    a, b, c = day.replace("-", "/").split("/")
    if len(a) == 4:
        return date(int(a), int(b), int(c))
    if len(c) == 4:
        return date(int(c), int(a), int(b))
    raise ValueError(f"Unknown date format {day!r}")
