def daily_limit(day: int) -> int:
    if day <= 3:
        return 5
    if day <= 7:
        return 10
    if day <= 14:
        return 20
    return 50
