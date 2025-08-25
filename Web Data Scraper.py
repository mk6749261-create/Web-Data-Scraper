
import requests
from bs4 import BeautifulSoup
import csv

url = "https://www.bbc.com/news"
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    news_data = []

    # استخراج العناوين الرئيسية للأخبار من الصفحة
    headlines = soup.find_all("h2")
    for headline in headlines:
        title = headline.get_text(strip=True)
        if title:  # تجاهل العناوين الفارغة
            news_data.append([title])

    # حفظ النتائج في ملف CSV
    with open("bbc_news.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Headline"])
        writer.writerows(news_data)

    print("✅ Headlines saved to bbc_news.csv successfully!")

    # حفظ النتائج في ملف نصي أيضاً
    with open("bbc_news.txt", "w", encoding="utf-8") as txtfile:
        for row in news_data:
            txtfile.write(row[0] + "\n")

    print("✅ Headlines also saved to bbc_news.txt successfully!")
else:
    print("❌ Failed to fetch the page. Status code:", response.status_code)