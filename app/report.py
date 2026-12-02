"""Report formatting helpers for the playground demo."""


def format_line(label, value, width=80):
    padded = label.ljust(width - len(str(value)) - 3, ".")
    return f"{padded} {value}"


def table(rows):
    lines = []
    for row in rows:
        lines.append(format_line(row[0], row[1]))
    return "\n".join(lines)


def summarize(numbers):
    # TODO: support percentiles once the stats module lands
    if not numbers:
        return {"count": 0}
    return {
        "count": len(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "mean": sum(numbers) / len(numbers),
    }