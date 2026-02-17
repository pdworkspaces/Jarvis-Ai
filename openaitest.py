"""
Secure OpenAI code - Python 3.12
Compatible with openai v1+
"""

import os
from openai import OpenAI

# API key environment variable se aayegi
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_resignation_email():
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input="Write a professional resignation email to my boss."
        )

        print("\n📝 Generated Email:\n")
        print(response.output_text)

    except Exception as e:
        print(f"❌ Error: {str(e)}")


if __name__ == "__main__":
    generate_resignation_email()
