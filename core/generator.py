import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

def generate_metadata(topic):
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment variables")

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')

    prompt = f"""
    Generate YouTube video metadata for a video about: "{topic}".
    Return the response ONLY as a JSON object with the following keys:
    "title": A catchy, SEO-optimized title.
    "description": An engaging description including relevant keywords.
    "tags": A list of up to 10 relevant tags.

    Example format:
    {{
        "title": "Example Title",
        "description": "Example description...",
        "tags": ["tag1", "tag2"]
    }}
    """

    response = model.generate_content(
        prompt,
        generation_config=genai.types.GenerationConfig(
            response_mime_type="application/json",
        ),
    )

    try:
        metadata = json.loads(response.text)
        return metadata
    except json.JSONDecodeError as e:
        print(f"Error parsing Gemini response: {response.text}")
        raise e
