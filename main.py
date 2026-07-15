"""DataMonitor 실행 진입점."""

import sys

from sample_data import get_samples
from monitor import format_list, format_summary, summarize


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    samples = get_samples()

    print("=== 데이터 목록 ===")
    print(format_list(samples))
    print()

    print("=== 데이터 요약 ===")
    print(format_summary(summarize(samples)))


if __name__ == "__main__":
    main()
