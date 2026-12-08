# Verification

From the repository root, run both commands with Python 3.9 or newer.

```sh
python3 -B -m unittest discover -s tests
python3 -B .github/scripts/validate_repo.py
```

The tests cover exact example output, exact approval scopes, ambiguous or sensitive candidates, literal Markdown, strict types, and diagnostics without raw input. The validator runs the four exact cases under the two skill evaluation folders. The trigger files hold positive and negative skill selection prompts.

- Application Field Map: [prompt](application-field-map/prompt.md), [expected Markdown](application-field-map/expected.md), [Claude run](application-field-map/runs.md)
- Application Field Review: [prompt](application-field-review/prompt.md), [expected Markdown](application-field-review/expected.md), [Claude run](application-field-review/runs.md)

The two Claude runs used separate working directories containing copies of the synthetic inventory. Claude activated the namespaced skill and executed its shipped Python CLI. See [the examples](../examples/README.md) for the recorded output.
