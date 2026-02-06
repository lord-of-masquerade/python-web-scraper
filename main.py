import requests
from bs4 import BeautifulSoup

def scrape_quotes(url):
    response = requests.get(url)

    soup=BeautifulSoup(response.text, 'html.parser')
    quotes=soup.find_all('span', class_='text')
    authors=soup.find_all('small', class_='author')

    for quote, author in zip(quotes[:3], authors[:3]):
        print(f'"{quote.text}"')
        print(f"- {author.text}\n")
#if __name__ == "__main__":
url=input("Enter the URL of the Quotes page:")
scrape_quotes(url)