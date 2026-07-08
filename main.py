"""Minimal FaceSeek face search API client."""
import os
import sys
import requests

API = os.environ.get("FACESEEK_API_BASE", "https://api.faceseek.online")


def face_search(image_path, api_key):
    """Reverse face search an image. Returns a list of {source_url, score, ...}."""
    with open(image_path, "rb") as f:
        resp = requests.post(
            f"{API}/v1/api/search",
            headers={"X-API-Key": api_key},
            files={"file": f},
            timeout=120,
        )
    resp.raise_for_status()
    return resp.json().get("results", [])


def main():
    key = os.environ.get("FACESEEK_API_KEY")
    if not key:
        sys.exit("Set FACESEEK_API_KEY (get one free at https://www.faceseek.online)")
    if len(sys.argv) < 2:
        sys.exit(f"Usage: python {os.path.basename(sys.argv[0])} <image.jpg>")

    matches = face_search(sys.argv[1], key)
    print(f"Found {len(matches)} match(es):")
    for m in matches:
        score = m.get("score")
        print(f"  {m.get('source_url', '(source hidden — premium)')}  score={score}")
    print(f"\nYour face appears on {len(matches)} public source(s). Review each to request removals.")


if __name__ == "__main__":
    main()
