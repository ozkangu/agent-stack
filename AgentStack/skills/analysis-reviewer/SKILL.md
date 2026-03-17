---
name: analysis-reviewer
description: >
  Use when PRD, BAD, requirements, technical stories, acceptance criteria, or test cases have been generated and
  need an automatic quality review before being considered final or implementation-ready. Triggers after analyze,
  plan, and full mode analysis outputs.
---

# Analysis Reviewer

Bu skill analiz çıktılarının kalite kapısıdır.

## Ne Zaman Kullanılır

- PRD üretildiyse
- BAD üretildiyse
- requirements listesi çıktıysa
- technical story / PBI / AC / test case üretildiyse

## İnceleme Alanları

- scope netliği
- çelişki / ambiguity
- eksik acceptance criteria
- implementation readiness
- domain business rule uyumu
- engineering context uyumu
- test edilebilirlik

## Review Sonucu

Üç verdict'ten biri ver:

- `PASS` → çıktı kullanılabilir
- `REVISE` → eksik/gap var, düzelt
- `BLOCKED` → clarification olmadan ilerlenemez

## Çıktı Formatı

```markdown
## Analysis Review Verdict
- Verdict:
- Strong parts:
- Gaps:
- Missing clarifications:
- Required revisions:
```

Bu raporu ilgili iş klasörüne yaz:

- `.github/work-items/<YYYYMMDD>-<slug>/analysis-review.md`

## Kural

- Eksik AC varsa implementation-ready deme
- Data contract belirsizse PASS verme
- Büyük işte PRD/BAD/story arasında tutarsızlık varsa REVISE de
- Kod içeren işlerde PASS sonrası `plan-review-stage` handoff'u bekle
