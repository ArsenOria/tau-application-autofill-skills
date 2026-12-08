# Form inventory

Use a local UTF-8 JSON object with these four keys.

| Key | Contents |
| --- | --- |
| `form_id` | Stable, non-sensitive alias for this individual application form. |
| `fields` | List of objects with `id`, `label`, `kind`, `required`, and `sensitive`. |
| `facts` | List of objects with `id`, `source_id`, `kind`, `sensitive`, `approved_for`, and `value`. |
| `mappings` | List of objects with `field_id` and `fact_ids`. An absent mapping or empty candidate list leaves the field blank. |

The current field IDs and fact IDs must be unique within their own list. IDs contain 1 to 64 ASCII letters, numbers, hyphens, or underscores and start with a letter or number. Form, field, and evidence IDs are opaque public-safe aliases. Put private content only in your own records. Use a short printable field label. Mark any sensitive field or fact as `sensitive: true`, use `null` for its value, and supply metadata that does not contain private content. This format depends on the classification you supply.

Choose `text`, `integer`, or `boolean` for `kind`. A non-sensitive text value is nonempty printable text on a single line. Use JSON numbers for whole integers and JSON `true` or `false` for boolean flags and values. Types are exact. The scripts do not coerce text, numbers, or booleans. A sensitive fact's value is discarded before matching, even if it was included accidentally.

Set `approved_for` to an array of objects with `form_id` and `field_id`. Each pair grants permission to use this one fact in that exact field of that exact form. An empty array grants no permissions. The mapping still needs to list the candidate fact ID. Approvals for another field or form do not carry over. Use a non-sensitive `source_id` that identifies an entry in your own source records.

| Status | Meaning |
| --- | --- |
| Withheld | The field or one of its listed facts is marked sensitive. The field ID and status are kept for manual review. |
| Missing required / Missing optional | There is no listed candidate. |
| Approval needed | There are candidates, but none has approval for this exact form and field. |
| Ambiguous | More than one listed fact has approval for the exact form and field. Select one fact, even if values repeat. |
| Type mismatch | One listed fact has approval but its kind differs from the field's kind. |
| Mapped | One listed fact has approval and its kind matches. The map shows its value and source ID. |

The review lists every required field plus optional withheld, ambiguous, approval-needed, or mismatched fields. Its rows contain metadata and actions. Values are omitted. Run the scripts on a manually prepared inventory. They read local JSON and print Markdown.
