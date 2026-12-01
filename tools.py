import requests
import json
from scraper import (
    fetch_website_links,
    clean_links,
    fetch_page_content
)

from wikipedia_api import (
    search_wikipedia,
    fetch_wikipedia_content
)

def get_website_links(url):

    try:

        raw_links = fetch_website_links(url)

        links = clean_links(url, raw_links)

        return {
            "status": "success",
            "url": url,
            "links": links[:100]
        }

    except requests.RequestException as error:

        return {
            "status": "error",
            "message": str(error)
        }

def get_webpage_content(url):

    try:

        content = fetch_page_content(url)

        return {
            "status": "success",
            "url": url,
            "content": content[:6000]
        }

    except requests.RequestException as error:

        return {
            "status": "error",
            "message": str(error)
        }

def find_wikipedia_articles(query):

    try:

        result = search_wikipedia(query)

        articles = result["query"]["search"]

        return {
            "status": "success",
            "articles": [
                {
                    "title": article["title"],
                    "pageid": article["pageid"]
                }
                for article in articles
            ]
        }

    except requests.RequestException as error:

        return {
            "status": "error",
            "message": str(error)
        }

def get_wikipedia_article(page_id):

    try:

        content = fetch_wikipedia_content(page_id)

        return {
            "status": "success",
            "page_id": page_id,
            "content": content[:30000],
            "truncated": len(content) > 30000
        }

    except requests.RequestException as error:

        return {
            "status": "error",
            "message": str(error)
        }

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_website_links",
            "description": (
                "Retrieve available links from "
                "a company's official website."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "Official website URL"
                    }
                },
                "required": ["url"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_webpage_content",
            "description": (
                "Retrieve and clean textual content "
                "from a specific webpage."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "Webpage URL"
                    }
                },
                "required": ["url"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "find_wikipedia_articles",
            "description": (
                "Search Wikipedia for relevant articles "
                "about a company. Returns candidate "
                "article titles and page IDs."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Wikipedia search query"
                    }
                },
                "required": ["query"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_wikipedia_article",
            "description": (
                "Retrieve Wikipedia article content "
                "using its page ID."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "page_id": {
                        "type": "integer",
                        "description": "Wikipedia article page ID"
                    }
                },
                "required": ["page_id"]
            }
        }
    }
]

TOOL_FUNCTIONS = {
    "get_website_links": get_website_links,
    "get_webpage_content": get_webpage_content,
    "find_wikipedia_articles": find_wikipedia_articles,
    "get_wikipedia_article": get_wikipedia_article
}


def execute_tool(tool_call):

    function_name = tool_call.function.name

    try:

        arguments = json.loads(
            tool_call.function.arguments
        )

        if function_name not in TOOL_FUNCTIONS:

            return {
                "status": "error",
                "message": "Unknown tool"
            }

        function = TOOL_FUNCTIONS[function_name]

        result = function(**arguments)

        return result

    except Exception as error:

        return {
            "status": "error",
            "message": str(error)
        }