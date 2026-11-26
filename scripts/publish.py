"""Envia ao YouTube os vídeos do plano aprovado, com horário de publicação."""
import json
import os
import sys

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload


def main(plan_path: str) -> None:
    with open(plan_path, encoding="utf-8") as f:
        plan = json.load(f)

    if plan.get("approved_by_user") is not True:
        sys.exit("Plano não aprovado: defina approved_by_user como true.")

    creds = Credentials(
        token=None,
        refresh_token=os.environ["YT_REFRESH_TOKEN"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.environ["YT_CLIENT_ID"],
        client_secret=os.environ["YT_CLIENT_SECRET"],
        scopes=["https://www.googleapis.com/auth/youtube.upload"],
    )
    youtube = build("youtube", "v3", credentials=creds)

    for post in plan["posts"]:
        if post.get("status") == "published":
            continue
        body = {
            "snippet": {
                "title": post["title"],
                "description": post["description"],
                "categoryId": "22",
            },
            # Vídeo com publishAt sobe privado e vira público no horário.
            "status": {
                "privacyStatus": "private",
                "publishAt": post["publish_at"],
                "selfDeclaredMadeForKids": False,
            },
        }
        media = MediaFileUpload(post["file"], mimetype="video/mp4", resumable=True)
        response = youtube.videos().insert(
            part="snippet,status", body=body, media_body=media
        ).execute()
        post["status"] = "published"
        post["video_id"] = response["id"]
        print(f"Enviado: {post['title']} -> {response['id']}")

    with open(plan_path, "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main(sys.argv[1])
