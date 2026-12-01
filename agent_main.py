from agent import run_agent

from report_utils import save_report

from llm import print_token_summary


print("=" * 60)
print("CompanyInsightAI - Autonomous Research Agent")
print("=" * 60)

company_name = input("Enter company name: ").strip()

url = input("Enter official website URL: ").strip()

if not url.startswith(("http://", "https://")):

    url = "https://" + url

if not company_name or url == "https://":

    raise ValueError("Company name and URL are required.")


report = run_agent(company_name, url)


if report:

    print("\n" + "=" * 60)

    print(report)

    print("=" * 60)

    filepath = save_report(
        company_name + "_agent",
        report
    )

    print(f"\nReport saved to: {filepath}")

else:

    print("Agent did not generate a report.")


print_token_summary()