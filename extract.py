import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def scrape_jiji_smartphones():
    url = "https://jiji.co.ke/mobile-phones"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    products = []
    ads = soup.find_all("div", class_="b-list-advert__gallery__item")

    for item in ads:
        title_tag = item.find("div", class_="b-advert-title-inner")
        title = title_tag.get_text(strip=True) if title_tag else "No Title"

        # Try different selectors for price
        price = None
        price_tag = item.find("div", class_="qa-advert-price")
        if not price_tag:
            price_tag = item.find("div", class_="b-advert-price")
        if price_tag:
            price = price_tag.get_text(strip=True)
        else:
            print("⚠️ Price not found for item:", title)

        products.append({
            "product_name": title,
            "price": price,
            "date_collected": datetime.now().strftime("%Y-%m-%d")
        })

    df = pd.DataFrame(products)
    df.to_csv("data/raw_listings.csv", index=False)
    return df

if __name__ == "__main__":
    df = scrape_jiji_smartphones()
    print(df.head(10))
