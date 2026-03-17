---
name: analysis-story-generator
description: >
  Use when an analyst or product owner wants structured outputs from freeform input: PRD, BAD, requirements,
  PBI, technical story, acceptance criteria, test cases, and implementation-ready breakdowns. Triggers on
  requests like analyze, create stories, create PBIs, generate AC, generate test cases, or plan this feature.
---

# Analysis Story Generator

Bu skill freeformat analizi yapılandırılmış delivery artefact'larına çevirir.

## Desteklenen Çıktılar

- PRD özeti
- BAD
- Requirements listesi
- PBI
- Technical story
- Acceptance criteria
- Test cases

## Yazım Konumu

Artefact'ları aşağıdaki klasöre yaz:

- `.github/work-items/<YYYYMMDD>-<slug>/`

Yeni iş klasörü açılacaksa önce şu komutu çalıştır:

- `python3 .github/scripts/bootstrap_work_item.py <mode> <slug>`

En azından aşağıdaki dosyalardan gerekenleri üret:

- `request.md`
- `requirement-freeze.md`
- `prd.md`
- `bad.md`
- `requirements.md`
- `technical-story.md`
- `test-cases.md`
- `delivery-handoff.md`

## Davranış

- `analyze` modunda PRD/BAD/requirements üret
- `plan` modunda PRD/BAD/requirements + PBI, technical story, AC ve test case üret
- `build` modunda compact technical story üretimi için kullanılabilir
- Kullanıcının istemediği artefact'ı zorla üretme
- Engineering context ve domain skill bilgilerini story diline yansıt
- Üretim sonrası `analysis-reviewer` ile review edilecek şekilde yaz
- Kod içeren işlerde `plan-review-stage` tarafından test planına dönüştürülebilecek netlikte yaz
- `analyze` ve `plan` modunda çıktıları dosyaya yaz; yalnızca chat mesajında bırakma
- Kod içeren işlerde `technical-story.md` oluşmadan implementasyon-ready deme
- Bootstrapped dosya iskeletlerini tamamen silip yeniden üretmek yerine içeriklerini doldur

## Template Kullanımı

Şu şablonları kullan:

- PRD: `references/prd-template.md`
- BAD: `references/bad-template.md`
- Compact technical story: `references/compact-technical-story-template.md`
- Full technical story: `references/full-technical-story-template.md`
- Test cases: `references/test-case-template.md`

## Story Kalitesi

Her technical story şunları içermeli:

- hedef iş değeri
- etkilenen modül/katman
- acceptance criteria
- test beklentisi
- kısıtlar / dokunulmaması gereken alanlar

Küçük geliştirmelerde bile en az compact story üret.

## Review Handoff

Çıktıyı review'e verirken aşağıdaki soruların cevabı görünür olmalı:

- build'e geçilebilir mi?
- clarification gerekiyor mu?
- data/input-output contract net mi?
- AC'ler test edilebilir mi?

## Analyst Kullanımı

- Analyst notundan önce requirement mantığını kur
- Belirsizlik kalmışsa `Approved Baseline` varsayımlarını açıkça göster

## Developer Geçişi

Kullanıcı onay verdiyse delivery için kısa handoff üret:

```markdown
## Delivery Handoff
- Scope:
- Primary files/areas:
- Risks:
- Tests to add/run:
```
