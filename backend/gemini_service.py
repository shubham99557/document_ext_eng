from google import genai
from dotenv import load_dotenv
import os
import time

from prompts import RESUME_PROMPT

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def extract_resume_data(text):

    prompt = RESUME_PROMPT + text[:12000]

    retries = 3

    for attempt in range(retries):

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            print("RAW GEMINI RESPONSE:")
            print(response.text)

            return response.text

        except Exception as e:

            print(f"Attempt {attempt + 1} failed")
            print(e)

            time.sleep(5)

    return None