"""Validate a local form inventory and match explicit, scoped approvals."""

import argparse
import html
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Tuple


IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")
VALUE_TYPES = {"text": str, "integer": int, "boolean": bool}
DASH = "—"


@dataclass(frozen=True)
class Field:
    id: str
    label: str
    kind: str
    required: bool
    sensitive: bool


@dataclass(frozen=True)
class Fact:
    source_id: str
    kind: str
    sensitive: bool
    approved_for: frozenset
    value: object


@dataclass(frozen=True)
class Result:
    field: Field
    status: str
    fact: Optional[Fact] = None


def fields_of(value, keys, location):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError(f"{location} must be an object with the documented keys")
    return value


def sequence(value, location):
    if not isinstance(value, list):
        raise ValueError(f"{location} must be an array")
    return value


def identifier(value, location):
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise ValueError(f"{location} must be a non-sensitive identifier of letters, numbers, hyphens or underscores")
    return value


def single_line(value, location):
    if not isinstance(value, str) or not value.strip() or not value.isprintable():
        raise ValueError(f"{location} must be nonempty printable text on one line")
    return value


def kind_of(value, location):
    if not isinstance(value, str) or value not in VALUE_TYPES:
        raise ValueError(f"{location} must be text, integer or boolean")
    return value


def boolean(value, location):
    if type(value) is not bool:
        raise ValueError(f"{location} must be a JSON boolean")
    return value


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("input contains a duplicate JSON key")
        result[key] = value
    return result


def nonstandard_constant(_):
    raise ValueError("input contains a nonstandard JSON constant")


def read_data(path):
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        raise ValueError("input must be a readable UTF-8 file") from None
    try:
        return json.loads(text, object_pairs_hook=unique_object, parse_constant=nonstandard_constant)
    except json.JSONDecodeError as error:
        raise ValueError(f"input has invalid JSON at line {error.lineno}, column {error.colno}") from None
    except RecursionError:
        raise ValueError("input JSON is nested too deeply") from None
    except ValueError as error:
        if str(error).startswith("input "):
            raise
        raise ValueError("input contains an unsupported JSON number") from None


def read_fields(items):
    result = {}
    for index, value in enumerate(sequence(items, "fields"), 1):
        location = f"field {index}"
        row = fields_of(value, ("id", "label", "kind", "required", "sensitive"), location)
        field_id = identifier(row["id"], f"{location} id")
        if field_id in result:
            raise ValueError(f"{location} repeats a field id")
        result[field_id] = Field(
            field_id, single_line(row["label"], f"{location} label"),
            kind_of(row["kind"], f"{location} kind"),
            boolean(row["required"], f"{location} required"),
            boolean(row["sensitive"], f"{location} sensitive"),
        )
    return result


def read_approvals(approvals, location):
    result = set()
    for index, value in enumerate(sequence(approvals, f"{location} approved_for"), 1):
        part = f"{location} approval {index}"
        row = fields_of(value, ("form_id", "field_id"), part)
        scope = (identifier(row["form_id"], f"{part} form_id"), identifier(row["field_id"], f"{part} field_id"))
        if scope in result:
            raise ValueError(f"{part} repeats an approval scope")
        result.add(scope)
    return frozenset(result)


def read_facts(items):
    result = {}
    for index, value in enumerate(sequence(items, "facts"), 1):
        location = f"fact {index}"
        row = fields_of(value, ("id", "source_id", "kind", "sensitive", "approved_for", "value"), location)
        fact_id = identifier(row["id"], f"{location} id")
        if fact_id in result:
            raise ValueError(f"{location} repeats a fact id")
        source_id = identifier(row["source_id"], f"{location} source_id")
        kind = kind_of(row["kind"], f"{location} kind")
        sensitive = boolean(row["sensitive"], f"{location} sensitive")
        approved_for = read_approvals(row["approved_for"], location)
        supplied = row["value"]
        if sensitive:
            # Drop even an accidentally included value before matching or rendering.
            supplied = None
        elif type(supplied) is not VALUE_TYPES[kind]:
            raise ValueError(f"{location} value must match its declared kind")
        elif kind == "text":
            supplied = single_line(supplied, f"{location} value")
        result[fact_id] = Fact(source_id, kind, sensitive, approved_for, supplied)
    return result


def read_mappings(items, fields, facts):
    result = {}
    for index, value in enumerate(sequence(items, "mappings"), 1):
        location = f"mapping {index}"
        row = fields_of(value, ("field_id", "fact_ids"), location)
        field_id = identifier(row["field_id"], f"{location} field_id")
        if field_id not in fields:
            raise ValueError(f"{location} references an unknown field")
        if field_id in result:
            raise ValueError(f"{location} repeats a field")
        candidates = []
        fact_ids = set()
        for candidate in sequence(row["fact_ids"], f"{location} fact_ids"):
            fact_id = identifier(candidate, f"{location} candidate id")
            if fact_id not in facts:
                raise ValueError(f"{location} references an unknown fact")
            if fact_id in fact_ids:
                raise ValueError(f"{location} repeats a fact")
            fact_ids.add(fact_id)
            candidates.append(facts[fact_id])
        result[field_id] = candidates
    return result


def resolve(field, candidates, form_id):
    if field.sensitive or any(fact.sensitive for fact in candidates):
        return Result(field, "Withheld")
    if not candidates:
        return Result(field, "Missing required" if field.required else "Missing optional")
    scope = (form_id, field.id)
    authorized = [fact for fact in candidates if scope in fact.approved_for]
    if not authorized:
        return Result(field, "Approval needed")
    if len(authorized) > 1:
        return Result(field, "Ambiguous")
    fact = authorized[0]
    if fact.kind != field.kind:
        return Result(field, "Type mismatch")
    return Result(field, "Mapped", fact)


def read_application(path):
    root = fields_of(read_data(path), ("form_id", "fields", "facts", "mappings"), "input")
    form_id = identifier(root["form_id"], "form_id")
    fields = read_fields(root["fields"])
    facts = read_facts(root["facts"])
    mappings = read_mappings(root["mappings"], fields, facts)
    return form_id, tuple(resolve(field, mappings.get(field_id, ()), form_id) for field_id, field in fields.items())


def literal(value):
    """Keep printable text in a table cell without interpreting markup."""
    return re.sub(r"([\\`*_{}\[\]()!#+.\-|~])", r"\\\1", html.escape(value, quote=False))


def field_label(result):
    if result.status == "Withheld":
        return DASH
    return literal(result.field.label)


def command(description, render):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("input", help="Path to the local form inventory JSON")
    args = parser.parse_args()
    try:
        form_id, results = read_application(args.input)
    except ValueError as error:
        parser.exit(2, f"Error: {error}\n")
    print(render(form_id, results))
