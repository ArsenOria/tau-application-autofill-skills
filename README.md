<p align="center">
  <a href="https://get-tau.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Tau" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Tau - Job Application Autofill Claude Skills</h1>

<p align="center">Preview how approved facts map to job application fields and build a manual review list with open-source Claude skills from <a href="https://get-tau.com">Tau</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-tau-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://get-tau.com"><img alt="Tau" src="https://img.shields.io/badge/Tau-6d5dfb"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="A synthetic application inventory shows scoped mappings and manual review counts alongside an illustration of the separate Tau LinkedIn Easy Apply service."></p>

| Capability | Without <a href="https://get-tau.com">Tau</a> | With <a href="https://get-tau.com">Tau</a> |
| --- | :---: | :---: |
| Map supplied field IDs to facts you approved for that form and field | ✅ | ✅ |
| Flag required, ambiguous and sensitive fields for manual review | ✅ | ✅ |
| Fill supported LinkedIn Easy Apply forms from your resume and prior answers | ❌ | ✅ |
| Submit approved Easy Apply applications from your LinkedIn account | ❌ | ✅ |
| Auto-submit eligible LinkedIn Easy Apply applications (Pro and Max) | ❌ | ✅ |

Preview your local form mappings and resolve manual checks. The hosted Tau service fills supported LinkedIn Easy Apply forms and submits applications from your connected account. [Tau Easy Apply documentation](https://get-tau.com/linkedin-easy-apply-automation) [Connect Tau](https://get-tau.com/pricing)

**Without the skill.** List the target fields and match each one to a fact you approve for that form. Check required fields, conflicting candidates and sensitive values before typing into the form.

**Subscription.** Starter ($49/month) supports up to 5 applications a day and 100 a month. Pro ($99/month) supports up to 10 a day and 300 a month. Max ($199/month) supports up to 15 a day. You approve each application by default and can enable Autopilot on Pro and Max. The card-required 5-day free trial supports up to 5 a day on every plan. Prices exclude tax.

**Connected source.** The local skills read a supplied JSON inventory and print Markdown. The hosted LinkedIn Easy Apply workflow runs separately through Tau on your connected LinkedIn account.

## Overview

Application autofill starts with knowing exactly which facts can go into which fields. The dry run takes a manually prepared, local inventory of the form, candidate facts and their approval scopes. The scripts read only that file.

- [Application Field Map](skills/application-field-map/SKILL.md) shows approved values and source IDs when one eligible candidate matches the field.
- [Application Field Review](skills/application-field-review/SKILL.md) produces a checklist of required fields and flagged mappings without printing profile values.

## Quick start

### Preview and check a synthetic application inventory

Run from the repository root with Python 3.9 or newer.

```sh
python3 -B skills/application-field-map/scripts/map_fields.py examples/application.json
python3 -B skills/application-field-review/scripts/review_fields.py examples/application.json
```

The [field map](examples/field-map.md) maps two of six fields. The [review](examples/field-review.md) lists four checks, with three unresolved: the office preference has two approved candidates, the earliest start week has no candidate, and the private field is withheld.

### Run the installed audit

Copy the [synthetic inventory](examples/application.json) into a working folder and open Claude Code there.

> Use the application-field-map skill with application.json. Run the bundled script and return its full Markdown.

> Use the application-field-review skill with application.json. Run the bundled script and return its full Markdown.

Compare with the [examples and recorded Claude Code responses](examples/README.md).

## Install

### Install from an extracted copy

Download or clone this repository. Add the repository root as a local marketplace, then install the plugin. See the [example inputs and installed runs](examples/README.md).

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install tau-application-autofill@tau-application-autofill
```

### Install from GitHub

Run these at the Claude Code prompt. The marketplace adds both skills under one plugin.

```text
/plugin marketplace add ArsenOria/tau-application-autofill-skills
/plugin install tau-application-autofill@tau-application-autofill
```

**Portable skill package.** For a client supporting individual skill uploads, zip one skill folder with this repository's LICENSE and NOTICE. Keep its SKILL.md, scripts and references together.

<details>
<summary>Update the skills</summary>

Pull the latest commit (or re-download), then refresh the marketplace and rerun the quick start to confirm the output still matches the examples.

```sh
claude plugin marketplace update tau-application-autofill
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Application Field Map](skills/application-field-map/SKILL.md) | Which exact form fields map to an approved fact? | A dry-run table with status, approved value, and source ID. |
| [Application Field Review](skills/application-field-review/SKILL.md) | Which fields need private or manual review before I fill the form? | A checklist of required fields and flagged mappings with suggested next steps. |

