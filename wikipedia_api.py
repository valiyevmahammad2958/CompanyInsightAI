import requests

WIKIPEDIA_API_URL = "https://en.wikipedia.org/w/api.php"

HEADERS = {
    "User-Agent": "CompanyInsightAI/1.0 (Educational Python Project)"
}


def search_wikipedia(company_name):

    params = {
        "action": "query",
        "list": "search",
        "srsearch": company_name,
        "srlimit": 5,
        "format": "json"
    }

    response = requests.get(
        WIKIPEDIA_API_URL,
        params=params,
        headers=HEADERS,
        timeout=15
    )

    response.raise_for_status()

    return response.json()

def select_wikipedia_article(company_name):

    result = search_wikipedia(
        company_name + " company"
    )

    articles = result["query"]["search"]

    if not articles:
        return None

    preferred_titles = [
        company_name.lower() + ", inc.",
        company_name.lower() + " inc.",
        company_name.lower() + " corporation",
        company_name.lower() + " (company)",
        company_name.lower()
    ]

    for preferred_title in preferred_titles:

        for article in articles:

            if article["title"].lower() == preferred_title:

                return article

    return articles[0]


def fetch_wikipedia_content(page_id):

    params = {
        "action": "query",
        "prop": "extracts",
        "pageids": page_id,
        "explaintext": 1,
        "format": "json"
    }

    response = requests.get(
        WIKIPEDIA_API_URL,
        params=params,
        headers=HEADERS,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    page = data["query"]["pages"][str(page_id)]

    return page.get("extract", "")