# Repository Architecture

## Document Status
- Scope: shared repository reference
- Workflow independent: yes
- Refresh policy: update only when materially stale or when repository architecture changes
- Last reviewed by: agent
- Last reviewed on: 2026-03-15

## Purpose
- This document is the shared technical reference for the repository.
- It is not tied to a single request, work item, or workflow run.
- Agents should read it before planning or implementation and only refresh it when the current repository state no longer matches the document.

## Active Structure
- `.github/agents/`: front-door agent definitions
- `.github/instructions/`: global operating rules and routing logic
- `.github/skills/`: active reusable skills for intake, clarification, analysis, delivery, review, healing, domain context, and engineering context
- `.github/scripts/`: deterministic helpers for project detection, work-item scaffolding, and local verification
- `.github/context/`: agent-facing compressed repository memory
- `legacy-github/`: archived legacy PDLC pipeline-state implementation

## Runtime Flow
1. `@sarp-builder` routes the request into `analyze`, `plan`, `build`, `full`, or `heal`
2. `engineering-context` reads the repository and updates agent memory artefacts
3. `.github/scripts/bootstrap_work_item.py` can create deterministic work-item scaffolds before agent writing starts
4. Optional domain and clarification skills refine the requirement
5. `analysis-story-generator` creates story contracts and planning artefacts
6. `analysis-reviewer` reviews analysis outputs before implementation
7. `plan-review-stage` challenges scope, emits a test plan, and surfaces failure modes before delivery
8. `delivery-agent` implements, `code-review-stage` runs fix-first review, `qa-agent` validates via test-plan or diff-aware discovery, and `review-heal-agent` closes remaining blockers

## Agent-Relevant Boundaries
- Active operating model lives under `.github/`
- Archived pipeline-state assets live under `legacy-github/` and must not drive active behavior

## Integration Points
- `bootstrap_work_item.py`: creates deterministic work-item scaffolds for analyze/plan/build/full/heal flows
- `run_project_checks.sh`: provides a local Python/Java verification entrypoint for delivery and heal flows

## Risks / Constraints
- Active and legacy structures must stay separated
- Story contract is required before implementation
- Analysis outputs need review before being treated as implementation-ready
- Kod içeren işlerde plan review ve test planı delivery öncesi zorunludur
