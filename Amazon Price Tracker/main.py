import requests
import bs4
import time
import schedule
from datetime import datetime

products_list= ["B0C4TVHMR9","B0DLHDZ7FL","B0CXPXW4VY"]
base_url= "https://www.amazon.in"
url= "https://www.amazon.in/dp/"

user_agent= "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36"

headers= {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36"
}

base_response= requests.get(base_url,headers)
cookies= base_response.cookies

# print(base_response)

def track_prices():
    print(datetime.now())
    for prod in products_list:
        product_response= requests.get(url+prod, headers=headers, cookies=cookies)

        soup= bs4.BeautifulSoup(product_response.text, features="lxml")
        price_lines= soup.findAll(class_="a-price-whole")
        final_price= price_lines[0].getText()
        print(url + prod,final_price)

schedule.every(1).hours.do(track_prices)

while True:
    schedule.run_pending()
    time.sleep(1)