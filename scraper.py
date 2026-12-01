import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, urldefrag

HEADERS = {
    "User-Agent": "CompanyInsightAI/1.0 (Educational research project)"
}


def fetch_website_links(url):

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    links = []

    for link in soup.find_all("a"):
        href = link.get("href")

        if href:
            links.append(href)

    return links


def clean_links(url, links):

    cleaned_links = set()

    base_domain = urlparse(url).netloc

    for link in links:

        if link.startswith(("#", "mailto:", "tel:", "javascript:")):
            continue

        full_url = urljoin(url, link)

        full_url = urldefrag(full_url).url

        parsed_url = urlparse(full_url)

        if parsed_url.scheme not in ("http", "https"):
            continue

        if parsed_url.netloc != base_domain:
            continue

        cleaned_links.add(full_url)

    return sorted(cleaned_links)


def validate_selected_links(selected_links, available_links):

    validated_links = []
    seen_urls = set()

    for link in selected_links:

        if not isinstance(link, dict):
            continue

        url = link.get("url")

        if not isinstance(url, str):
            continue

        if url in available_links and url not in seen_urls:

            validated_links.append(link)
            seen_urls.add(url)

    return validated_links[:5]


def fetch_page_content(url):

    response = requests.get(
        url,
        headers=HEADERS,
        timeout=15
)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unnecessary HTML elements
    for element in soup.find_all([
        "script",
        "style",
        "nav",
        "footer",
        "header",
        "noscript",
        "svg"
    ]):
        element.decompose()

    # Extract readable text
    text = soup.get_text(separator="\n", strip=True)

    # Split text into individual lines
    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:

        line = line.strip()

        # Skip empty lines
        if not line:
            continue

        # Count ASCII letters
        letter_count = sum(
            char.isascii() and char.isalpha()
            for char in line
        )

        # Calculate proportion of letters
        letter_ratio = letter_count / len(line)

        # Keep meaningful text
        if letter_ratio >= 0.3:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def fetch_multiple_pages(selected_links):

    pages = []

    for link in selected_links:

        url = link["url"]
        page_type = link.get("type", "Unknown")

        print(f"Scraping: {url}")

        try:

            content = fetch_page_content(url)

            pages.append({
                "type": page_type,
                "url": url,
                "content": content
            })

        except requests.RequestException as error:

            print(f"Failed to scrape {url}: {error}")

    return pages


def limit_page_content(
    pages,
    max_per_page=3000,
    max_total=15000
):

    limited_pages = []
    total_characters = 0

    for page in pages:

        remaining = max_total - total_characters

        if remaining <= 0:
            break

        limit = min(max_per_page, remaining)

        content = page["content"][:limit]

        limited_pages.append({
            "type": page["type"],
            "url": page["url"],
            "content": content
        })

        total_characters += len(content)

    return limited_pages