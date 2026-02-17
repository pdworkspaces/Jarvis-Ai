"""
Fixed OpenAI code - Python 3.12
Compatible with openai v1+
"""

from openai import OpenAI

client = OpenAI(api_key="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")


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
