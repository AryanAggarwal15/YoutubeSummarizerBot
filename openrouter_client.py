import requests
import os
from dotenv import load_dotenv

# load environment variables
load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


# GENERATE SUMMARY
def generate_summary(title, transcript, language="en"):

    # limit transcript length to prevent overload
    transcript = transcript[:12000]


    # language-specific instructions and fallback
    if language == "hi":

        fallback_message = "सारांश बनाने में समस्या हुई। कृपया पुनः प्रयास करें।"

        prompt = f"""
आप एक YouTube वीडियो सहायक हैं।

नीचे दिए गए transcript के आधार पर summary बनाएं।

सख्त नियम:

इसी format में output दें:

🎥 Video Title:
वीडियो का शीर्षक

📌 Key Points:
• बिंदु 1
• बिंदु 2
• बिंदु 3
• बिंदु 4
• बिंदु 5

⏱ Important Timestamps:
• Timestamp - विवरण

🧠 Core Takeaway:
मुख्य निष्कर्ष

सभी उत्तर हिंदी में दें।

Video Title: {title}

Transcript:
{transcript}
"""

    else:

        fallback_message = "Error generating summary. Please try again."

        prompt = f"""
You are a YouTube video assistant.

Create summary using STRICT format below:

🎥 Video Title:
Video title

📌 Key Points:
• Point 1
• Point 2
• Point 3
• Point 4
• Point 5

⏱ Important Timestamps:
• Timestamp - explanation

🧠 Core Takeaway:
Main takeaway

Answer ONLY using transcript.

Video Title: {title}

Transcript:
{transcript}
"""


    try:

        response = requests.post(
            OPENROUTER_URL,
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openrouter/auto",
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.3
            },
            timeout=60
        )


        if response.status_code != 200:
            return fallback_message


        data = response.json()


        if "choices" not in data:
            return fallback_message


        return data["choices"][0]["message"]["content"]


    except Exception:

        return fallback_message


# GENERATE ANSWER
def generate_answer(question, transcript, language="en"):

    transcript = transcript[:12000]


    # language-specific fallback and prompt
    if language == "hi":

        fallback_message = "यह जानकारी वीडियो में उपलब्ध नहीं है।"

        prompt = f"""
आप एक YouTube वीडियो सहायक हैं।

सख्त नियम:

• केवल transcript से उत्तर दें
• अनुमान न लगाएं
• यदि उत्तर transcript में नहीं है तो EXACTLY यह उत्तर दें:

यह जानकारी वीडियो में उपलब्ध नहीं है।

Transcript:
{transcript}

Question:
{question}
"""

    else:

        fallback_message = "This information is not available in the video."

        prompt = f"""
You are a YouTube video assistant.

STRICT RULES:

• Answer ONLY using transcript
• DO NOT guess
• DO NOT hallucinate
• If answer is NOT present, reply EXACTLY:

This information is not available in the video.

Transcript:
{transcript}

Question:
{question}
"""


    try:

        response = requests.post(
            OPENROUTER_URL,
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openrouter/auto",
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0
            },
            timeout=60
        )


        if response.status_code != 200:
            return fallback_message


        data = response.json()


        if "choices" not in data:
            return fallback_message


        return data["choices"][0]["message"]["content"]


    except Exception:

        return fallback_message