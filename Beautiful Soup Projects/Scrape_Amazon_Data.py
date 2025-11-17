from bs4 import BeautifulSoup
import requests
import pandas as pd

URL= "https://www.amazon.in/s?k=playstation+5&crid=2BWPMSX28H8EF&sprefix=playstation+%2Caps%2C318&ref=nb_sb_noss_2"

headers= {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36"
}

webpage= requests.get(URL, headers= headers)

# print(webpage.content)

soup = BeautifulSoup(webpage.content, "html.parser")

links = soup.find_all("a", attrs={"class":"a-link-normal s-line-clamp-2 s-link-style a-text-normal"})

# print(links[0].getText())

link= links[0].get("href")
product_list= "https://amazon.in" + link
# print(product_list)

new_webpage = requests.get(product_list, headers=headers)
# print(new_webpage)

new_soup = BeautifulSoup(new_webpage.content, "html.parser")
# print(new_soup)

title = new_soup.find("span", attrs={"id":"productTitle"}).text.strip()
print(title)

price = new_soup.find("span", attrs={"class":"a-price-whole"}).text.strip()
print(price)

rating = new_soup.find("span", attrs={"class":"a-icon-alt"}).text.strip()
print(rating)
