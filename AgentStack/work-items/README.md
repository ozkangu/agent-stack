# Work Items

Bu klasör agent'in istek bazlı ürettiği doküman paketleri içindir.

## Amaç

- Analiz, story, review, QA ve heal artefact'larını aynı iş altında toplamak
- Pipeline state tutmadan iş bazlı iz bırakmak
- Agent'ın ve kullanıcıların aynı doküman seti üzerinden ilerlemesini sağlamak
- Requirement summary, approval checkpoint ve quality gate'leri görünür tutmak

## İsimlendirme

Her iş için ayrı klasör aç:

- `.github/work-items/<YYYYMMDD>-<slug>/`

Örnek:

- `.github/work-items/20260315-seat-load-forecast/`

## Tipik Dosyalar

- `request.md`
- `clarifications.md`
- `requirement-freeze.md`
- `prd.md`
- `bad.md`
- `requirements.md`
- `technical-story.md`
- `test-cases.md`
- `analysis-review.md`
- `plan-review.md`
- `delivery-handoff.md`
- `test-plan.md`
- `code-review.md`
- `qa-report.md`
- `heal-report.md`

Her işte tüm dosyalar zorunlu değildir. Mod ve işin boyutuna göre sadece gerekenler üretilir.

Kod içeren işlerde minimum beklenti:

- Requirement veya story özeti kullanıcıya geri söylenmiş olmalı
- Approval checkpoint görünür olmalı
- Kod öncesi plan review özeti görünür olmalı
- Unit test etkisi dokümante edilmiş olmalı
- QA için test-plan artefact'ı bulunmalı
- Code review çıktısı bulunmalı
