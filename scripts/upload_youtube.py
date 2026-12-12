import os, json, sys
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

required=["YT_CLIENT_ID","YT_CLIENT_SECRET","YT_REFRESH_TOKEN"]
missing=[x for x in required if not os.getenv(x)]
if missing:
    raise SystemExit("Missing GitHub Environment secrets: "+", ".join(missing))
with open("public/episode.json",encoding="utf-8") as f:
    episode=json.load(f)
video="output/episode.mp4"
if not os.path.exists(video):
    raise SystemExit("Preview MP4 not found. Generate a preview first.")
creds=Credentials(
    None,
    refresh_token=os.environ["YT_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YT_CLIENT_ID"],
    client_secret=os.environ["YT_CLIENT_SECRET"],
    scopes=["https://www.googleapis.com/auth/youtube.upload"]
)
youtube=build("youtube","v3",credentials=creds)
body={"snippet":{"title":episode.get("title","JARVIS Shorts")[:100],
                 "description":episode.get("description","")+"\\n\\nSources:\\n"+"\\n".join(episode.get("sources",[])),
                 "categoryId":"27"},
      "status":{"privacyStatus":"private","selfDeclaredMadeForKids":False}}
media=MediaFileUpload(video,mimetype="video/mp4",resumable=True)
result=youtube.videos().insert(part="snippet,status",body=body,media_body=media).execute()
print("Uploaded privately. Video ID:",result.get("id"))
