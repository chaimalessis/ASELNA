"""Check API authentication and model access without generating text."""
import os
import sys
import urllib.error
import urllib.request
from urllib.parse import quote

def main():
    key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not key:
        print("OPENAI_API_KEY is missing. Set it in this PowerShell window first.")
        return 1
    model = os.environ.get("OPENAI_MODEL", "gpt-4.1-mini")
    request = urllib.request.Request(
        "https://api.openai.com/v1/models/" + quote(model, safe=""),
        headers={"Authorization": "Bearer " + key},
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            if response.status == 200:
                print("Key accepted. Model metadata is accessible.")
                return 0
    except urllib.error.HTTPError as error:
        messages = {
            401: "Authentication failed. Check or replace your key.",
            403: "Access denied. Check project permissions.",
            404: "Model not found or not available to this project.",
            429: "Rate limited. Try again later.",
        }
        print(messages.get(error.code, "OpenAI returned HTTP " + str(error.code)))
        return 1
    except (urllib.error.URLError, TimeoutError, ValueError):
        print("Could not connect. Check your internet connection and try again.")
        return 1
    return 1

if __name__ == "__main__":
    sys.exit(main())
