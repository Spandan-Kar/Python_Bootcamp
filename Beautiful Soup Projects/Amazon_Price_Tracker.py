import requests
from bs4 import BeautifulSoup


URL = "https://www.amazon.in/Sony-ILCE-7M3-Full-Frame-Mirrorless-Interchangeable/dp/B07CJ7NJHG/ref=sr_1_3?crid=A8FYBZY6VFXB&dib=eyJ2IjoiMSJ9.LkCJj2nmVTjGi90C03T0UkW5SZHg_W8ifOazmBoa6b9jU33M1GUzaOykKt7MfRFfsfASMOuzCe1N6yj1-ydNUIzpEmHpnU2Tpv20JtLav7ebTFCVQOj5dFclIXsgEGDoBzjBwfan-8Tiex2euQArgZrlPnBSTSoIi3RslfaiUeyWzFqJcw1xBDoybrqxmK9M-SRRibCMrjAzUCvWgBn08Mr6SIM5s3BXDwZKmtxPsXk.8ns6bo37H0MHozKWSoQFwkwEox1cT-RIkqigpjwlZ-8&dib_tag=se&keywords=sony%2Balpha%2B7m3&nsdOptOutParam=true&qid=1737905834&sprefix=sony%2Balpha%2B7m%2Caps%2C276&sr=8-3&th=1"

headers= {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36"
}

page = requests.get(URL, headers = headers)

soup = BeautifulSoup(page.content, "html.parser")

# print(soup.prettify())

def check_price():
    title = soup.find(id="productTitle").getText().strip()
    print(title)

    price = soup.find(class_="a-price-whole").getText()
    print(price)

    if price < 100000:
        print("Price has dropped.")