#!/usr/bin/env python3
"""Generate today's social images directly to web/public/social/generated (pure stdlib)."""
import base64, json, os, sys, time, urllib.request
from pathlib import Path

API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"
MODEL = "gemini-2.5-flash-image"
DEST = Path("/Applications/XAMPP/xamppfiles/htdocs/Sites/ticketscan/web/public/social/generated")
KEY = os.environ["GOOGLE_AI_API_KEY"]

JOBS = [
    ("2026-06-30-twitter-worldcup-knockout", "16:9",
     "A large modern outdoor NFL stadium exterior at golden hour during an international soccer tournament, colorful national team flags and banners draped across the facade, fans in colorful jerseys walking toward the entrance gates. Warm evening sunlight raking across the crowd, shallow depth of field on the gates. Captured with Sony A7R IV, 24mm wide-angle lens at f/2.8. Sports editorial photography for an international sports magazine."),
    ("2026-06-30-threads-worldcup-knockout", "1:1",
     "A packed soccer stadium interior during a night match, floodlights blazing over a green pitch, tens of thousands of fans waving national team flags in the stands. View from the upper deck looking toward the field, shallow depth of field on the crowd. Captured with Sony A7R IV, 35mm lens at f/2.8. Sports editorial photography for a World Cup program."),
    ("2026-06-30-instagram-worldcup-knockout", "1:1",
     "An aerial perspective of a massive stadium packed with fans at a knockout-round soccer match, colorful fan sections creating flag displays, the pitch lit by stadium floodlights at dusk, the city skyline visible beyond. Captured with Canon EOS R5, 50mm telephoto lens at f/2.8. Sports editorial photography for a magazine."),
    ("2026-06-30-twitter-showday-drops", "16:9",
     "A clean social media tip card on dark navy (#0a1628) background with the text 'CHECK SHOWDAY' in bold white sans-serif, centered and large, a small downward-pointing green (#22c55e) price arrow below. Minimal flat design, no photography, green accent elements. Commercial graphic for a ticket comparison app."),
    ("2026-06-30-twitter-platform-spread", "16:9",
     "A minimal data comparison card on dark navy (#0a1628) background. Three vertical price tags arranged side by side in clean white sans-serif, each showing a different price, with small platform labels underneath in muted gray. A green (#22c55e) checkmark highlight on the lowest price tag. No photography, flat commercial design for social media."),
]

def gen(prompt, ratio):
    url = f"{API_BASE}/{MODEL}:generateContent?key={KEY}"
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["IMAGE"],
            "imageConfig": {"aspectRatio": ratio, "imageSize": "2K"},
        },
    }
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.load(r)
    for part in data["candidates"][0]["content"]["parts"]:
        if "inlineData" in part:
            return base64.b64decode(part["inlineData"]["data"])
    raise RuntimeError("no image in response")

DEST.mkdir(parents=True, exist_ok=True)
for jid, ratio, prompt in JOBS:
    ok = False
    for attempt in range(2):
        try:
            img = gen(prompt, ratio)
            (DEST / f"{jid}.png").write_bytes(img)
            print(f"OK  {jid} ({len(img)//1024}KB)")
            ok = True
            break
        except Exception as e:
            print(f"  retry {jid}: {e}", file=sys.stderr)
            time.sleep(3)
    if not ok:
        print(f"FAIL {jid}")
