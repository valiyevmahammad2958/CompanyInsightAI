import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

token_usage = []

api_key = os.getenv("GEMINI_API_KEY")

BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

MODEL = "gemini-3.5-flash-lite"

client = OpenAI(
    base_url=BASE_URL,
    api_key=api_key
)

def record_token_usage(usage):

    if usage is not None:

        token_usage.append({
            "input_tokens": usage.prompt_tokens,
            "output_tokens": usage.completion_tokens,
            "total_tokens": usage.total_tokens
        })


def call_llm(messages, json_mode=False):

    parameters = {
        "model": MODEL,
        "messages": messages
    }

    if json_mode:
        parameters["response_format"] = {
            "type": "json_object"
        }

    response = client.chat.completions.create(
        **parameters
    )

    record_token_usage(response.usage)

    return response.choices[0].message.content

    parameters = {
        "model": MODEL,
        "messages": messages
    }

    if json_mode:
        parameters["response_format"] = {
            "type": "json_object"
        }

    response = client.chat.completions.create(
        **parameters
    )

    return response.choices[0].message.content


def extract_company_facts(company_name, content):

    import json
    from prompts import build_wiki_messages

    messages = build_wiki_messages(
        company_name,
        content
    )

    result = call_llm(messages, json_mode=True)

    company_facts = json.loads(result)

    if not isinstance(company_facts, dict):
        raise ValueError("Expected a JSON object")

    validated_facts = validate_company_facts(
        company_facts
    )

    return validated_facts


def validate_company_facts(facts):

    expected_fields = {
        "company_name": None,
        "founded_year": None,
        "founders": [],
        "headquarters": None,
        "industry": None,
        "ceo": None,
        "employee_count": None,
        "employee_count_year": None,
        "revenue": None,
        "revenue_year": None,
        "company_history": None,
        "products_and_services": [],
        "key_technologies": [],
        "major_achievements": []
    }

    validated_facts = {}

    for field, default in expected_fields.items():

        value = facts.get(field, default)

        if isinstance(default, list):

            if isinstance(value, str):
                value = [value]

            elif not isinstance(value, list):
                value = []

        validated_facts[field] = value

    year_fields = [
        "founded_year",
        "employee_count_year",
        "revenue_year"
    ]

    for field in year_fields:

        try:
            validated_facts[field] = int(
                validated_facts[field]
            )

        except (ValueError, TypeError):
            validated_facts[field] = None

    return validated_facts


def generate_company_report(research_data):

    from prompts import build_report_messages

    messages = build_report_messages(research_data)

    report = stream_llm(messages)

    return report


def stream_llm(messages):

    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,
        stream_options={"include_usage": True}
    )

    full_response = ""
    usage = None

    for chunk in stream:

        if chunk.usage is not None:
            usage = chunk.usage

        if chunk.choices:

            content = chunk.choices[0].delta.content

            if content:

                print(content, end="", flush=True)

                full_response += content

    record_token_usage(usage)

    return full_response

    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True
    )

    full_response = ""

    for chunk in stream:

        if chunk.choices:

            content = chunk.choices[0].delta.content

            if content:

                print(content, end="", flush=True)

                full_response += content

    return full_response

    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True
    )

    for chunk in stream:

        if chunk.choices:

            content = chunk.choices[0].delta.content

            if content:
                print(content, end="", flush=True)


def print_token_summary():

    total_input = 0
    total_output = 0
    total_tokens = 0

    print("\nTOKEN USAGE SUMMARY")
    print("=" * 50)

    for i, usage in enumerate(token_usage, start=1):

        print(f"\nRecorded LLM Call {i}")
        print(f"Input tokens: {usage['input_tokens']}")
        print(f"Output tokens: {usage['output_tokens']}")
        print(f"Total tokens: {usage['total_tokens']}")

        total_input += usage["input_tokens"]
        total_output += usage["output_tokens"]
        total_tokens += usage["total_tokens"]

    print("\n" + "=" * 50)

    print(f"Total input tokens: {total_input}")
    print(f"Total output tokens: {total_output}")
    print(f"Total tokens: {total_tokens}")

    print(f"Calls with usage data: {len(token_usage)}")