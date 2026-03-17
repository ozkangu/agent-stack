#!/usr/bin/env python3

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GITHUB_DIR = ROOT / ".github"
WORK_ITEMS_DIR = GITHUB_DIR / "work-items"
TEMPLATES_DIR = GITHUB_DIR / "skills" / "analysis-story-generator" / "references"


MODE_FILES: dict[str, list[str]] = {
    "analyze": [
        "request.md",
        "requirement-freeze.md",
        "prd.md",
        "bad.md",
        "requirements.md",
        "analysis-review.md",
    ],
    "plan": [
        "request.md",
        "requirement-freeze.md",
        "prd.md",
        "bad.md",
        "requirements.md",
        "technical-story.md",
        "test-cases.md",
        "analysis-review.md",
        "plan-review.md",
        "test-plan.md",
    ],
    "build": [
        "request.md",
        "technical-story.md",
        "plan-review.md",
        "test-plan.md",
        "delivery-handoff.md",
    ],
    "full": [
        "request.md",
        "clarifications.md",
        "requirement-freeze.md",
        "prd.md",
        "bad.md",
        "requirements.md",
        "technical-story.md",
        "test-cases.md",
        "analysis-review.md",
        "plan-review.md",
        "delivery-handoff.md",
        "test-plan.md",
        "code-review.md",
        "qa-report.md",
        "heal-report.md",
    ],
    "heal": [
        "request.md",
        "heal-report.md",
    ],
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a standard .github/work-items/<date>-<slug> package."
    )
    parser.add_argument(
        "mode",
        choices=sorted(MODE_FILES.keys()),
        help="Workflow mode that determines which artefacts are scaffolded.",
    )
    parser.add_argument("slug", help="Short work item slug, e.g. add-order-filter")
    parser.add_argument(
        "--title",
        default="",
        help="Human-readable title for the work item.",
    )
    parser.add_argument(
        "--request",
        default="",
        help="Optional free-text user request to include in request.md.",
    )
    parser.add_argument(
        "--date",
        default=datetime.now().strftime("%Y%m%d"),
        help="Date prefix in YYYYMMDD format.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite scaffolded files when they already exist.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the target directory and files without writing them.",
    )
    return parser.parse_args()


def sanitize_slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    if not slug:
        raise ValueError("Slug bos olamaz.")
    return slug


