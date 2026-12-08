"""Make a local dry-run map from an explicit field inventory."""

import json

from autofill import DASH, command, field_label, literal


def render(form_id, results):
    mapped = sum(row.fact is not None for row in results)
    lines = [
        f"# Application field map for `{form_id}`",
        "",
        f"Mapped: **{mapped} of {len(results)} fields**.",
        "",
        "| Field ID | Label | Status | Approved value | Source ID |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in results:
        value = source = DASH
        if row.fact is not None:
            value = row.fact.value
            value = literal(value) if isinstance(value, str) else json.dumps(value)
            source = f"`{row.fact.source_id}`"
        lines.append(f"| `{row.field.id}` | {field_label(row)} | {row.status} | {value} | {source} |")
    lines.extend(["", "Dry run only. Verify mapped values before entering them in the form."])
    return "\n".join(lines)


if __name__ == "__main__":
    command(__doc__, render)
