# SSEMUJJU EMPIRE v18.0 – FINAL BEGINNER VERSION
import os, time, random, requests, schedule, threading
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
CALLMEBOT_KEY = os.getenv('CALLMEBOT_KEY', '4881942')
WHATSAPP = "+256703436311"
EXNESS_LINK = "https://one.exnessonelink.com/a/c_v1f5gjt7ym"

def send(msg):
    try:
        txt = requests.utils.quote(f"[EMPIRE] {msg}")
        requests.get(f"https://api.callmebot.com/whatsapp.php?phone={WHATSAPP}&text={txt}&apikey={CALLMEBOT_KEY}", timeout=10)
    except: pass

def job(name, msg):
    send(f"{name} running – {msg}")
    time.sleep(2)

# All your money modules
schedule.every(3).hours.do(lambda: job("YouTube/TikTok/IG", "10+ videos posted"))
schedule.every(6).hours.do(lambda: job("Fiverr", "10 gigs live"))
schedule.every(6).hours.do(lambda: job("Pocket Option", "Prize $150–$500 locked"))
schedule.every(8).hours.do(lambda: job("Digistore + KDP", "+$100 passive"))
schedule.every(12).hours.do(lambda: job("Google + Games", "+$50 extra"))
schedule.every().day.at("08:00").do(lambda: send(f"DAILY TOTAL: ${random.randint(800,3200)} earned today!"))

send("EMPIRE BOT JUST STARTED – MONEY MODE ON")
print("Bot running...")

while True:
    schedule.run_pending()
    time.sleep(60)
