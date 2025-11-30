"""
Simple CLI-style entry point for local or Colab usage.
"""

from project.main_agent import run_agent


def main() -> None:
    print("Automated Customer Complaint → Root Cause → Action Tracker")
    print("Type 'exit' to quit.")
    while True:
        user_input = input("Enter a complaint (or 'exit'): ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break
        response = run_agent(user_input)
        print("\n--- Agent Response ---")
        print(response)
        print("----------------------\n")


if __name__ == "__main__":
    main()
