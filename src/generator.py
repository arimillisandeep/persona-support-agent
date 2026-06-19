from classifier import classify_persona
from rag_pipeline import retrieve_document


def generate_response(query):

    persona = classify_persona(query)

    result = retrieve_document(query)

    if not result:
        if persona == "Frustrated User":
            return f"""
Persona: {persona}

I understand your frustration.

Please provide more details about the issue so I can help you troubleshoot it.
"""

        return "No relevant document found."

    content = result["content"]

    if persona == "Technical Expert":
        return f"""
Persona: {persona}

Technical Details:

{content}

Root Cause:
Check system configuration and logs.
"""

    elif persona == "Frustrated User":
        return f"""
Persona: {persona}

I understand your frustration.

Try this:

{content}
"""

    else:
        return f"""
Persona: {persona}

Business Summary:

{content}

Estimated resolution depends on support review.
"""


query = input("Enter message: ")

response = generate_response(query)

print(response)