# Repository Conventions

## Naming
- Active front-door agent: `sarp-builder`
- Active skill folders use lowercase kebab-case
- Domain skills use `domain-*`

## File / Folder Patterns
- Active agent operating model stays under `.github/`
- Legacy PDLC assets stay under `legacy-github/`
- Analysis templates live under `analysis-story-generator/references/`
- Deterministic helper scripts live under `.github/scripts/`

## Build / Test / Lint
- Structure validation: `python3 .github/scripts/validate_agent_structure.py`
- Local verification entrypoint: `bash .github/scripts/run_project_checks.sh`

## Delivery Rules
- Treat `.github/context/architecture.md` as shared repository memory, not a workflow document
- Check whether `.github/context/architecture.md` and `.github/context/repo-conventions.md` are still current before rewriting them
- Generate or refresh `.github/context/architecture.md` and `.github/context/repo-conventions.md` when repo structure materially changes
- Do not reintroduce legacy PDLC directories under active `.github/`
- Build tasks require at least a compact technical story
- Analyze/plan/full outputs must pass analysis review before implementation
- Kod içeren işler plan review ve test plan artefact'ı üretmelidir
- Create new work-item folders with `python3 .github/scripts/bootstrap_work_item.py <mode> <slug>` before writing artefacts
- Prefer `bash .github/scripts/run_project_checks.sh` as the first local verification pass for Python/Java repos
- QA varsa önce `test-plan.md`, yoksa diff-aware keşif ile test yüzeyi çıkarılmalıdır
