import requests
import os
from dotenv import load_dotenv
from pyrobale import *
from datetime import datetime


# ===== BOT CONFIGURATIONS =====

load_dotenv()

token = os.getenv("TOKEN")

if token:
    print("Successfully loaded API token.")
else:
    print("Error: MY_API_TOKEN not found. Make sure it's set in your .env file.")

TOKEN = token

app = Client(TOKEN)

# ===== API(s) =====
url = 'https://apiv2.nobitex.ir/v3/orderbook/'

# ===== START =====
@app.on_command("start")
async def start(message: Message):
    await message.reply(f"""سلام {message.user.first_name}!
                        
                        من یک بات برای اطلاع از قیمت ارزها و دارایی‌ها (مثل دلار، طلا، بیت‌کوین) هستم.
                        برای یادگیری دستوراتم از /help استفاده کن.""")

# ===== HELP COMMAND =====
@app.on_command("help")
async def help(message: Message):
    await message.reply("""لیست کامل دستورات:

[قیمت](send:قیمت)
[نرخ](send:نرخ)
[چند](send:چند) 
[چنده](send:چنده)
                        [نرخ ارز](send:نرخ ارز)

تنظیمات بیشتر: بزودی""")
    

# ===== PRICE SENDING CODE =====
keywords = ["قیمت", "نرخ", "چند", "نرخ ارز", "چنده"]
@app.on_message()
async def send_price(message: Message):
    paxg_price = float(requests.get(url+'PAXGUSDT').json()["lastTradePrice"])
    btc_price = float(requests.get(url+'BTCUSDT').json()["lastTradePrice"])
    usdt_price = float(requests.get(url+'USDTIRT').json()["lastTradePrice"])
    now = f"{datetime.now().hour}:{datetime.now().minute}:{datetime.now().second}"

    if message.text in keywords:
        await message.reply(f""" نرخ‌ها در این لحظه ({now})
                            
قیمت دلار (USDT): {format(round(usdt_price/10), ",")} تومان
قیمت طلای جهانی (PAXG): {format(round(paxg_price), ",")} دلار
قیمت بیت‌کوین: {format(round(btc_price), ",")} دلار
""")






app.run()

print("STARTED")