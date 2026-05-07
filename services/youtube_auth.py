import os
import google.oauth2.credentials
import google_auth_oauthlib.flow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request
import pickle

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

def get_youtube_client():
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists('token.json'):
        with open('token.json', 'rb') as token:
            creds = pickle.load(token)

    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            secrets_path = os.getenv('YOUTUBE_SECRETS_PATH', 'client_secrets.json')
            flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
                secrets_path, SCOPES)
            # Use run_local_server with open_browser=False for remote environment
            creds = flow.run_local_server(port=0, open_browser=False)

        # Save the credentials for the next run
        with open('token.json', 'wb') as token:
            pickle.dump(creds, token)

    return build('youtube', 'v3', credentials=creds)
