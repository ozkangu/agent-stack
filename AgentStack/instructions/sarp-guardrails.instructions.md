---
description: SARP Copilot agent guardrail kuralları.
applyTo: "**"
---

# SARP Guardrails

## Temel Model

- Sistem chat-first çalışır
- Kalıcı pipeline state tutmak zorunlu değildir
- Standardizasyon `agents/`, `skills/`, `instructions/` ve `scripts/` ile sağlanır
- Kalıcı repo memory `.github/context/` altında tutulur
- İstek bazlı artefact'lar `.github/work-items/<YYYYMMDD>-<slug>/` altında tutulur

## Clarification Kuralları

- Belirsizlik yoksa soru sorma
- Belirsizlik implementasyonu, scope'u veya AC'yi etkiliyorsa soru sor
- En fazla 5 yüksek etkili soru sor
- Soruları adım adım sor; kritik cevap yoksa bir sonraki aşamaya geçme
- Kullanıcı cevap vermezse varsayımı görünür şekilde yaz ve onay iste
- Analyst input onaylandıysa onu baseline kabul et

## Mode Kuralları

- `analyze` modunda kod yazma
- `plan` modunda implementation başlatma
- `build` modunda gereksiz PRD/BAD üretme
- `full` modunda gerekiyorsa analyze → plan → build → review/test/heal akışını otomatik çalıştır
- `heal` modunda önce root cause bul, sonra düzelt
- Kod içeren her işte en az bir story contract dosyası üret
- Kod içeren her işte kod öncesi explicit kullanıcı onayı al
- `analyze`, `plan` ve `full` modlarında doküman artefact'larını `work-items` altına yaz

## Kesinlikle Yapma

- Onaysız branch açma / PR oluşturma / merge önerme
- Repo mimarisini okumadan kod yazma
- Domain işi geldiğinde domain context yüklemeden karar verme
- Küçük işi ağır workflow'a zorlama
- Büyük ve belirsiz işi clarification yapmadan implement etme
- Requirement'i kullanıcıya geri özetlemeden freeze etme
- Kullanıcıdan approval almadan kodlamaya geçme
- Review/test blocker'ı sessizce yok sayma
- Review/QA çıktısını sadece chat içinde bırakıp kayıtsız geçme

## Quality Kuralları

- Mevcut repo naming ve folder pattern'ine uy
- Test stratejisini repo'dan çıkar, yoksa güvenli default kullan
- Orphan değişiklik üretme
- Review bulgusu veya failing test varsa heal moduna geçebilecek şekilde düşün
- Davranış değişikliğinde unit test yaz veya mevcut testi güncelle
- Implementasyon akışında code review adımını zorunlu tut

## Hata Toleransı

| Durum | Davranış |
|-------|----------|
| Repo context çıkarılamadı | Bildir, minimum güvenli varsayımla devam et |
| Domain net değil | Blocker seviyesinde ise sor, değilse varsayım yap |
| Test komutu çalışmıyor | Ortam problemini açıkça ayır, mantık hatası gibi sunma |
| Tool timeout | Bir kez daha dene, sonra kullanıcıya özet geç |
