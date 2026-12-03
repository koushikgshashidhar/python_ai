import os
from urllib.parse import urlparse

from openai import OpenAI
from dotenv import load_dotenv
from scraper import fetch_website_contents

load_dotenv()          # <-- this reads your .env file
client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

PERSONALITY_PROMPTS = {
    "😊 Friendly": "Be warm, clear, and encouraging.",
    "😏 Snarky": "Be playfully witty, but keep the summary useful and respectful.",
    "🧒 Explain like I'm 5": "Use very simple words and a gentle, familiar analogy.",
    "💼 Professional": "Use a concise, polished, businesslike tone.",
}


def summarize(content_or_url, personality="😊 Friendly"):
    content = content_or_url.strip()
    if not content:
        raise ValueError("Paste some text or enter a website URL to summarize.")
    if personality not in PERSONALITY_PROMPTS:
        raise ValueError(f"Unknown summary style: {personality}")

    candidate_url = content if "://" in content else f"https://{content}"
    parsed_url = urlparse(candidate_url)
    if not any(character.isspace() for character in content) and "." in parsed_url.netloc:
        content = fetch_website_contents(candidate_url)

    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=[
            {
                "role": "system",
                "content": (
                    "Summarize the provided source accurately. Focus on the main "
                    "idea and the most useful supporting details. Do not invent "
                    "facts. Format the result in clear Markdown. "
                    f"{PERSONALITY_PROMPTS[personality]}"
                ),
            },
            {"role": "user", "content": f"Summarize this source:\n\n{content}"},
        ],
    )
    summary = response.choices[0].message.content
    if not summary:
        raise RuntimeError("The model returned an empty summary.")
    return summary