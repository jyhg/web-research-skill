import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "skill"
SCRIPT = SKILL_ROOT / "scripts" / "web_research_template.py"
TEMPLATES = SKILL_ROOT / "scripts" / "templates.json"


def test_templates_json_has_required_modes():
    data = json.loads(TEMPLATES.read_text(encoding="utf-8"))
    expected = {
        "deep-dive",
        "quick-screen",
        "seo-pseo",
        "cold-start",
        "imitation-guide",
        "localization-replication",
        "business-pricing",
        "competitor-compare",
        "risk-audit",
        "build-plan",
        "copyability-score",
        "obsidian-card",
        "market-priority",
        "localized-keywords",
        "lcme-one-page",
    }
    assert expected.issubset(data.keys())
    for value in data.values():
        assert value["name"]
        assert value["purpose"]
        assert value["required"]
        assert value["sections"]
        assert value["checklist"]


def test_template_catalog_mentions_all_json_templates():
    data = json.loads(TEMPLATES.read_text(encoding="utf-8"))
    catalog = (SKILL_ROOT / "references" / "template-catalog.md").read_text(encoding="utf-8")
    skill = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    for template_id in data:
        assert f"`{template_id}`" in catalog
        assert template_id in skill


def test_list_command_outputs_template_keys():
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "list"],
        check=True,
        capture_output=True,
        text=True,
    )
    assert "deep-dive" in result.stdout
    assert "localized-keywords" in result.stdout


def test_render_command_includes_evidence_rules():
    result = subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "render",
            "quick-screen",
            "--url",
            "https://example.com",
            "--site",
            "Example",
            "--goal",
            "screen quickly",
            "--known-data",
            "unknown",
            "--resource-constraints",
            "solo builder",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    assert "https://example.com" in result.stdout
    assert "screen quickly" in result.stdout
    assert "solo builder" in result.stdout
    assert "Separate Fact, Inference, Hypothesis, and Action" in result.stdout
    assert "access date" in result.stdout
    assert "public, authorized sources" in result.stdout
    assert "Template Checklist" in result.stdout


def render_args_for(template_id, template):
    args = [sys.executable, str(SCRIPT), "render", template_id]
    for field in template["required"]:
        if field == "target_url":
            args.extend(["--url", "https://example.com"])
        elif field == "site_name":
            args.extend(["--site", "Example"])
        elif field == "target_market":
            args.extend(["--market", "US / English"])
        elif field == "my_product_direction":
            args.extend(["--my-product-direction", "AI tool directory"])
        elif field == "resource_constraints":
            args.extend(["--resource-constraints", "solo builder"])
        else:
            args.extend(["--var", f"{field}=sample"])
    return args


def test_all_templates_render_with_safety_boundaries():
    data = json.loads(TEMPLATES.read_text(encoding="utf-8"))
    for template_id, template in data.items():
        result = subprocess.run(
            render_args_for(template_id, template),
            check=True,
            capture_output=True,
            text=True,
        )
        assert "Fact, Inference, Hypothesis, and Action" in result.stdout
        assert "evidence strength" in result.stdout
        assert "unconfirmed / needs validation" in result.stdout
        assert "public, authorized sources" in result.stdout


def test_unknown_template_returns_available_list():
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "render", "not-a-template"],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "Unknown template" in result.stderr or "Unknown template" in result.stdout
    assert "Available:" in result.stderr or "Available:" in result.stdout


def test_missing_required_input_fails_fast():
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "render", "deep-dive"],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "Missing required input(s): target_url" in result.stderr or "Missing required input(s): target_url" in result.stdout


def test_allow_placeholders_renders_missing_required_inputs():
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "render", "competitor-compare", "--allow-placeholders"],
        check=True,
        capture_output=True,
        text=True,
    )
    assert "{competitor_urls}" in result.stdout


def test_agents_openai_yaml_is_parseable():
    import yaml

    data = yaml.safe_load((SKILL_ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8"))
    assert data["interface"]["display_name"] == "Web Research Skill"
    assert "$web-research-skill" in data["interface"]["default_prompt"]
