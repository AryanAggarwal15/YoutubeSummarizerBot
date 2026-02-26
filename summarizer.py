import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def generate_summary(transcript):

    prompt = f"""
You are a YouTube video summarizer AI.

Provide output in this exact format:

🎥 Video Title:

📌 5 Key Points:
• Point 1
• Point 2
• Point 3
• Point 4
• Point 5

⏱ Important Timestamps:
• Timestamp - Topic

🧠 Core Takeaway:

Transcript:
{transcript}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content