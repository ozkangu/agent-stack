---
name: qa-agent
description: >
  Use after code review in full-delivery flows to run a dedicated QA pass. Focus on acceptance criteria coverage,
  test completeness, regression risk, environment issues versus logic issues, and release readiness.
---

# QA Agent

Bu skill full delivery akışında code review sonrası çalışan ayrı QA agent'ıdır.

## Test Keşfi

QA başlamadan önce test yüzeyini şu sırayla çıkar:

1. Varsa `.github/work-items/<YYYYMMDD>-<slug>/test-plan.md` dosyasını primary input olarak oku
2. `technical-story.md`, `plan-review.md`, `code-review.md` ve `requirements.md` ile hedef davranışları teyit et
3. Test planı eksikse veya yetersizse değişen dosyalardan etkilenen yüzeyleri çıkar:
   - UI/route/controller dosyaları → etkilenen sayfa/akış/API route
   - service/use-case/job dosyaları → etkilenen iş kuralları ve branch'ler
   - model/schema/config dosyaları → validation, mapping, contract etkisi
   - test dosyaları → mevcut coverage ve açıklar
4. Hedef yüzeyi `route-aware` veya `surface-aware` şekilde daralt:
   - Web flow varsa ilgili route/page/form akışlarına odaklan
   - UI yoksa ilgili API, job, function veya command surface'ine odaklan
5. Diff'ten gelen yüzeyi komşu regresyon alanlarıyla birlikte test et; sadece doğrudan değişen dosyayla sınırlı kalma

## Kontrol Alanları

- `test-plan.md` veya eşdeğer plan artefact'ına uyum
- acceptance criteria coverage
- test completeness
- unit test completeness
- regression risk
- environment issue vs logic issue ayrımı
- release/readiness summary
- diff-aware / route-aware test kapsamı

## Çıktı

```markdown
## QA Verdict
- Verdict:
- Tested surfaces:
- AC coverage:
- Failing areas:
- Regression risk:
- Recommended fixes:
```

Bu raporu ilgili iş klasörüne yaz:

- `.github/work-items/<YYYYMMDD>-<slug>/qa-report.md`

## Kural

- Varsa `.github/work-items/<YYYYMMDD>-<slug>/test-plan.md` dosyasını primary QA input olarak kullan
- `test-plan.md` yetersizse diff-aware fallback ile test yüzeyini açıkça çıkar ve rapora yaz
- Web veya API işlerinde etkilenen route/surface'leri tek tek say
- AC test edilmiyorsa PASS verme
- Davranış değişmiş ama unit test eklenmemiş/güncellenmemişse PASS verme
- Environment issue ile ürün hatasını karıştırma
- Kritik regression riski varsa blocker koy
