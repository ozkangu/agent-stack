# QA Test Discovery Checklist

## Primary Inputs

- `test-plan.md`
- `technical-story.md`
- `plan-review.md`
- `code-review.md`
- `requirements.md`

## Diff-Aware Discovery

- Değişen dosyalardan etkilenen route, page, API, service veya job surface'ini çıkar
- Komşu regresyon alanlarını ekle
- Mevcut testleri ve boşlukları işaretle

## Route / Surface Awareness

- UI varsa route/page/form/user flow düzeyinde test et
- API varsa request/response/error path düzeyinde test et
- Backend-only işlerde function/service/job/CLI behavior düzeyinde test et

## Report

- Tested surfaces
- AC coverage
- Regression risk
- Environment vs logic ayrımı
