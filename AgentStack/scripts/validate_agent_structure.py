#!/usr/bin/env python3

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
GITHUB_DIR = ROOT / ".github"

ERRORS: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        ERRORS.append(message)


def read_text(path: Path) -> str:
    try:
        return path.read_text()
    except Exception as exc:
        ERRORS.append(f"{path.relative_to(ROOT)} okunamadi: {exc}")
        return ""


def validate_plugin() -> dict:
    plugin_path = GITHUB_DIR / "plugin.json"
    require(plugin_path.exists(), ".github/plugin.json eksik")
    if not plugin_path.exists():
        return {}
    try:
        data = json.loads(plugin_path.read_text())
    except Exception as exc:
        ERRORS.append(f".github/plugin.json parse edilemedi: {exc}")
        return {}

    for key in ("name", "version", "description", "agents", "skills"):
        require(key in data, f"plugin.json `{key}` eksik")
    require(
        "sarp-builder" in data.get("agents", []),
        "plugin.json içinde `sarp-builder` agent'i listelenmeli",
    )
    return data


def validate_agent_file() -> None:
    agent_path = GITHUB_DIR / "agents" / "sarp-builder.agent.md"
    require(agent_path.exists(), "agents/sarp-builder.agent.md eksik")
    if not agent_path.exists():
        return
    text = read_text(agent_path)
    for mode in ("analyze", "plan", "build", "full", "heal"):
        require(
            mode in text, f"sarp-builder.agent.md içinde `{mode}` modu tanimli olmali"
        )
    require(
        "Requirement Freeze" in text,
        "sarp-builder.agent.md Requirement Freeze mantigini icermeli",
    )
    require(
        "Approval Gates" in text,
        "sarp-builder.agent.md approval gate mantigini icermeli",
    )
    require(
        "unit test" in text.lower(),
        "sarp-builder.agent.md unit test beklentisini tanimlamali",
    )
    require(
        "code-review-stage" in text,
        "sarp-builder.agent.md full flow icinde code-review-stage icermeli",
    )
    require(
        "qa-agent" in text, "sarp-builder.agent.md full flow icinde qa-agent icermeli"
    )
    require(
        "plan-review-stage" in text,
        "sarp-builder.agent.md kod oncesi plan-review-stage icermeli",
    )
    require(
        ".github/work-items/" in text,
        "sarp-builder.agent.md artefact yazim konumunu tanimlamali",
    )


def validate_instructions() -> None:
    for rel in (
        "copilot-instructions.md",
        "instructions/sarp-guardrails.instructions.md",
        "instructions/sarp-mode-selection.instructions.md",
        "context/architecture.md",
        "context/repo-conventions.md",
        "context/prompt-catalog.md",
        "work-items/README.md",
    ):
        path = GITHUB_DIR / rel
        require(path.exists(), f"{rel} eksik")

    instructions_text = read_text(GITHUB_DIR / "copilot-instructions.md")
    require(
        ".github/work-items/" in instructions_text,
        "copilot-instructions.md work-items artefact konumunu aciklamali",
    )
    require(
        "guncel mi diye kontrol et" in instructions_text
        or "güncel mi diye kontrol et" in instructions_text,
        "copilot-instructions.md architecture context icin freshness kontrolunu tanimlamali",
    )
    require(
        "bootstrap_work_item.py" in instructions_text,
        "copilot-instructions.md work-item bootstrap script'ini tanimlamali",
    )
    require(
        "run_project_checks.sh" in instructions_text,
        "copilot-instructions.md local verify script'ini tanimlamali",
    )
    require(
        "explicit onay" in instructions_text or "explicit approval" in instructions_text,
        "copilot-instructions.md coding oncesi explicit onayi tanimlamali",
    )
    require(
        "unit test" in instructions_text.lower(),
        "copilot-instructions.md unit test zorunlulugunu tanimlamali",
    )

    architecture_text = read_text(GITHUB_DIR / "context" / "architecture.md")
    require(
        "Workflow independent: yes" in architecture_text,
        "context/architecture.md workflow-independent oldugunu acikca belirtmeli",
    )
    require(
        "Last reviewed on:" in architecture_text,
        "context/architecture.md last reviewed metadata icermeli",
    )


def validate_no_legacy_dirs_in_active_github() -> None:
    for rel in (
        "pipeline-state",
        "skills/ba-analysis",
        "skills/code-agent",
        "skills/code-review-agent",
        "skills/code-reviewer",
        "skills/repo-context",
        "skills/test-validator",
    ):
        require(
            not (GITHUB_DIR / rel).exists(),
            f".github/{rel} aktif yapida bulunmamali; legacy-github altina tasinmali",
        )


