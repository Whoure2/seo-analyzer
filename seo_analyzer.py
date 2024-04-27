
import requests
from bs4 import BeautifulSoup

def analyze_seo(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors
    except requests.exceptions.RequestException as e:
        return f"Error fetching URL: {e}"

    soup = BeautifulSoup(response.text, 'html.parser')

    # Title Tag
    title = soup.find('title')
    title_text = title.get_text() if title else "No title tag found"

    # Meta Description
    meta_description = soup.find('meta', attrs={'name': 'description'})
    meta_description_content = meta_description['content'] if meta_description else "No meta description found"

    # H1 Tags
    h1_tags = [h1.get_text() for h1 in soup.find_all('h1')]

    # Image Alt Tags (checking for missing alt attributes)
    images_missing_alt = [img['src'] for img in soup.find_all('img') if not img.get('alt')]

    # Links (internal and external)
    internal_links = []
    external_links = []
    for a_tag in soup.find_all('a', href=True):
        href = a_tag['href']
        if href.startswith('/') or url in href:
            internal_links.append(href)
        else:
            external_links.append(href)

    report = f"SEO Analysis Report for: {url}\n"
    report += f"-------------------------------------\n"
    report += f"Title: {title_text}\n"
    report += f"Meta Description: {meta_description_content}\n"
    report += f"H1 Tags: {', '.join(h1_tags) if h1_tags else 'None'}\n"
    report += f"Images Missing Alt Tags: {', '.join(images_missing_alt) if images_missing_alt else 'None'}\n"
    report += f"Internal Links Found: {len(internal_links)}\n"
    report += f"External Links Found: {len(external_links)}\n"

    return report

if __name__ == "__main__":
    target_url = input("Enter the URL to analyze: ")
    print(analyze_seo(target_url))
