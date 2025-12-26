def is_safe_to_send(bounce_rate: float, spam_rate: float) -> bool:
    if bounce_rate > 0.05:
        return False
    if spam_rate > 0.01:
        return False
    return True
