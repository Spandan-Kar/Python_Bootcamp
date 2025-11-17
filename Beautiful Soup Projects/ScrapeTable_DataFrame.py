from bs4 import BeautifulSoup
import requests
import pandas as pd

URL = "https://gcoins.net/en/catalog/view/45518"

response = requests.get(URL)

soup = BeautifulSoup(response.text,"html.parser")

table = soup.find("table",attrs={"class":"subs noBorders evenRows"})
table_rows = table.find_all("tr")

#print(table_rows) This is not Java

data = []

for row in table_rows:
    row_data = []
    for cell in row.find_all("td"):
        row_data.append(cell.text)

    data.append(row_data)


df = pd.DataFrame(data)

print(df)