def validate_skills(plugin: dict) -> None:
    skills = plugin.get("skills", [])
    require(bool(skills), "plugin.json skills listesi bos olamaz")
    for skill in skills:
        path = GITHUB_DIR / "skills" / skill / "SKILL.md"
        require(path.exists(), f"skill eksik: {path.relative_to(ROOT)}")
        if path.exists():
            text = read_text(path)
            require(
                "name:" in text.split("---", 2)[1] if text.startswith("---") else False,
                f"{path.relative_to(ROOT)} frontmatter eksik veya bozuk",
            )

    analysis_skill = GITHUB_DIR / "skills" / "analysis-story-generator" / "SKILL.md"
    if analysis_skill.exists():
        text = read_text(analysis_skill)
        require(
            "Template Kullanımı" in text,
            "analysis-story-generator template kullanimini tanimlamali",
        )
        require(
            "analysis-reviewer" in text,
            "analysis-story-generator analysis-reviewer handoff'unu tanimlamali",
        )
        require(
            "plan-review-stage" in text,
            "analysis-story-generator plan-review-stage netligini tanimlamali",
        )
        require(
            "bootstrap_work_item.py" in text,
            "analysis-story-generator work-item bootstrap script'ini tanimlamali",
        )
        for rel in (
            "references/prd-template.md",
            "references/bad-template.md",
            "references/compact-technical-story-template.md",
            "references/full-technical-story-template.md",
            "references/test-case-template.md",
        ):
            require(
                (analysis_skill.parent / rel).exists(),
                f"analysis-story-generator template dosyasi eksik: {rel}",
            )

    analysis_reviewer = GITHUB_DIR / "skills" / "analysis-reviewer" / "SKILL.md"
    if analysis_reviewer.exists():
        text = read_text(analysis_reviewer)
        require(
            "analysis-review.md" in text,
            "analysis-reviewer output dosyasini tanimlamali",
        )
        require(
            "plan-review-stage" in text,
            "analysis-reviewer plan-review-stage handoff'unu tanimlamali",
        )
        require(
            (analysis_reviewer.parent / "references" / "review-checklist.md").exists(),
            "analysis-reviewer checklist dosyasi eksik",
        )

    plan_review_skill = GITHUB_DIR / "skills" / "plan-review-stage" / "SKILL.md"
    if plan_review_skill.exists():
        text = read_text(plan_review_skill)
        require(
            "plan-review.md" in text,
            "plan-review-stage plan-review.md artefact'ini tanimlamali",
        )
        require(
            "test-plan.md" in text,
            "plan-review-stage test-plan.md artefact'ini tanimlamali",
        )
        require(
            (plan_review_skill.parent / "references" / "review-checklist.md").exists(),
            "plan-review-stage checklist dosyasi eksik",
        )

    delivery_skill = GITHUB_DIR / "skills" / "delivery-agent" / "SKILL.md"
    if delivery_skill.exists():
        text = read_text(delivery_skill)
        require(
            "story contract" in text.lower(),
            "delivery-agent story contract kurali icermeli",
        )
        require(
            ".github/context/architecture.md" in text,
            "delivery-agent architecture artefact'ini okumayi tanimlamali",
        )
        require(
            "technical-story.md" in text,
            "delivery-agent technical-story artefact'ini yazmayi tanimlamali",
        )
        require(
            "approve/onay" in text or "onay" in text.lower(),
            "delivery-agent coding oncesi kullanici onayini tanimlamali",
        )
        require(
            "bootstrap_work_item.py" in text,
            "delivery-agent work-item bootstrap script'ini kullanmali",
        )
        require(
            "run_project_checks.sh" in text,
            "delivery-agent local verify script'ini tanimlamali",
        )
        require(
            "unit test" in text.lower(),
            "delivery-agent unit test beklentisini tanimlamali",
        )

    engineering_skill = GITHUB_DIR / "skills" / "engineering-context" / "SKILL.md"
    if engineering_skill.exists():
        text = read_text(engineering_skill)
        require(
            ".github/work-items/" in text,
            "engineering-context work-items klasorunu tanimlamali",
        )
        require(
            "workflow'a ozel bir artefact degildir" in text
            or "workflow'a özel bir artefact değildir" in text,
            "engineering-context architecture.md'nin workflow-bagimsiz oldugunu tanimlamali",
        )
        require(
            "Güncellik Kontrolü" in text,
            "engineering-context guncellik kontrolu adimini tanimlamali",
        )
        for rel in (
            "references/architecture-template.md",
            "references/repo-conventions-template.md",
            "references/repo-reading-checklist.md",
        ):
            require(
                (engineering_skill.parent / rel).exists(),
                f"engineering-context referans dosyasi eksik: {rel}",
            )

        architecture_template = read_text(
            engineering_skill.parent / "references" / "architecture-template.md"
        )
        require(
            "Workflow independent: yes" in architecture_template,
            "architecture template workflow-independent metadata icermeli",
        )

    code_review_skill = GITHUB_DIR / "skills" / "code-review-stage" / "SKILL.md"
    if code_review_skill.exists():
        text = read_text(code_review_skill)
        require(
            "code-review.md" in text, "code-review-stage rapor dosyasini tanimlamali"
        )
        require(
            "unit test" in text.lower(),
            "code-review-stage unit test gap kontrolunu tanimlamali",
        )
        require(
            "AUTO-FIX" in text and "ASK" in text,
            "code-review-stage fix-first AUTO-FIX/ASK siniflandirmasini tanimlamali",
        )
        require(
            (code_review_skill.parent / "references" / "review-checklist.md").exists(),
            "code-review-stage checklist dosyasi eksik",
        )

    qa_skill = GITHUB_DIR / "skills" / "qa-agent" / "SKILL.md"
    if qa_skill.exists():
        text = read_text(qa_skill)
        require("qa-report.md" in text, "qa-agent rapor dosyasini tanimlamali")
        require(
            "unit test" in text.lower(),
            "qa-agent unit test completeness kontrolunu tanimlamali",
        )
        require(
            "test-plan.md" in text,
            "qa-agent test-plan artefact'ini kullanmayi tanimlamali",
        )
        require(
            "diff-aware" in text.lower() and "route-aware" in text.lower(),
            "qa-agent diff-aware ve route-aware test kesfini tanimlamali",
        )
        require(
            (qa_skill.parent / "references" / "test-discovery-checklist.md").exists(),
            "qa-agent test discovery checklist dosyasi eksik",
        )

    heal_skill = GITHUB_DIR / "skills" / "review-heal-agent" / "SKILL.md"
    if heal_skill.exists():
        text = read_text(heal_skill)
        require(
            "heal-report.md" in text, "review-heal-agent rapor dosyasini tanimlamali"
        )
        require(
            "run_project_checks.sh" in text,
            "review-heal-agent local verify script'ini tanimlamali",
        )

    for domain in (
        "domain-airline-offer",
        "domain-airline-retail",
        "domain-order",
        "domain-transition",
        "domain-ai",
        "domain-delivery",
        "domain-concept",
        "domain-product",
    ):
        guide = GITHUB_DIR / "skills" / domain / "references" / "domain-guide.md"
        require(guide.exists(), f"{domain} domain guide eksik")


