import re
import requests
from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url):

    pattern = r"(?:v=|\/)([0-9A-Za-z_-]{11})"
    match = re.search(pattern, url)

    return match.group(1) if match else None


def get_video_title(video_id):

    try:

        url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={video_id}&format=json"

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return "Unknown Title"

        data = response.json()

        return data.get("title", "Unknown Title")

    except Exception:

        return "Unknown Title"


def get_transcript(url):

    video_id = extract_video_id(url)

    if not video_id:
        return None, None, "Invalid YouTube URL."


    try:

        api = YouTubeTranscriptApi()

        # THIS IS THE CORRECT METHOD FOR VERSION 1.2.4
        fetched_transcript = api.fetch(video_id)

        full_text = ""

        for entry in fetched_transcript:

            full_text += entry.text + " "

        if not full_text.strip():
            return None, None, "Transcript is empty."

        title = get_video_title(video_id)

        return title, full_text, None


    except Exception as e:

        error = str(e).lower()

        if "disabled" in error:
            return None, None, "Captions are disabled for this video."

        elif "no transcript" in error:
            return None, None, "No transcript available for this video."

        elif "unavailable" in error:
            return None, None, "Video unavailable or private."

        else:
            return None, None, f"Transcript error: {str(e)}"