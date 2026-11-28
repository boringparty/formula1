import json
import os
import sys
import urllib.request

URL = "https://livetiming.formula1.com/static/SessionInfo.json"
FINISHED = {"Finished", "Finalised"}


def main():
    request = urllib.request.Request(
        URL,
        headers={
            "User-Agent": "F1-Pool-Session-Trigger/1.0",
            "Cache-Control": "no-cache",
        },
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        session = json.load(response)

    key = str(session["Key"])
    status = session.get("SessionStatus", "")
    name = session.get("Name", "")
    meeting = session.get("Meeting", {}).get("Name", "")
    previous = os.environ.get("LAST_SESSION_KEY", "")

    should_run = status in FINISHED and key != previous

    print(f"{meeting} — {name} | {key} | {status}")
    print(f"Trigger: {should_run}")

    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"session_key={key}\n")
        output.write(f"run={'true' if should_run else 'false'}\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Session check failed: {exc}", file=sys.stderr)
        sys.exit(1)
