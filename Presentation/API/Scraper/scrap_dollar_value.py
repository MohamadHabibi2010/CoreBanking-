import requests
from bs4 import BeautifulSoup

url = "https://www.tgju.org/"

def scraping_dollar_value():
    request = requests.get(url)

    soup = BeautifulSoup(request.content, 'html.parser')

    dollar_tag = soup.select_one("#l-price_dollar_rl > span.info-value > span")

    dollar_value = int(dollar_tag.text.replace(',', ''))
    return dollar_value

