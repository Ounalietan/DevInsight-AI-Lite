from pathlib import Path
from operations import load_issues, search_issues, sort_issues, summarize_issues


def main():
    print("Select Data File:")
    print("1. Valid Data")
    print("2. Invalid Data")

    file_choice = input("Enter your choice: ")

    if file_choice == "1":
        filename = "issues.json"
    elif file_choice == "2":
        filename = "invalid_issues.json"
    else:
        print("Invalid choice.")
        return

    file_path = Path(__file__).parent.parent / "sample-data" / filename
    issues = load_issues(file_path)

    while True:
        print("\n===== DevInsight AI Lite =====")
        print("1. Display All Issues")
        print("2. Search Issues")
        print("3. Sort by Priority")
        print("4. Show Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            for issue in issues:
                print(issue)

        elif choice == "2":
            keyword = input("Enter search keyword: ")
            results = search_issues(issues, keyword)

            if results:
                for issue in results:
                    print(issue)
            else:
                print("No issues found.")

        elif choice == "3":
            sorted_issues = sort_issues(issues)

            for issue in sorted_issues:
                print(issue)

        elif choice == "4":
            summary = summarize_issues(issues)

            for key, value in summary.items():
                print(f"{key}: {value}")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()