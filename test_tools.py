from tools import (
    get_website_links,
    get_webpage_content,
    find_wikipedia_articles,
    get_wikipedia_article
)

print("\nTEST 1: Website links")

result = get_website_links(
    "https://huggingface.co"
)

print(result)


print("\nTEST 2: Webpage content")

result = get_webpage_content(
    "https://huggingface.co"
)

print(result.get("content", "")[:500])


print("\nTEST 3: Wikipedia search")

result = find_wikipedia_articles(
    "Tesla company"
)

print(result)


print("\nTEST 4: Wikipedia content")

result = get_wikipedia_article(5533631)

print(result.get("content", "")[:500])


print("\nTEST 5: Error handling")

result = get_website_links(
    "https://tesla.com"
)

print(result)