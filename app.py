import os
from dotenv import load_dotenv
import google.generativeai as genai
from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

print("API Key Loaded:", api_key is not None)

genai.configure(api_key=api_key)


PROMPT = """
You are an expert YouTube video summarizer.

Read the transcript carefully and provide:

1. A concise summary (150-200 words)
2. Key takeaways in bullet points
3. Important concepts discussed
4. Final conclusion

Transcript:
"""


def get_video_id(url):
    print("Step 1: Getting video ID...")
    query = parse_qs(urlparse(url).query)
    return query.get("v", [None])[0]

def get_transcript(video_url):
    print("Step 1: Getting transcript...")
    video_id = get_video_id(video_url)

    if not video_id:
        raise ValueError("Invalid YouTube URL")

    api = YouTubeTranscriptApi()

    transcript = api.fetch(video_id)
    print("Step 2: Transcribing...")

    transcript_text = " ".join(
        snippet.text for snippet in transcript
    )
    print("Step 3: Done!")

    return transcript_text

def summarize_video(transcript):

    model = genai.GenerativeModel("gemini-flash-latest")
    print("Step 4: Summarizing...")
    response = model.generate_content(
        PROMPT + transcript
    )
    print("Step 5: Done!")

    return response.text

# youtube_url = input("")

transcript = get_transcript("https://www.youtube.com/watch?v=6M5VXKLf4D4")

summary = summarize_video(transcript)

print(summary)