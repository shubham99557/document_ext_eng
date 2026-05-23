import re


def fallback_extract(text):

    email = re.findall(r'[\w\.-]+@[\w\.-]+', text)

    phone = re.findall(r'\+?\d[\d -]{8,12}\d', text)

    lines = text.split("\n")

    name = lines[0] if lines else "Not Found"

    return {
        "name": name,
        "email": email[0] if email else "Not Found",
        "phone": phone[0] if phone else "Not Found",
        "skills": [],
        "education": "Not Found",
        "projects": [],
        "confidence": {
            "name": "medium",
            "email": "medium",
            "phone": "medium"
        }
    }