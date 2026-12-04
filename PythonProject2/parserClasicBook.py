import requests
from bs4 import BeautifulSoup
import pandas as pd

url = 'https://vbh24.by/catalog/dvernaya-furnitura/petli-dvernye/petli-dvernye-medos/'
response = requests.get(url)
if response.status_code == 200:
    print("Успешно получили страницу!")
else:
    print(f"Ошибка: {response.status_code}")

urll = 'https://vbh24.by/catalog/dvernaya-furnitura/petli-dvernye/petli-dvernye-medos/'
response = requests.get(urll)

html_content = response.text
soup = BeautifulSoup(html_content, 'html.parser')
jocker = []
title = soup.title.text
print(f"Заголовок страницы: {title}")

books = soup.find_all("div", class_="product-item")

#print(books)
for book in books:
    title = book.find("a", class_="product-item__name").text
    #name = book.meta[content]
    art = book.find(class_="prop__value").text
    price = book.b
    #price = float(price.replace('BYN', ''))
    #print(f"Название: {title}, Арт: {art}, Цена: {price}")

jocker.append({
    "Title": title,
    "Art": art,
    "Price": price
} )
print(jocker)

df = pd.DataFrame(jocker)
df.to_excel("jocker.xlsx", index=False)

print("Данные успешно сохранены в Excel файл")