def validate_scripts() -> None:
    for rel in (
        "scripts/bootstrap_work_item.py",
        "scripts/run_project_checks.sh",
    ):
        path = GITHUB_DIR / rel
        require(path.exists(), f"{rel} eksik")

    bootstrap_text = read_text(GITHUB_DIR / "scripts" / "bootstrap_work_item.py")
    require(
        "MODE_FILES" in bootstrap_text,
        "bootstrap_work_item.py mode bazli artefact listesi icermeli",
    )
    require(
        "technical-story.md" in bootstrap_text,
        "bootstrap_work_item.py technical-story artefact'ini uretebilmeli",
    )
    require(
        "plan-review.md" in bootstrap_text,
        "bootstrap_work_item.py plan-review artefact'ini uretebilmeli",
    )
    require(
        "test-plan.md" in bootstrap_text,
        "bootstrap_work_item.py test-plan artefact'ini uretebilmeli",
    )

    verify_text = read_text(GITHUB_DIR / "scripts" / "run_project_checks.sh")
    require(
        "compileall" in verify_text,
        "run_project_checks.sh Python syntax kontrolu icermeli",
    )
    require(
        "mvn -B verify" in verify_text or "./mvnw -B verify" in verify_text,
        "run_project_checks.sh Maven verify akisini tanimlamali",
    )
    require(
        "gradle check" in verify_text or "./gradlew check" in verify_text,
        "run_project_checks.sh Gradle check akisini tanimlamali",
    )


def main() -> int:
    plugin = validate_plugin()
    validate_agent_file()
    validate_instructions()
    validate_no_legacy_dirs_in_active_github()
    validate_skills(plugin)
    validate_scripts()

    if ERRORS:
        print("Agent structure validation failed:")
        for err in ERRORS:
            print(f"- {err}")
        return 1

    print("Agent structure validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
