def find(logs):
    counts = {}
    for log in logs:
        msg = log.get("message", "").lower()
        for k in ["error", "timeout", "unauthorized"]:
            if k in msg:
                counts[k] = counts.get(k, 0) + 1
    return counts
