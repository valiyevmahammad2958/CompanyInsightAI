# CompanyInsightAI

An LLM-powered company research assistant featuring both a fixed prompt-chaining workflow and an autonomous AI agent implemented from scratch using Python and Google Gemini.

## Project Overview

CompanyInsightAI automates company research by collecting, processing, and synthesizing information from official corporate websites and Wikipedia.

The project explores two approaches to LLM application development:

- Fixed LLM workflows using sequential prompt chaining.
- Agentic AI using autonomous tool selection and iterative decision-making.

## Key Features

- Automated website link extraction and cleaning.
- LLM-based selection of relevant webpages.
- Multi-page web scraping.
- Wikipedia search and information retrieval.
- Structured JSON-based information extraction.
- Multi-source research synthesis.
- Real-time LLM response streaming in the fixed workflow.
- Autonomous function calling.
- Dynamic research strategies and adaptive error recovery.
- API token consumption tracking.
- Automated Markdown report generation.

## Architecture

### Fixed LLM Workflow

User Input → Website Link Extraction → LLM Link Selection → Web Scraping → Wikipedia Retrieval → LLM Fact Extraction → LLM Report Generation → Markdown Report

### Autonomous Agent

User Input → Gemini Agent → Tool Selection → Python Tool Execution → Tool Results → Agent Decision Loop → Final Report

Unlike the fixed workflow, the autonomous agent determines which tools to execute and when sufficient information has been collected.

## Available Agent Tools

| Tool | Description |
|---|---|
| get_website_links | Extracts available website URLs |
| get_webpage_content | Retrieves cleaned webpage content |
| find_wikipedia_articles | Searches for relevant Wikipedia articles |
| get_wikipedia_article | Retrieves Wikipedia article content |

The agent is implemented without LangChain or LangGraph to demonstrate the fundamental mechanisms of LLM tool calling.

## Experimental Results

Both architectures were tested on Tesla, whose official website rejected automated requests.

| Metric | Fixed Workflow | Autonomous Agent |
|---|---:|---:|
| LLM Calls | 2 | 5 |
| Input Tokens | 23,425 | 22,547 |
| Output Tokens | 1,996 | 2,340 |
| Total Tokens | 25,421 | 24,887 |
| Wikipedia Articles Retrieved | 1 | 2 |
| Autonomous Tool Selection | No | Yes |
| Adaptive Research | Limited | Yes |

The autonomous agent independently recovered from the inaccessible website, searched Wikipedia, and retrieved an additional article about Tesla Energy.

These results demonstrate functional agentic behavior. They represent a single exploratory comparison rather than a controlled performance benchmark, since the architectures use different context management strategies.

## Technology Stack

- Python
- Google Gemini
- OpenAI-compatible API
- Requests
- BeautifulSoup
- Wikipedia MediaWiki API
- JSON
- Markdown
- Git and GitHub

## Installation

```bash
git clone https://github.com/valiyevmahammad2958/CompanyInsightAI.git
cd CompanyInsightAI

python -m venv company_env
```

Activate the environment on Windows:

```powershell
.\company_env\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` and provide your Google Gemini API key.

## Usage

Run the fixed LLM workflow:

```bash
python main.py
```

Run the autonomous research agent:

```bash
python agent_main.py
```

Example input:

```
Enter company name: Tesla
Enter official website URL: tesla.com
```

Generated reports are automatically saved in the `reports/` directory.

## Project Structure

```
CompanyInsightAI/
├── main.py
├── agent_main.py
├── agent.py
├── tools.py
├── scraper.py
├── wikipedia_api.py
├── llm.py
├── prompts.py
├── report_utils.py
├── reports/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Learning Outcomes

- LLM API integration
- Prompt engineering and prompt chaining
- Structured LLM outputs
- Context management
- Response streaming
- Function calling and tool schemas
- Autonomous agent loops
- Conversation-based working memory
- Adaptive research strategies
- LLM token monitoring
- Exception handling

## Limitations

- Some corporate websites restrict automated scraping.
- Wikipedia information may be incomplete or outdated.
- Generated claims and references require independent verification.
- Repeated tool calls may increase token consumption.
- Agent execution is bounded by a maximum iteration limit.
- The application is an educational prototype rather than a production-ready research system.

## Future Work

- Programmatic source and citation validation.
- Duplicate tool-call prevention.
- Improved context optimization and token efficiency.
- Streaming responses for the autonomous agent.
- Additional research tools and information sources.
- Systematic evaluation of research quality.
