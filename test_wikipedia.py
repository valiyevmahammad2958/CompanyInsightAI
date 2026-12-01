import json

from wikipedia_api import (
    select_wikipedia_article,
    fetch_wikipedia_content
)

from llm import extract_company_facts

company_name = "Hugging Face"

article = select_wikipedia_article(company_name)

if article:

    content = fetch_wikipedia_content(
        article["pageid"]
    )

    print(f"Wikipedia article: {article['title']}")
    print(f"Characters retrieved: {len(content)}")

    print("\nExtracting company facts...\n")

    company_facts = extract_company_facts(
        company_name,
        content
    )

    print(json.dumps(
        company_facts,
        indent=4,
        ensure_ascii=False
    ))

else:

    print("No Wikipedia article found.")