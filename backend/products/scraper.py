import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0"
}

def get_amazon_price(url):
    try:
        page = requests.get(url, headers=headers)
        soup = BeautifulSoup(page.content, "html.parser")

        price = soup.select_one(".a-price .a-offscreen")

        if price:
            return price.text.replace("₹", "").replace(",", "")
        else:
            return "Unavailable"

    except:
        return "Unavailable"
def get_flipkart_price(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0",
            "Accept-Language": "en-US,en;q=0.9"
        }

        page = requests.get(url, headers=headers)
        soup = BeautifulSoup(page.content, "html.parser")

        # 👇 Add this line here
        print(soup.title)

        price = (
            soup.select_one("._30jeq3._16Jk6d") or
            soup.select_one("._30jeq3") or
            soup.select_one("._Nx9bqj")
        )

        if price:
            return price.text.replace("₹", "").replace(",", "")
        else:
            return "Unavailable"

    except Exception as e:
        print("Flipkart error:", e)
        return "Unavailable"