import os
from dotenv import load_dotenv
from groq import Groq


def main():
    load_dotenv()
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    if not GROQ_API_KEY :
        raise ValueError("GROQ_API_KEY is missing! Check your .env file.")

    client = Groq(api_key=GROQ_API_KEY)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": "Explain Agentic AI in very simple words."}
        ],
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()