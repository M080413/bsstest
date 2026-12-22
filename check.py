import json
import os
import urllib.request
from pathlib import Path

WEBHOOK_URL = os.environ["WEBHOOK_URL"]
USER_ID = os.environ["DISCORD_USER_ID"]
GROUP_ID = 5211428
SAVE_FILE = Path("last_count.txt")
HEADERS = {"User-Agent": "GroupPing/1.0", "Content-Type": "application/json"}


def request(url, data=None):
    req = urllib.request.Request(url, data=data, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.read()


group = json.loads(request(f"https://groups.roblox.com/v1/groups/{GROUP_ID}"))
count = group["memberCount"]
last = int(SAVE_FILE.read_text()) if SAVE_FILE.exists() else None

if last is not None and count > last:
    request(WEBHOOK_URL, json.dumps({
        "content": f"<@{USER_ID}> {group['name']} went up by {count - last}! "
                   f"Now {count:,} members.",
        "allowed_mentions": {"users": [USER_ID]},
    }).encode())

SAVE_FILE.write_text(str(count))
print("members:", count)
