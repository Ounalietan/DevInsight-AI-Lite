import json
from issue import Issue


def load_issues(file_path):
    issues = []
    used_ids = set()

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        for item in data:
            try:
                issue_id = item["id"]
                title = item["title"]
                priority = item["priority"]
                status = item["status"]

                if issue_id in used_ids:
                    raise ValueError("Duplicate ID")

                if not title.strip():
                    raise ValueError("Empty title")

                if priority not in ["High", "Medium", "Low"]:
                    raise ValueError("Invalid priority")

                if status not in ["Open", "Closed"]:
                    raise ValueError("Invalid status")

                issue = Issue(issue_id, title, priority, status)

                issues.append(issue)
                used_ids.add(issue_id)

            except (KeyError, ValueError) as error:
                print(f"Invalid record: {error}")

    except FileNotFoundError:
        print("File not found")

    except json.JSONDecodeError:
        print("Invalid JSON file")

    return issues

def search_issues(issues, keyword):
    results = []

    for issue in issues:
        if keyword.lower() in issue.title.lower():
            results.append(issue)

    return results


def sort_issues(issues):
    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    return sorted(issues, key=lambda issue: priority_order[issue.priority])


def summarize_issues(issues):
    total = len(issues)
    open_count = 0
    closed_count = 0
    high_count = 0

    for issue in issues:
        if issue.status == "Open":
            open_count += 1

        if issue.status == "Closed":
            closed_count += 1

        if issue.priority == "High":
            high_count += 1

    return {
        "Total Issues": total,
        "Open Issues": open_count,
        "Closed Issues": closed_count,
        "High Priority Issues": high_count
    }