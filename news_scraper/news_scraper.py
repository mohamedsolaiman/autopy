"""
AutoPy - News Scraper
Author: Mohamed Solaiman
Description: Scrapes the latest news headlines from inshorts.com
and saves them to text, CSV, and Word document formats.
Built while learning web scraping with BeautifulSoup.
"""


import requests
from bs4 import BeautifulSoup
from datetime import date as date_module
from docx import Document
import pandas as pd


def fetch_latest_news():
    """Scrape news from inshorts and return structured data."""
    today = date_module.date.today()

    print("[AutoPy] Fetching latest news from inshorts.com...")
    page = requests.get("https://inshorts.com/en/read/")

    if page.status_code != 200:
        print("[AutoPy] Failed to fetch news page.")
        return []

    soup = BeautifulSoup(page.content, 'html.parser')

    headlines = [tag.get_text() for tag in soup.find_all('span', itemprop="headline")]
    authors = [tag.get_text() for tag in soup.find_all('span', class_="author")][::2]
    dates = [tag.get_text() for tag in soup.find_all('span', class_="date")]
    times = [tag.get_text() for tag in soup.find_all('span', class_="time", itemprop="datePublished")]
    bodies = [tag.get_text() for tag in soup.find_all('div', itemprop="articleBody")]

    articles = []
    for i in range(len(bodies)):
        article = {
            'Title': headlines[i] if i < len(headlines) else 'N/A',
            'Author': authors[i] if i < len(authors) else 'N/A',
            'Date': dates[i] if i < len(dates) else 'N/A',
            'Time': times[i] if i < len(times) else 'N/A',
            'Details': bodies[i]
        }
        articles.append(article)

    return articles


def save_to_text(articles, filename="news.txt"):
    """Save scraped articles to a plain text file."""
    today = date_module.date.today()
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"AUTOPY NEWS - {today}\n")
        f.write("=" * 40 + "\n\n")
        for item in articles:
            for key, value in item.items():
                f.write(f'{key}: {value}\n')
            f.write('\n')
    print(f"[AutoPy] News saved to {filename}")


def save_to_docx(articles, filename="news.docx"):
    """Save scraped articles to a Word document."""
    today = date_module.date.today()
    doc = Document()
    doc.add_heading(f'AUTOPY NEWS - {today}', 0)
    for item in articles:
        para = doc.add_paragraph('')
        for key, value in item.items():
            para.add_run(f'{key}: {value}\n')
        para.add_run('\n')
    doc.save(filename)
    print(f"[AutoPy] News saved to {filename}")


def save_to_csv(articles, filename="news.csv"):
    """Save scraped articles to a CSV file."""
    df = pd.DataFrame(articles)
    df.to_csv(filename, index=False)
    print(f"[AutoPy] News saved to {filename}")


if __name__ == "__main__":
    news_data = fetch_latest_news()
    if news_data:
        print(f"[AutoPy] Found {len(news_data)} articles.")
        save_to_text(news_data)
        save_to_csv(news_data)
        save_to_docx(news_data)
    else:
        print("[AutoPy] No articles found.")
