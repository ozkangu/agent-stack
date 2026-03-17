---
name: requirement-clarifier
description: >
  Use when a requirement, analyst note, or developer request has blocker-level ambiguity that would affect
  scope, acceptance criteria, data contracts, business rules, or implementation choices. Ask only the minimum
  number of clarification questions, then produce an approved baseline summary.
---

# Requirement Clarifier

Bu skill sadece blocker seviyesindeki belirsizlikleri kapatır.

## Ne Zaman Kullanılır

- Scope net değilse
- Input/output formatı net değilse
- Business rule veya validation eksikse
- Actor / kullanıcı rolü belirsizse
- Acceptance criteria çıkarılamıyorsa
- Repo üzerinde riskli karar gerektiriyorsa

## Kurallar

- En fazla 5 soru sor
- Her soru karar verdiren ve spesifik olsun
- "Başka eklemek istediğiniz var mı?" gibi genel sorular sorma
- Soruları adım adım ilerlet; önce scope, sonra contract, sonra AC/iş kuralı netleştir
- Cevap sonrası kısa bir `Approved Baseline` özeti çıkar
- Özeti kullanıcıya geri söyle ve explicit onay almadan freeze edilmiş kabul etme

## Çıktı Formatı

```markdown
## Clarification Checkpoint
- Sorular:
- Kullanıcı cevapları:
- Halen açık kalan noktalar:

## Approved Baseline
- Amaç:
- Kapsam içi:
- Kapsam dışı:
- Veri kontratı:
- İş kuralları:
- Kabul kriteri özeti:
- Varsayımlar:
```

## Analyst İçin

- Freeformat input'u bozmadan standardize et
- Eksik iş bilgisini business diliyle kapat

## Developer İçin

- Sadece implementasyonu etkileyen teknik belirsizlikleri sor
- Kod yazmaya geçmeden önce "Anladığım bu, onaylıyor musunuz?" checkpoint'i koy

## Requirement Freeze

Analyst veya kullanıcı "tamam", "onaylıyorum", "bunu baz al" dediğinde bunu requirement freeze kabul et.

Freeze sonrası:

- `analyze` ise PRD/BAD/requirements üret
- `plan` ise PRD/BAD/requirements + technical story üret
- `full` ise story üretiminden sonra ikinci bir delivery onayı alıp zincire geç

Artefact yazımı başlayacaksa ilgili klasör önce `python3 .github/scripts/bootstrap_work_item.py <mode> <slug>` ile açılmalıdır.
