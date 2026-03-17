# Plan Review Checklist

## Step 0: Scope Challenge

- Bu işi daha küçük bir değişiklik setiyle çözmek mümkün mü?
- Repo'da zaten benzer davranışı sağlayan modül, helper, service veya pattern var mı?
- Plan 8'den fazla dosyaya veya 2'den fazla yeni abstraction'a yayılıyor mu?
- Bu işin içinde gizlice genişleyen ikinci bir feature var mı?

## Architecture

- Veri akışı ve ana integration noktaları görünür mü?
- Yeni codepath veya branch'ler net mi?
- Domain/business rule etkileri capture edilmiş mi?
- Kullanıcıya net hata davranışı tanımlı mı?

## Test Review

- Her AC için en az bir test yaklaşımı yazılmış mı?
- Hangi davranış unit test ile, hangisi integration/QA ile doğrulanacak belli mi?
- Mevcut test dosyaları reuse edilebiliyor mu?
- Sadece happy path değil, negatif ve boundary senaryolar da düşünülmüş mü?

## Failure Modes

- Yeni codepath timeout/race/invalid input/stale data durumlarında nasıl bozulur?
- Bu failure mode için test var mı?
- Error handling var mı?
- Sessiz bozulma ihtimali var mı?

## Required Sections

- `What already exists`
- `Not in scope`
- `Failure modes`
- `Test plan`
