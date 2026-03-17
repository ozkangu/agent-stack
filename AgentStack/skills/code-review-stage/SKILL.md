---
name: code-review-stage
description: >
  Use after implementation in full-delivery flows to run a dedicated code review pass. Focus on scope adherence,
  code quality, architecture fit, security, maintainability, and implementation gaps before QA starts.
---

# Code Review Stage

Bu skill implementation sonrası çalışan ayrı code review agent'ıdır.
`full` modda zorunludur; `build` modunda da teslim öncesi en az bir review geçişi olarak kullanılır.

## İnceleme Sırası

1. `technical-story.md`, `plan-review.md`, `test-plan.md` ve ilgili değişiklik setini oku
2. Önce kritik alanları tara: scope sapması, güvenlik, robustness, silent failure, test gap
3. Sonra informational alanları tara: naming, maintainability, duplication, minor convention gap
4. Her bulguyu `AUTO-FIX` veya `ASK` olarak sınıflandır
5. Mekanik ve düşük riskli `AUTO-FIX` bulgularını doğrudan düzelt
6. Tartışmalı, kullanıcı davranışını değiştiren veya geniş etkili `ASK` bulgularını kullanıcı onayına bırak
7. Son durumda `code-review.md` raporunu yaz ve QA'ya handoff ver

## Kontrol Alanları

- scope / story contract uyumu
- orphan değişiklik
- engineering-context ve architecture uyumu
- naming / conventions
- security / robustness
- maintainability
- unit test coverage ve test gap
- approved story / requirement freeze uyumu
- failure mode'ların gerçekten kapatılıp kapatılmadığı

## Fix-First Heuristic

- `AUTO-FIX`: naming/convention düzeltmesi, küçük duplication temizliği, eksik düşük riskli guard, mekanik test iyileştirmesi, stale comment, kolay traceability gap
- `ASK`: güvenlik kararı, kullanıcı davranışını etkileyen değişiklik, büyük refactor, scope daraltma/genişletme, veri kontratı kararı, 20+ satırlık riskli fix

Kural:

- Kritik bulgu otomatik düzeltilse bile raporda görünür yaz
- `AUTO-FIX` sonrası ilgili testleri veya doğrulama komutlarını tekrar çalıştır
- `ASK` bulgularını recommendation ile kullanıcıya sun
- Kalan `ASK` veya blocker varsa QA'ya temiz geçti deme

## Çıktı

```markdown
## Code Review Verdict
- Verdict:
- Auto-fixed:
- Needs input:
- Critical findings:
- Warnings:
- Suggested fixes:
```

Bu raporu ilgili iş klasörüne yaz:

- `.github/work-items/<YYYYMMDD>-<slug>/code-review.md`

## Kural

- Kritik bulgu varsa QA'ya temiz geçti deme
- Story contract dışına çıkılmışsa net blocker koy
- İlgili davranış değişikliği için unit test yoksa blocker koy
- Kullanıcı onayı alınmadan başlayan implementasyonu process finding olarak işaretle
- Kodu sadece yorumlayıp bırakma; mekanik bulgular için fix-first yaklaşımı uygula
