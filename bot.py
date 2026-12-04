import requests

BOT_TOKEN = "9176783401:AAFwj9tinBxkMqlroh5GZ3Z0Brl1MDOchXw"
CHANNEL_ID = "@F_IUI"


def get_ton_price():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=the-open-network&vs_currencies=usd"
    res = requests.get(url, timeout=15)
    res.raise_for_status()
    data = res.json()
    return data["the-open-network"]["usd"]


def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHANNEL_ID,
        "text": text,
    }
    res = requests.post(url, json=payload, timeout=15)
    res.raise_for_status()


def main():
    price = get_ton_price()
    message = f"💎 سعر عملة TON الآن: ${price}"
    send_telegram_message(message)


if __name__ == "__main__":
    main()
