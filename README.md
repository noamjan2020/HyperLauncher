# YouTube Automation Pipeline

This project automates the process of generating video metadata and uploading videos to YouTube.

## Features

- **Metadata Generation:** Uses Google's Gemini 1.5 Flash model to generate catchy titles, descriptions, and tags based on a provided topic.
- **Resumable Uploads:** Handles large video files and transient network errors using YouTube's resumable upload protocol with exponential backoff.
- **CLI Interface:** Easy to use command-line interface for triggering the full workflow.
- **Flexible Configuration:** Customizable through environment variables and CLI arguments.

## Setup

1. **Clone the repository.**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure environment variables:**
   - Copy `env.example` to `.env`.
   - Fill in your `GOOGLE_API_KEY` (from Google AI Studio).
   - Provide your YouTube API credentials.
4. **YouTube API Credentials:**
   - Obtain `client_secrets.json` from the Google Cloud Console.
   - Place it in the project root or specify its path in `.env`.
5. **Prepare Videos:**
   - Create a `videos/` directory and place your `.mp4` files there.

## Usage

Run the automation pipeline with a single command:

```bash
python main.py --topic "AI Coding"
```

### Options

- `--topic`: (Required) The topic for metadata generation.
- `--video`: Path to a specific video file. Defaults to the latest `.mp4` in `./videos/`.
- `--review`: Flag to review and approve generated metadata before uploading.
- `--privacy`: Set video privacy (`public`, `private`, `unlisted`).
- `--category`: YouTube category ID (default: 28 for Science & Technology).
- `--for-kids`: Flag to mark the video as "made for kids".

## Testing

Run unit tests using `pytest`:

```bash
PYTHONPATH=. pytest
```