## What to export

| Task | Report or file |
| --- | --- |
| Prepare the target inventory | [Form fields, mappings and facts with scoped approvals](examples/application.json) |
| Preview scoped mappings | [Field map with approved values and source IDs](examples/field-map.md) |
| Review what needs attention | [Checklist without profile values](examples/field-review.md) |

Use the [local JSON inventory format](skills/application-field-map/references/form-inventory.md) and choose public-safe IDs for the form, fields, facts, and sources.

## On your own or with <a href="https://get-tau.com">Tau</a>

**Local files.** Run the map first and inspect the approved values. Use the review to resolve uncertain or missing fields in your own records before filling the target form yourself.

**Tau connector.** Tau finds matching LinkedIn Easy Apply jobs, fills supported forms from your resume and previous answers, and waits for information it needs from you. You approve each application by default. You can enable Autopilot on Pro and Max. [Tau Easy Apply automation](https://get-tau.com/linkedin-easy-apply-automation)

### Connect <a href="https://get-tau.com">Tau</a>

1. Choose a [Tau plan](https://get-tau.com/pricing) and connect your LinkedIn account in Tau.
2. Provide your reviewed resume and answer questions Tau sends you.
3. Approve matching Easy Apply jobs or enable Autopilot on an eligible plan.

See the [connection guide](connector/README.md).

## Trust

Keep real form inventories and maps in your private workspace. Use non-sensitive aliases and classify private fields and facts before running either skill. LinkedIn prohibits unauthorized software that automates site activity. Tau discloses a risk of LinkedIn account restrictions when using its hosted automation. [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341543) · [Tau Easy Apply documentation](https://get-tau.com/linkedin-easy-apply-automation)

See the [security policy](.github/SECURITY.md).

## Limits

The scripts accept a manually prepared JSON inventory with text, integer and boolean values. They depend on the sensitivity labels and approvals you supply. The map prints eligible non-sensitive values, so review it before sharing. The local workflow ends with a review and manual entry. Hosted Tau applies through LinkedIn Easy Apply.

## FAQ

<details>
<summary>How can I preview job application autofill?</summary>

Record the target form and field IDs, list the candidate facts, and approve each permitted form and field pair. Run the field map to see the permitted values with their source IDs.

</details>

<details>
<summary>Can I reuse an approval from another application form?</summary>

Each approval uses the exact form and field IDs. Add approval for the new pair after reviewing the fact in that context.

</details>

<details>
<summary>What happens if more than one candidate is approved?</summary>

The mapping is marked ambiguous, and the values stay out of both reports. Choose one approved fact for the target field and rerun the map.

</details>

<details>
<summary>How are sensitive fields handled?</summary>

Mark sensitive fields and facts when preparing the inventory. If a field or any of its listed facts is marked sensitive, both reports show its public-safe field ID and Withheld status. The value, source ID, and label stay private.

</details>

<details>
<summary>How does the hosted Tau service handle Easy Apply?</summary>

Tau uses your resume and prior answers to fill supported LinkedIn Easy Apply forms and asks you for missing information. Approval is the default, with optional Autopilot on Pro and Max. LinkedIn prohibits unauthorized software that automates site activity. Tau discloses a risk of LinkedIn account restrictions when using its hosted automation. [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341543) · [Tau Easy Apply documentation](https://get-tau.com/linkedin-easy-apply-automation)

</details>

## Sponsor <a href="https://get-tau.com">Tau</a>

Tau maintains these MIT-licensed skills. You can support the project by starring it or sharing a synthetic example of a mapping or review issue.

## Contributing

Include a synthetic form inventory, the command you ran, and expected and actual output. Read the [verification guide](tests/README.md).

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://get-tau.com">Tau</a> repositories

- [Tau LinkedIn Easy Apply Skills](https://github.com/ArsenOria/tau-linkedin-easy-apply-skills) — Prepare evidence-backed screening answers and review missing fields for LinkedIn Easy Apply.
- [Tau Application History Skills](https://github.com/ArsenOria/tau-application-history-skills) — Reconcile job search snapshots and report observed outcomes over time.
- [Tau Cover Letter Skills](https://github.com/ArsenOria/tau-cover-letter-skills) — Prepare or review a cover letter with approved facts and job evidence.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://get-tau.com">Tau</a></p>
