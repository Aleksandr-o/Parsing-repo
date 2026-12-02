import requests
from bs4 import BeautifulSoup
from openpyxl.chart import title

url = 'https://books.toscrape.com/'
response = requests.get(url)
if response.status_code == 200:
    print("Успешно получили страницу!")
else:
    print(f"Ошибка: {response.status_code}")

urll = 'https://books.toscrape.com/catalogue/category/books/travel_2/index.html'
response = requests.get(urll)

html_content = response.text
soup = BeautifulSoup(html_content, 'html.parser')

title = soup.title.text
print(f"Заголовок страницы: {title}")
