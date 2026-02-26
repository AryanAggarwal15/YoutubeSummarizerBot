from transcript import get_transcript
import json


def summarize_youtube(url):

    transcript, error = get_transcript(url)

    if error:
        return error

    prompt = f"""
Summarize this YouTube transcript in structured format:

🎥 Video Title:

📌 5 Key Points:

⏱ Important Timestamps:

🧠 Core Takeaway:

Transcript:
{transcript}
"""

    return prompt


if __name__ == "__main__":

    url = input("Enter YouTube URL: ")

    result = summarize_youtube(url)

    print(result)