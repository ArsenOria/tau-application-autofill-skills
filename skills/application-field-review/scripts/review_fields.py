"""List application fields that need manual verification or input."""

from autofill import command, field_label


ACTIONS = {
    "Mapped": "Verify the mapped value in the target form.",
    "Missing required": "Supply a reviewed value or leave the form unfinished.",
    "Approval needed": "Check the candidate and grant approval for this exact form and field.",
    "Ambiguous": "Choose one approved fact for this exact field.",
    "Type mismatch": "Provide an approved fact with the declared field type.",
    "Withheld": "Review privately and enter only if appropriate.",
}


def render(form_id, results):
    review = [row for row in results if row.field.required or row.status not in ("Mapped", "Missing optional")]
    pending = sum(row.status != "Mapped" for row in review)
    lines = [
        f"# Application field review for `{form_id}`",
        "",
        f"**{len(review)} to review**, including **{pending} unresolved**.",
        "",
    ]
    if review:
        lines.extend([
            "| Field ID | Label | Required | Status | Manual action |",
            "| --- | --- | --- | --- | --- |",
        ])
        for row in review:
            required = "Yes" if row.field.required else "No"
            lines.append(f"| `{row.field.id}` | {field_label(row)} | {required} | {row.status} | {ACTIONS[row.status]} |")
    else:
        lines.append("No required fields or flagged mappings to review.")
    lines.extend(["", "This review lists actions without reproducing profile values."])
    return "\n".join(lines)


if __name__ == "__main__":
    command(__doc__, render)
