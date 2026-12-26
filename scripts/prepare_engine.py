#!/usr/bin/env python3
import hashlib, urllib.request
from pathlib import Path
VERSION="2026.12.12"
EXPECTED="64dc23fcd1838b1c085d20b4e60c63add7d8847f93348f58f28dc91ddf9a07cf"
root=Path(__file__).resolve().parents[1];target=root/"app/src/main/assets/yt-dlp"
with urllib.request.urlopen("https://github.com/yt-dlp/yt-dlp/releases/download/"+VERSION+"/yt-dlp",timeout=60) as response:data=response.read()
assert hashlib.sha256(data).hexdigest()==EXPECTED,"Bundled engine checksum mismatch"
target.write_bytes(data)
print("Bundled yt-dlp",VERSION,"verified")
