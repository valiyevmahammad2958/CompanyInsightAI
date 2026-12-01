from pathlib import Path
from datetime import datetime


def save_report(company_name, report):

    reports_dir = Path("reports")

    reports_dir.mkdir(exist_ok=True)

    safe_name = "".join(
        char if char.isalnum() else "_"
        for char in company_name
    ).lower()

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = f"{safe_name}_{timestamp}.md"

    filepath = reports_dir / filename

    filepath.write_text(
        report,
        encoding="utf-8"
    )

    return filepath