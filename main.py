import requests
import pandas as pd
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt
import sys
sys.stdout.reconfigure(encoding='utf-8')


 
URL='https://books.toscrape.com/'
A=requests.get(URL)

Be=BeautifulSoup(A.text,'html.parser')
print(A.status_code)

booksName=Be.find_all('h3')
Price=Be.find_all('p',class_='price_color')
print(len(booksName))
print(len(Price))

book_list = []
price_list = []

for book in booksName:
    book_list.append(book.a["title"])

for price in Price:
    price_list.append(price.text.replace("£", ""))
   
print(len(book_list))
print(len(price_list))

df = pd.DataFrame({
    "Book Name": book_list,
    "Price": price_list
})
print(df)

ratings = Be.find_all("p", class_="star-rating")
rating_list = []
for rating in ratings:
    rating_list.append(rating["class"][1])


plt.bar(book_list, rating_list)

plt.title("Book Ratings")
plt.xlabel("Books")
plt.ylabel("Rating")
 
plt.xticks(rotation=90)
plt.savefig("chart.png")
plt.show()