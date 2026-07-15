"""데이터 목록/요약 조회 로직."""

from collections import Counter


def format_list(samples):
    lines = ["ID   NAME          STATUS          CREATED_AT"]
    for s in samples:
        lines.append(
            f"{s['id']:<4} {s['name']:<13} {s['status']:<15} {s['created_at']}"
        )
    return "\n".join(lines)


def summarize(samples):
    total = len(samples)
    by_status = Counter(s["status"] for s in samples)
    return {"total": total, "by_status": dict(by_status)}


def format_summary(summary):
    lines = [f"총 건수: {summary['total']}"]
    for status, count in summary["by_status"].items():
        lines.append(f"  {status}: {count}")
    return "\n".join(lines)
