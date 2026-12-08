# Application autofill example

This workflow uses a fictional applicant and form. The intentionally synthetic private value demonstrates that a field and its source stay out of the reports. For private fields in your own records, use `null` in the input and keep the real value outside the inventory.

| File | What it shows |
| --- | --- |
| [application.json](application.json) | Six fields, five facts and four explicit mapping entries. Each mapped value has approval for the exact form and field. |
| [field-map.md](field-map.md) | Two mapped values and unresolved fields with blank values, including an ambiguous office preference and a withheld field. |
| [field-review.md](field-review.md) | Four checks, including three unresolved items and a required mapped value to verify. |
| [Recorded map](real-run-application-field-map.md) | Raw Markdown returned by Claude Code after running the bundled map script. |
| [Recorded review](real-run-application-field-review.md) | Raw Markdown returned by Claude Code after running the bundled review script. |

Run these from the repository root.

```sh
python3 -B skills/application-field-map/scripts/map_fields.py examples/application.json
python3 -B skills/application-field-review/scripts/review_fields.py examples/application.json
```

For the installed Claude Code plugin, copy the example to your working directory and use [the map prompt](../tests/application-field-map/prompt.md) or [the review prompt](../tests/application-field-review/prompt.md). Read [the inventory reference](../skills/application-field-map/references/form-inventory.md) to prepare your own input.

The illustration in the README shows fictional example roles, match scores, and approvals. Referenced employers are examples. The right panel demonstrates the separate hosted Tau workflow. [Tau Easy Apply documentation](https://get-tau.com/linkedin-easy-apply-automation)
