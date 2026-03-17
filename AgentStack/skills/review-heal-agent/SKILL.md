---
name: review-heal-agent
description: >
  Use when code needs review, validation, auto-fix, healing, or regression recovery. Triggers on review this,
  heal this branch, fix failing tests, address review comments, debug regression, or validate implementation.
---

# Review Heal Agent

Bu skill review, test validation ve auto-fix/heal akışını yönetir.

> `full` modda bu skill tipik olarak `code-review-stage` ve `qa-agent` sonrasında çalışır.

## Kullanım Senaryoları

- Code review bulgusu
- Failing unit/integration test
- Regression
- Scope dışı değişiklik
- Test coverage açığı
- Review sonrası otomatik düzeltme

## İşleyiş

1. Önce root cause çıkar
2. Issue'yu sınıflandır:
   - logic bug
   - test gap
   - environment issue
   - naming/convention issue
   - scope/orphan issue
3. Düzeltilebiliyorsa düzelt
4. Önce mümkünse `bash .github/scripts/run_project_checks.sh`, sonra ilgili testleri tekrar çalıştır
5. Kısa verdict ver

`code-review-stage` veya `qa-agent` fix-first akışında açık kalan `ASK` ve blocker bulguları burada kapatılır.

## Girdi Kaynakları

- `code-review-stage` bulguları
- `qa-agent` verdict'i
- test çıktıları
- regression sinyalleri
- `code-review.md` içindeki `Needs input` / `Suggested fixes`

## Kural

- Environment problemini ürün hatası gibi sunma
- Küçük review bulgusunda kullanıcıyı gereksiz yere durdurma
- Kritik risk varsa açık şekilde blocker de

## Çıktı

```markdown
## Review / Heal Verdict
- Finding:
- Root cause:
- Fix applied:
- Validation:
- Remaining blocker:
```

Bu raporu ilgili iş klasörüne yaz:

- `.github/work-items/<YYYYMMDD>-<slug>/heal-report.md`