def read_markdown_template(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    match = re.search(r"```markdown\n(.*?)\n```", text, flags=re.DOTALL)
    return match.group(1).strip() if match else text.strip()


def render_request(title: str, mode: str, request: str) -> str:
    lines = [
        "# Request",
        "",
        f"- Title: {title or 'TBD'}",
        f"- Mode: {mode}",
        "- Source: user-request",
        "",
        "## Input",
    ]
    if request:
        lines.extend(["", request.strip(), ""])
    else:
        lines.extend(["", "- Add the incoming request summary here.", ""])
    return "\n".join(lines).rstrip() + "\n"


def render_requirement_freeze(title: str) -> str:
    return (
        "# Requirement Freeze\n\n"
        f"- Title: {title or 'TBD'}\n"
        "- Goal:\n"
        "- In scope:\n"
        "- Out of scope:\n"
        "- Data / contract:\n"
        "- Acceptance summary:\n"
        "- Assumptions:\n"
    )


def render_requirements() -> str:
    return (
        "# Requirements\n\n"
        "## Functional Requirements\n"
        "- FR-001:\n"
        "- FR-002:\n\n"
        "## Non-Functional Requirements\n"
        "- NFR-001:\n"
        "- NFR-002:\n\n"
        "## Open Questions\n"
        "- None yet.\n"
    )


def render_delivery_handoff() -> str:
    return (
        "# Delivery Handoff\n\n"
        "- Primary files:\n"
        "- Expected checks:\n"
        "- Risks / follow-ups:\n"
    )


def render_plan_review() -> str:
    return (
        "## Plan Review Verdict\n"
        "- Verdict:\n"
        "- Scope challenge:\n"
        "- What already exists:\n"
        "- Test gaps:\n"
        "- Failure modes:\n"
        "- Required revisions:\n"
        "- Not in scope:\n"
    )


def render_test_plan() -> str:
    return (
        "# Test Plan\n\n"
        "## Target Behaviors\n"
        "- TB-001:\n"
        "- TB-002:\n\n"
        "## Unit Tests\n"
        "- UT-001:\n"
        "- UT-002:\n\n"
        "## Integration / QA Focus\n"
        "- IQ-001:\n"
        "- IQ-002:\n\n"
        "## Failure Modes\n"
        "- FM-001:\n"
        "- FM-002:\n"
    )


def render_clarifications() -> str:
    return (
        "# Clarifications\n\n"
        "## Questions\n"
        "- Q1:\n"
        "- Q2:\n\n"
        "## Answers\n"
        "- A1:\n"
        "- A2:\n"
    )


def render_analysis_review() -> str:
    return (
        "## Analysis Review Verdict\n"
        "- Verdict:\n"
        "- Strong parts:\n"
        "- Gaps:\n"
        "- Missing clarifications:\n"
        "- Required revisions:\n"
    )


def render_code_review() -> str:
    return (
        "## Code Review Verdict\n"
        "- Verdict:\n"
        "- Critical findings:\n"
        "- Warnings:\n"
        "- Suggested fixes:\n"
    )


def render_qa_report() -> str:
    return (
        "## QA Verdict\n"
        "- Verdict:\n"
        "- AC coverage:\n"
        "- Failing areas:\n"
        "- Regression risk:\n"
        "- Recommended fixes:\n"
    )


def render_heal_report() -> str:
    return (
        "## Review / Heal Verdict\n"
        "- Finding:\n"
        "- Root cause:\n"
        "- Fix applied:\n"
        "- Validation:\n"
        "- Remaining blocker:\n"
    )


def render_file(name: str, title: str, mode: str, request: str) -> str:
    if name == "request.md":
        return render_request(title, mode, request)
    if name == "clarifications.md":
        return render_clarifications()
    if name == "requirement-freeze.md":
        return render_requirement_freeze(title)
    if name == "prd.md":
        return read_markdown_template(TEMPLATES_DIR / "prd-template.md") + "\n"
    if name == "bad.md":
        return read_markdown_template(TEMPLATES_DIR / "bad-template.md") + "\n"
    if name == "requirements.md":
        return render_requirements()
    if name == "technical-story.md":
        template_name = (
            "compact-technical-story-template.md"
            if mode == "build"
            else "full-technical-story-template.md"
        )
        return read_markdown_template(TEMPLATES_DIR / template_name) + "\n"
    if name == "test-cases.md":
        return read_markdown_template(TEMPLATES_DIR / "test-case-template.md") + "\n"
    if name == "analysis-review.md":
        return render_analysis_review()
    if name == "plan-review.md":
        return render_plan_review()
    if name == "delivery-handoff.md":
        return render_delivery_handoff()
    if name == "test-plan.md":
        return render_test_plan()
    if name == "code-review.md":
        return render_code_review()
    if name == "qa-report.md":
        return render_qa_report()
    if name == "heal-report.md":
        return render_heal_report()
    raise ValueError(f"Beklenmeyen dosya: {name}")


def main() -> int:
    args = parse_args()
    slug = sanitize_slug(args.slug)
    work_item_dir = WORK_ITEMS_DIR / f"{args.date}-{slug}"

    if args.dry_run:
        print(work_item_dir.relative_to(ROOT))
        for filename in MODE_FILES[args.mode]:
            print(f"- {filename}")
        return 0

    work_item_dir.mkdir(parents=True, exist_ok=True)

    for filename in MODE_FILES[args.mode]:
        target = work_item_dir / filename
        if target.exists() and not args.force:
            continue
        target.write_text(
            render_file(filename, args.title.strip(), args.mode, args.request),
            encoding="utf-8",
        )

    print(work_item_dir.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
