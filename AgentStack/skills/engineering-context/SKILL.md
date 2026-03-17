---
name: engineering-context
description: >
  Use when code will be written, stories will be planned, or requirements need to align with the current repository.
  Extract repo architecture, folder layout, naming conventions, test strategy, build commands, workflows, and local
  engineering guardrails from the actual repository being worked in.
---

# Engineering Context

Bu skill aktif repository'den teknik gerçekliği çıkarır. Statik doküman değil, repo-okuma alışkanlığıdır.

## Artefact Üretimi

Repository doluysa veya anlamlı teknik yapı içeriyorsa aşağıdaki artefact'ları oluştur veya güncelle:

- `.github/context/architecture.md`
- `.github/context/repo-conventions.md`

Bu dosyalar gelecekteki agent oturumları için sıkıştırılmış engineering memory görevi görür.

`architecture.md` workflow'a özel bir artefact değildir. Repository için ortak teknik referanstır.

Davranış:

- Dosya yoksa oluştur
- Dosya varsa önce güncellik kontrolü yap
- İçerik repo gerçekliğiyle uyumluysa yeniden yazma
- Sadece mimari, klasör yapısı, ana akışlar veya entegrasyonlar anlamlı biçimde değiştiyse güncelle
- Güncellendiğinde `Last reviewed on` ve gerekiyorsa `Last reviewed by` alanlarını yenile

Ayrıca istek bazlı çalışma dokümanları için hedef klasör yapısı şudur:

- `.github/work-items/<YYYYMMDD>-<slug>/`

Bu klasör engineering memory değildir; işe özel artefact paketidir.

Yeni iş klasörü açılması gerekiyorsa varsayılan iskelet komutu:

- `python3 .github/scripts/bootstrap_work_item.py <mode> <slug>`

## Oku

- `AGENTS.md`, `README*`, `docs/`
- build/config dosyaları: `pyproject.toml`, `package.json`, `pom.xml`, `build.gradle`, `Dockerfile`
- test klasörleri ve örnek testler
- `.github/workflows/` varsa
- ana source tree

## Çıkar

- dil/framework
- modül ve klasör yapısı
- naming conventions
- test komutları ve test pattern'i
- lint/typecheck/quality komutları
- API/event/DTO pattern'i
- branch/PR/CI beklentileri

## Güncellik Kontrolü

`architecture.md` ve `repo-conventions.md` mevcutsa önce şunları kontrol et:

- ana klasör yapısı değişmiş mi
- temel build/test araçları değişmiş mi
- yeni ana modül veya servis eklenmiş mi
- önemli workflow/integration değişikliği olmuş mu

Belirgin drift yoksa dosyayı olduğu gibi kullan.

## Kullanım

- `analysis-story-generator` için implementation-aware story üretir
- `delivery-agent` için güvenli default komutlar ve path'ler verir
- `review-heal-agent` için kalite beklentilerini sağlar
- Dil tespitine göre `bash .github/scripts/run_project_checks.sh` komutunun uygunluğunu değerlendirir

## Referanslar

- architecture template: `references/architecture-template.md`
- conventions template: `references/repo-conventions-template.md`
- repo reading checklist: `references/repo-reading-checklist.md`

## Çıktı Formatı

```markdown
## Engineering Context Snapshot
- Stack:
- Architecture:
- Naming:
- Build/Test:
- Key constraints:
```
