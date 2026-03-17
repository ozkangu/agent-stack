---
name: plan-review-stage
description: >
  Use after analysis review and before delivery whenever code may be written. Challenge scope,
  identify existing reusable code, force an explicit test plan, and surface failure modes before
  implementation starts.
---

# Plan Review Stage

Bu skill kod öncesi engineering-style execution review kapısıdır.

## Ne Zaman Kullanılır

- `build` modunda compact story üretildiyse
- `plan` modunda implementation-ready story seti çıktıysa
- `full` modunda delivery başlamadan hemen önce

## Amaç

- Scope'u gereksiz büyütmemek
- Mevcut kod/repo pattern'lerinden reuse fırsatlarını görünür yapmak
- Test planını delivery öncesi netleştirmek
- Sessiz production failure risklerini önceden yakalamak

## İnceleme Alanları

- minimum viable scope
- mevcut çözüm/reuse alanları
- dosya sayısı / abstraction sayısı / complexity smell
- veri akışı ve integration noktaları
- acceptance criteria -> test traceability
- unit test, integration test ve QA odağı
- yeni codepath'ler için failure mode'lar
- açıkça ertelenen işler (`Not in scope`)

## Zorunlu Çıktılar

Bu iki dosyayı ilgili iş klasörüne yaz:

- `.github/work-items/<YYYYMMDD>-<slug>/plan-review.md`
- `.github/work-items/<YYYYMMDD>-<slug>/test-plan.md`

## Review Sonucu

Üç verdict'ten biri ver:

- `PASS` → plan delivery'e hazır
- `REVISE` → plan/story daraltılmalı veya netleşmeli
- `BLOCKED` → clarification veya user decision olmadan ilerlenemez

## Kural

- `plan-review.md` ve `test-plan.md` yazılmadan delivery'e geçme
- 8'den fazla dosya veya 2'den fazla yeni servis/sınıf gerekiyorsa bunu complexity smell olarak challenge et
- Var olan modül/flow aynı işi kısmen çözüyorsa "What already exists" altında yaz
- Her yeni codepath için en az 1 failure mode yaz
- Failure mode için test yoksa ve sessiz kalıyorsa blocker koy
- Kullanıcıya recommendation ile seçenek sun; onay almadan tartışmalı yön seçme

## Çıktı Formatı

```markdown
## Plan Review Verdict
- Verdict:
- Scope challenge:
- What already exists:
- Architecture notes:
- Test gaps:
- Failure modes:
- Required revisions:
- Not in scope:
```

`test-plan.md` minimum olarak şunları içermeli:

```markdown
# Test Plan

## Target Behaviors
- TB-001:

## Unit Tests
- UT-001:

## Integration / QA Focus
- IQ-001:

## Failure Modes
- FM-001:
```

## Referans

- `references/review-checklist.md`
