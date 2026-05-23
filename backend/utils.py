import json


def clean_json_response(response_text):

    response_text = response_text.replace("```json", "")
    response_text = response_text.replace("```", "")

    response_text = response_text.strip()

    try:
        return json.loads(response_text)

    except Exception as e:

        print("JSON CLEANING ERROR:")
        print(e)

        print("RAW RESPONSE:")
        print(response_text)

        return {
            "name": "",
            "email": "",
            "phone": "",
            "skills": [],
            "education": "",
            "projects": [],
            "confidence": {}
        }