from assets import text
from dotenv import load_dotenv, find_dotenv
from khayyam import JalaliDatetime
import os, requests

load_dotenv(find_dotenv())


API_KEY = os.getenv("CG_API_KEY")  # from coingecko
API = {
    "nobitex": "https://apiv2.nobitex.ir/v3/orderbook/",  # for USDT/IRT price
    "goldprice.dev": "https://api.goldprice.dev/v1/prices?symbol=XAU-USD-SPOT",  # for gold price
    "coingecko": f"https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids=bitcoin&x_cg_demo_api_key={API_KEY}",  # for crypto prices
}


def get_date_and_time():
    persian_numbers = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
    now = JalaliDatetime.now()
    date = now.strftime("%A %d %B %Y").translate(persian_numbers)
    time = now.strftime("%H:%M").translate(persian_numbers)
    return date, time


def get_prices():
    try:
        usd_data = requests.get(API["nobitex"] + "USDTIRT", timeout=50).json()[
            "lastTradePrice"
        ]
        usd_price = f"{int(int(usd_data)/10):,}"
    except Exception as e:
        print(e)
        usd_data = "0"
        usd_price = "error"

    bitcoin_data = requests.get(API["coingecko"]).json()["bitcoin"]["usd"]
    bitcoin_price = f"{bitcoin_data:,}"

    bitcoin_in_tomans = int(float(bitcoin_data) * float(usd_data) / 10)

    gold_data = requests.get(API["goldprice.dev"]).json()["symbols"][0]["price"]
    gold_price = f"{float(gold_data):,}"

    gold_18k_in_tomans = float(gold_data) / 31.1035 * 3 / 4 * float(usd_data) / 10
    gold_in_tomans = format(int(gold_18k_in_tomans), ",")

    date, time = get_date_and_time()

    prompt = text["prices"].format(
        date=date,
        time=time,
        usd_price=usd_price,
        bitcoin_price=bitcoin_price,
        bitcoin_in_tomans=bitcoin_in_tomans,
        gold_price=gold_price,
        gold_in_tomans=gold_in_tomans,
    )

    return prompt