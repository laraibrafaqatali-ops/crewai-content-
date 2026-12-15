"""Command line entry point: python -m content_platform.main "Your topic" """
import sys

from dotenv import load_dotenv

from .crew import run_pipeline
from .report import save_report


def main() -> None:
    load_dotenv()
    topic = " ".join(sys.argv[1:]) or input("Enter a topic: ")
    result = run_pipeline(topic)
    path = save_report(topic, result["report"])
    print(f"\nDone. Report saved to {path}")


if __name__ == "__main__":
    main()
