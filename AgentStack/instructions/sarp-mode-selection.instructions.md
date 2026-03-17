---
description: SARP mode selection ve skill yükleme kuralları.
applyTo: "**"
---

# SARP Mode Selection

`@sarp-builder` gelen isteği aşağıdaki modlardan birine yönlendirir:

- `analyze`: analyst freeformat input, requirement analizi, PRD/BAD/requirements
- `plan`: analysis + technical story, PBI, AC, test case
- `build`: kısa ve net geliştirme isteği
- `full`: clarification + analysis/plan + analysis review + plan review + build + code review + QA + heal
- `heal`: review bulgusu, failing test, regression, scope düzeltme

## Seçim Kuralları

- Tek dosya / küçük değişiklik / kısa net istek → `build`
- Business analizi / requirement metni / "analiz et" → `analyze`
- Story/PBI/AC/test case isteği → `plan`
- "analiz et ve story oluştur" → `plan`
- "uçtan uca yap", "full götür", "tamamını hallet" → `full`
- "fix et", "heal et", "neden fail", "review bulgularını düzelt" → `heal`
- ML + data + UI + backend birleşimi → varsayılan `full`
- Prediction / training / inference ve veri contract'ı içeren işler → clarification zorunlu

## Skill Yükleme

- Her modda önce `engineering-context` yüklenir
- Domain tahmini yapılabiliyorsa ilgili `domain-*` skill'i yüklenir
- Clarification sadece blocker seviyesinde belirsizlik varsa `requirement-clarifier` ile yapılır
- Kod içeren her modda `analysis-story-generator` story contract üretimi için devreye girebilir
- `analyze`, `plan` ve `full` modlarında `analysis-reviewer` otomatik devreye girer
- Kod içeren her modda delivery öncesi `plan-review-stage` devreye girer

## Çıktı Seviyesi

- `build`: minimum gerekli çıktı + compact technical story
- `analyze`: kod yok, iş ve kapsam çıktısı var
- `plan`: PRD/BAD/requirements + implementation-ready story + plan review + test çıktısı var
- `full`: requirement freeze + PRD/BAD/requirements + story + analysis review + plan review + build + code review + QA + heal

## Artefact Konumu

- Kalıcı repo context dosyaları: `.github/context/`
- İstek bazlı artefact'lar: `.github/work-items/<YYYYMMDD>-<slug>/`
- `build`: en az `technical-story.md`, `plan-review.md`, `test-plan.md`, gerekiyorsa `delivery-handoff.md`
- `analyze`: `request.md`, `requirement-freeze.md`, `prd.md`, `bad.md`, `requirements.md`, `analysis-review.md`
- `plan`: analyze çıktıları + `technical-story.md`, `test-cases.md`, `plan-review.md`, `test-plan.md`
- `full`: plan çıktıları + `code-review.md`, `qa-report.md`, `heal-report.md`

## Story Contract Eşiği

- `build`: compact story zorunlu
- `plan`: full technical story zorunlu
- `full`: PRD/BAD + requirements + full technical story zorunlu

## Review Gate

- `analyze`: çıktı review sonrası final kabul edilir
- `plan`: story seti ve plan review sonrası implementation-ready kabul edilir
- `full`: build başlamadan önce analysis/story review ve plan review tamamlanır; build sonrası code review ve QA ayrı agent'larla çalışır
