from scraper import (
    fetch_multiple_pages,
    limit_page_content
)

selected_links = [
    {
        "type": "Company overview",
        "url": "https://huggingface.co/"
    },
    {
        "type": "Products and services",
        "url": "https://huggingface.co/enterprise"
    },
    {
        "type": "Products and services",
        "url": "https://huggingface.co/models"
    },
    {
        "type": "Products and services",
        "url": "https://huggingface.co/datasets"
    },
    {
        "type": "Technology and innovation",
        "url": "https://huggingface.co/docs"
    }
]

pages = fetch_multiple_pages(selected_links)

print(f"\nSuccessfully scraped: {len(pages)} pages")

total_characters = 0

for page in pages:

    characters = len(page["content"])

    total_characters += characters

    print(f"\nType: {page['type']}")
    print(f"URL: {page['url']}")
    print(f"Characters: {characters}")

print(f"\nTotal characters: {total_characters}")


limited_pages = limit_page_content(pages)

print("\nAfter context management:")

for page in limited_pages:

    print(f"\nURL: {page['url']}")
    print(f"Characters: {len(page['content'])}")

original_total = sum(
    len(page["content"]) for page in pages
)

limited_total = sum(
    len(page["content"]) for page in limited_pages
)

print(f"\nOriginal total: {original_total}")
print(f"Limited total: {limited_total}")

reduction = (
    1 - limited_total / original_total
) * 100 if original_total else 0

print(f"Reduction: {reduction:.2f}%")