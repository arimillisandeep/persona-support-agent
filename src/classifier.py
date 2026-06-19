def classify_persona(user_message):

    message = user_message.lower()

    technical_keywords = [
        "api",
        "token",
        "endpoint",
        "json",
        "error",
        "log",
        "authentication",
        "database"
    ]

    frustrated_keywords = [
        "nothing works",
        "frustrated",
        "urgent",
        "angry",
        "immediately",
        "terrible"
    ]

    executive_keywords = [
        "business",
        "impact",
        "operations",
        "timeline",
        "revenue"
    ]

    if any(word in message for word in technical_keywords):
        return "Technical Expert"

    elif any(word in message for word in frustrated_keywords):
        return "Frustrated User"

    elif any(word in message for word in executive_keywords):
        return "Business Executive"

    else:
        return "Business Executive"


if __name__ == "__main__":
    query = input("Enter message: ")
    persona = classify_persona(query)
    print("Detected Persona:", persona)