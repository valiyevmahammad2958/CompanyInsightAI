import json
from llm import validate_company_facts

sample_facts = {
    "company_name": "Hugging Face",
    "founded_year": "2016",
    "founders": "Clément Delangue",
    "revenue_year": "Unknown"
}

result = validate_company_facts(sample_facts)

print(json.dumps(result, indent=4, ensure_ascii=False))