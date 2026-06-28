#!/usr/bin/env python3
"""List and render web research prompt templates."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from string import Template


ROOT = Path(__file__).resolve().parent
TEMPLATE_FILE = ROOT / "templates.json"

FIELD_ALIASES = {
    "target_url": "url",
    "site_name": "site",
    "target_market": "market",
    "research_goal": "goal",
    "known_data": "known_data",
    "my_product_direction": "my_product_direction",
    "resource_constraints": "resource_constraints",
}

PROMPT = Template(
    """# Web Research Request

Template: ${template_id} - ${template_name}
Purpose: ${purpose}

## Required Inputs

${required_inputs}

## Optional Context

${optional_inputs}

## Required Sections

${sections}

## Template Checklist

${checklist}

## Rules

- Separate Fact, Inference, Hypothesis, and Action.
- Include source type, access date, evidence strength, and confidence for major claims.
- Cite public sources or mark claims as unconfirmed / needs validation.
- Show conflicting evidence explicitly.
- Learn mechanisms, not protected brand, copy, code, or assets.
- Use only public, authorized sources; do not bypass login, paywalls, access controls, robots/ToS restrictions, or rate limits.
- Do not bulk collect personal data, de-anonymize users, infer sensitive personal attributes, or present legal/medical/financial conclusions as professional advice.
- For localization, label local-market claims by evidence strength and include validation actions.
"""
)


def load_templates() -> dict:
    try:
        with TEMPLATE_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except OSError as exc:
        raise SystemExit(f"Cannot read template file: {TEMPLATE_FILE} ({exc})") from exc
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON in {TEMPLATE_FILE}: {exc}") from exc

    if not isinstance(data, dict) or not data:
        raise SystemExit("Template file must contain a non-empty object.")

    required_fields = {"name": str, "purpose": str, "required": list, "sections": list, "checklist": list}
    for template_id, template in data.items():
        if not isinstance(template, dict):
            raise SystemExit(f"Template '{template_id}' must be an object.")
        for field, expected_type in required_fields.items():
            if field not in template:
                raise SystemExit(f"Template '{template_id}' is missing '{field}'.")
            if not isinstance(template[field], expected_type) or not template[field]:
                raise SystemExit(f"Template '{template_id}' field '{field}' must be a non-empty {expected_type.__name__}.")
    return data


def cmd_list(args: argparse.Namespace) -> None:
    templates = load_templates()
    for key, value in templates.items():
        print(f"{key}\t{value['name']}\t{value['purpose']}")


def parse_vars(values: list[str]) -> dict[str, str]:
    parsed = {}
    for value in values:
        if "=" not in value:
            raise SystemExit(f"Invalid --var '{value}'. Use key=value.")
        key, raw = value.split("=", 1)
        key = key.strip()
        if not key:
            raise SystemExit("Invalid --var with empty key.")
        parsed[key] = raw.strip()
    return parsed


def collect_input_values(args: argparse.Namespace) -> dict[str, str]:
    values = {
        "target_url": args.url,
        "site_name": args.site,
        "target_market": args.market,
        "research_goal": args.goal,
        "known_data": args.known_data,
        "my_product_direction": args.my_product_direction,
        "resource_constraints": args.resource_constraints,
    }
    values.update(parse_vars(args.var))
    return {key: value for key, value in values.items() if value}


def format_inputs(fields: list[str], values: dict[str, str], allow_placeholders: bool) -> str:
    lines = []
    missing = []
    for field in fields:
        value = values.get(field)
        if not value:
            missing.append(field)
            value = "{" + field + "}" if allow_placeholders else ""
        lines.append(f"- {field}: {value}")

    if missing and not allow_placeholders:
        examples = " ".join(f"--var {field}=..." for field in missing)
        raise SystemExit(f"Missing required input(s): {', '.join(missing)}. Add {examples} or use --allow-placeholders.")
    return "\n".join(lines)


def cmd_render(args: argparse.Namespace) -> None:
    templates = load_templates()
    if args.template_id not in templates:
        available = ", ".join(sorted(templates))
        raise SystemExit(f"Unknown template '{args.template_id}'. Available: {available}")

    selected = templates[args.template_id]
    values = collect_input_values(args)
    required_inputs = format_inputs(selected["required"], values, args.allow_placeholders)
    optional_fields = [
        field
        for field in [
            "site_name",
            "target_market",
            "research_goal",
            "known_data",
            "my_product_direction",
            "resource_constraints",
        ]
        if field not in selected["required"]
    ]
    optional_inputs = format_inputs(optional_fields, values, True) if optional_fields else "- none"
    sections = "\n".join(f"{idx}. {name}" for idx, name in enumerate(selected["sections"], 1))
    checklist = "\n".join(f"- {item}" for item in selected["checklist"])
    print(
        PROMPT.substitute(
            template_id=args.template_id,
            template_name=selected["name"],
            purpose=selected["purpose"],
            required_inputs=required_inputs,
            optional_inputs=optional_inputs,
            sections=sections,
            checklist=checklist,
        )
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    list_parser = subparsers.add_parser("list", help="List available templates")
    list_parser.set_defaults(func=cmd_list)

    render_parser = subparsers.add_parser("render", help="Render a prompt skeleton")
    render_parser.add_argument("template_id", help="Template key, for example deep-dive")
    render_parser.add_argument("--url", default="", help="Target URL")
    render_parser.add_argument("--site", default="", help="Site name")
    render_parser.add_argument("--market", default="", help="Target market")
    render_parser.add_argument("--goal", default="", help="Research goal")
    render_parser.add_argument("--known-data", default="", help="Known traffic, revenue, keywords, or notes")
    render_parser.add_argument("--my-product-direction", default="", help="Your product direction")
    render_parser.add_argument("--resource-constraints", default="", help="Budget, time, channels, skills")
    render_parser.add_argument("--var", action="append", default=[], help="Template-specific input as key=value")
    render_parser.add_argument("--allow-placeholders", action="store_true", help="Render missing required inputs as {placeholders}")
    render_parser.set_defaults(func=cmd_render)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.func(args)
    except BrokenPipeError:
        sys.exit(1)


if __name__ == "__main__":
    main()
