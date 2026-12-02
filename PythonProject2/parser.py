import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. Указываем адрес страницы, с которой собираем данные
url = "https://books.toscrape.com"

# 2. Скачиваем HTML-код страницы (притворяемся обычным браузером через User-Agent)
headers = {"User-Agent": "Google Chrome/158.0.8127.36"}
response = requests.get(url, headers=headers)
response.encoding = 'utf-8'  # Чтобы кириллица (если будет) отображалась корректно

# 3. Передаем код в BeautifulSoup для поиска элементов
soup = BeautifulSoup(response.text, 'html.parser')

# 4. Находим все карточки товаров на странице
cards = soup.find_all('article', class_='product_pod')

data = []

# 5. Проходим по каждой карточке и достаем название и цену
for card in cards:
    # Достаем название из атрибута title у ссылки внутри h3
    title = card.h3.a['title']

    # Достаем текст цены и убираем лишний символ валюты '£'
    price_text = card.find('p', class_='price_color').text
    price = float(price_text.replace('£', ''))

    data.append({
        'Название товара': title,
        'Цена': price
    } )
    print(data)

# 6. Сохраняем собранный список в Excel-таблицу
df = pd.DataFrame(data)
df.to_excel('parsed_prices.xlsx', index=False)

print(f"Успешно собрано товаров: {len(data)}. Файл parsed_prices.xlsx готов!")
