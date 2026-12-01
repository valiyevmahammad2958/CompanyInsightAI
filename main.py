import json
import requests
from report_utils import save_report
from scraper import (
    fetch_website_links,
    clean_links,
    validate_selected_links,
    fetch_multiple_pages,
    limit_page_content
)
from prompts import build_link_messages
from llm import generate_company_report
from llm import (
    call_llm,
    extract_company_facts
)

from wikipedia_api import (
    select_wikipedia_article,
    fetch_wikipedia_content
)
from llm import print_token_summary

print("=" * 60)
print("CompanyInsightAI - Company Research Assistant")
print("=" * 60)

company_name = input("Enter company name: ").strip()

url = input("Enter official website URL: ").strip()

if not url.startswith(("http://", "https://")):
    url = "https://" + url

if not company_name or url == "https://":
    raise ValueError("Company name and website URL are required.")

print(f"\nResearching: {company_name}")
print(f"Official website: {url}")


# ==========================
# WEBSITE RESEARCH
# ==========================

print("\nSearching official website...")

selected_links = []
limited_pages = []

try:

    raw_links = fetch_website_links(url)
    cleaned_links = clean_links(url, raw_links)

    messages = build_link_messages(
        company_name,
        cleaned_links
    )

    result = call_llm(messages, json_mode=True)

    parsed_result = json.loads(result)

    selected_links = validate_selected_links(
        parsed_result["links"],
        cleaned_links
    )

    print("\nSelected website links:")

    for link in selected_links:
        print(f"{link.get('type', 'Unknown')}: {link['url']}")

    print("\nScraping selected webpages...")

    pages = fetch_multiple_pages(selected_links)

    limited_pages = limit_page_content(pages)

    print(f"\nPages retrieved: {len(pages)}")

    total_characters = sum(
        len(page["content"])
        for page in limited_pages
    )

    print(f"Website context size: {total_characters}")

except requests.RequestException as error:

    print(f"\nWebsite retrieval failed: {error}")
    print("Continuing with Wikipedia information only.")

# ==========================
# DAY 2: WIKIPEDIA RESEARCH
# ==========================

print("\nSearching Wikipedia...")

article = select_wikipedia_article(company_name)

company_facts = {}
wikipedia_url = None

if article:

    print(f"Selected article: {article['title']}")
    print(f"Page ID: {article['pageid']}")

    content = fetch_wikipedia_content(
        article["pageid"]
    )

    print(f"Wikipedia characters: {len(content)}")

    print("\nWikipedia content preview:")
    print(content[:500])

    wikipedia_url = (
        f"https://en.wikipedia.org/?curid={article['pageid']}"
    )

    print("\nExtracting Wikipedia facts...")

    if content.strip():
        company_facts = extract_company_facts(
            company_name,
            content
        )

    else:
        print("Wikipedia article is empty.")

else:

    print("No Wikipedia article found.")


# ==========================
# COMBINE RESEARCH DATA
# ==========================

research_data = {
    "company_name": company_name,
    "official_website": url,
    "selected_links": selected_links,
    "website_pages": limited_pages,
    "wikipedia_url": wikipedia_url,
    "wikipedia_facts": company_facts
}

print("\nCombined research data:\n")

print("\nResearch data summary:")

print(f"Company: {research_data['company_name']}")

print(
    f"Website pages: "
    f"{len(research_data['website_pages'])}"
)

print(
    f"Wikipedia fields: "
    f"{len(research_data['wikipedia_facts'])}"
)

print("\nWebsite content previews:")

for page in research_data["website_pages"]:

    print(f"\nURL: {page['url']}")

    print(page["content"][:200])

print("\nWikipedia facts:")

print(json.dumps(
    research_data["wikipedia_facts"],
    indent=4,
    ensure_ascii=False
))

# ==========================
# LLM CALL 3: REPORT GENERATION
# ==========================

print("\nGenerating company report...\n")

print("=" * 60)

report = generate_company_report(research_data)

print("\n" + "=" * 60)

filepath = save_report(company_name, report)

print(f"\nReport saved to: {filepath}")

print_token_summary()