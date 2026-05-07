import os
import argparse
import glob
from dotenv import load_dotenv
from services.youtube_auth import get_youtube_client
from core.generator import generate_metadata
from uploader import upload_video

def get_latest_video(directory='./videos/'):
    files = glob.glob(os.path.join(directory, '*.mp4'))
    if not files:
        return None
    return max(files, key=os.path.getmtime)

def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description='YouTube Automation Pipeline')
    parser.add_argument('--topic', type=str, required=True, help='Topic for the video metadata generation')
    parser.add_argument('--video', type=str, help='Path to the video file. Defaults to the latest .mp4 in ./videos/')
    parser.add_argument('--review', action='store_true', help='Review the generated metadata before uploading')
    parser.add_argument('--privacy', type=str, default=os.getenv('DEFAULT_PRIVACY', 'private'), help='Video privacy status')
    parser.add_argument('--category', type=str, default=os.getenv('DEFAULT_CATEGORY', '28'), help='YouTube category ID')
    parser.add_argument('--for-kids', action='store_true', default=os.getenv('IS_MADE_FOR_KIDS', 'false').lower() == 'true', help='Declare if the video is made for kids')

    args = parser.parse_args()

    # 1. Video Selection
    video_path = args.video
    if not video_path:
        video_path = get_latest_video()
        if not video_path:
            print("Error: No video file specified and no .mp4 files found in ./videos/")
            return

    if not os.path.exists(video_path):
        print(f"Error: Video file not found: {video_path}")
        return

    print(f"Using video: {video_path}")

    # 2. Metadata Generation
    print(f"Generating metadata for topic: {args.topic}...")
    metadata = generate_metadata(args.topic)

    print("\nGenerated Metadata:")
    print(f"Title: {metadata.get('title')}")
    print(f"Description: {metadata.get('description')}")
    print(f"Tags: {', '.join(metadata.get('tags', []))}")

    # 3. Review (Optional)
    if args.review:
        confirm = input("\nDo you want to proceed with the upload? (y/n): ")
        if confirm.lower() != 'y':
            print("Upload cancelled.")
            return

    # 4. Authentication and Upload
    print("\nAuthenticating with YouTube...")
    try:
        youtube = get_youtube_client()
        print("Uploading to YouTube...")
        upload_video(
            youtube,
            video_path,
            metadata,
            privacy_status=args.privacy,
            category_id=args.category,
            for_kids=args.for_kids
        )
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    main()
