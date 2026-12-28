import os
import random
import requests
import datetime

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@ProfileGallery_FA"

STYLES = {
    "کلاسیک": ["classic portrait", "vintage portrait"],
    "غمگین": ["sad aesthetic portrait", "melancholy portrait"],
    "دارک": ["dark aesthetic portrait", "dark portrait"],
    "سلطنتی": ["royal portrait", "luxury portrait"],
    "مینیمال": ["minimalist portrait", "minimal aesthetic"],
    "هنری": ["artistic portrait", "abstract portrait"],
    "طبیعت": ["nature aesthetic portrait"],
    "انیمه": ["anime avatar"],
}

style = random.choice(list(STYLES.keys()))
query = random.choice(STYLES[style])

url = "https://commons.wikimedia.org/w/api.php"

params = {
    "action": "query",
    "generator": "search",
    "gsrsearch": query + " filetype:bitmap",
    "gsrnamespace": 6,
    "gsrlimit": 30,
    "prop": "imageinfo",
    "iiprop": "url",
    "iiurlwidth": 900,
    "format": "json"
}

response = requests.get(url, params=params, timeout=30)
pages = response.json().get("query", {}).get("pages", {})

images = [
    p["imageinfo"][0].get("thumburl")
    for p in pages.values()
    if p.get("imageinfo")
    and p["imageinfo"][0].get("thumburl")
]

if not images:
    raise Exception("عکسی پیدا نشد")

photo = random.choice(images)

caption = (
    f"🖤 عکس پروفایل جدید\n\n"
    f"🎨 سبک: {style}\n"
    f"📅 {datetime.date.today()}\n\n"
    f"@ProfileGallery_FA"
)

send_url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"

result = requests.post(
    send_url,
    data={"chat_id": CHANNEL, "photo": photo, "caption": caption},
    timeout=60
)

result.raise_for_status()
print("Photo published successfully")
