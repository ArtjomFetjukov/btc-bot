import os
import requests

WEBHOOK = os.environ.get('DISCORD_WEBHOOK')
API_URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=eur"


def get_btc_price():
    try:
        resp = requests.get(API_URL, timeout=10)
        resp.raise_for_status()
        price = resp.json()["bitcoin"]["eur"]
        return price
    except requests.exceptions.Timeout:
        raise
    except Exception as e:
        raise


def send_to_discord(price):
    if not WEBHOOK:
        raise ValueError("DISCORD_WEBHOOK is not set")

    msg = {
        "content": f"**Bitcoin hind:** {price:,.2f} EUR",
        "username": "BTC Bot"
    }
    resp = requests.post(WEBHOOK, json=msg, timeout=10)
    resp.raise_for_status()


def main():
    price = get_btc_price()
    send_to_discord(price)


if __name__ == "__main__":
    main()
