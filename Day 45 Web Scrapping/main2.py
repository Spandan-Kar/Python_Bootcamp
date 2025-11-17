from bs4 import BeautifulSoup
import lxml
import requests

response= requests.get("https://appbrewery.github.io/news.ycombinator.com/")

yc_web_page= response.text

soup= BeautifulSoup(yc_web_page, "html.parser")

print(soup.title)

# article_tag= soup.find_all(name="a", class_="storylink")
# print(article_tag)

#print(article_tag.getText())

# article_link= article_tag.get("href")
# print(article_link)

# article_upvote= article_tag.find_all(name="span", class_="score")
# print(article_upvote)


articles= soup.find_all(name="a", class_="storylink")
article_texts= []
article_links= []

for article_tag in articles:
    text= article_tag.getText()
    article_texts.append(text)
    link= article_tag.get("href")
    article_links.append(link)

article_upvotes= [int(score.getText().split()[0]) for score in soup.find_all(name="span", class_="score")]

largest_upvote= max(article_upvotes)
print(largest_upvote)

print(article_upvotes.index(largest_upvote))

print(article_texts)
print(article_links)
print(article_upvotes)