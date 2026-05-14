def classify_ticket(text):
    text = text.lower()

    if "refund" in text or "charge" in text:
        return "Billing"

    elif "password" in text or "login" in text:
        return "Authentication"

    elif "bug" in text or "error" in text:
        return "Technical Support"

    return "General"