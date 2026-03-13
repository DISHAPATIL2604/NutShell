from groq import Groq
import os

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is not set in environment variables")

client = Groq(api_key=api_key)


def summarize_text(text, length="medium"):

    # Length mapping
    length_map = {
        "short": "3-4 sentences",
        "medium": "6-8 sentences",
        "detailed": "10-12 sentences"
    }

    summary_length = length_map.get(length, "6-8 sentences")

    prompt = f"""
You are an AI assistant that summarizes text clearly and concisely.

Summarize the text below in {summary_length}.
Extract the key points and maintain the original meaning.

TEXT:
{text}

Return a clean, readable summary.
"""

    try:
        response = client.chat.completions.create(
            model="llama3-8b-8192",   # updated working model
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.4,
            max_tokens=500
        )

        summary = response.choices[0].message.content.strip()

        return summary

    except Exception as e:
        return f"Error generating summary: {str(e)}"
