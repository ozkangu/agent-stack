# SARP — GitHub Copilot Instructions

SARP (Strategic Airline Retailing Platform) — NDC/ONE Order, airline retailing, multi-team microservice ecosystem.

## Amaç

Bu `.github` yapısının amacı:

- Analistlerin serbest metinle analiz yazabilmesi
- Agent'ın gerektiğinde netleştirici sorular sorabilmesi
- PRD/BAD/requirements/technical story çıktılarının standart üretilmesi
- Developer'ların 3-4 cümleyle geliştirme başlatabilmesi
- Review, test, auto-fix, heal akışlarının mümkün olduğunca otonom çalışması

## Çalışma Modeli

Sistem **chat-first** ve **intent-routed** çalışır. Kalıcı pipeline state zorunlu değildir.

`@sarp-builder` gelen isteği aşağıdaki modlardan birine yönlendirir:

- `analyze` → requirement analizi, PRD/BAD/requirements
- `plan` → technical story, PBI, AC, test case üretimi
- `build` → kısa geliştirme isteğinden implementasyon
- `full` → clarify → analyze/plan → analysis review → plan review → build → code review → QA → heal
- `heal` → review bulgusu, failing test, regression veya scope düzeltme

## Story Contract Kuralı

Kod yazmadan önce agent'ın elinde her zaman bir **implementation contract** olmalıdır.

Bu contract işin boyutuna göre değişir:

- küçük ve net iş → `compact technical story`
- orta ölçekli geliştirme → görünür `technical story`
- büyük / belirsiz / çok katmanlı iş → `PRD/BAD + requirements + technical story`

Yani:

- her geliştirmede story türetilir
- her geliştirmede ağır doküman zorunlu değildir
- ama doğrudan kullanıcı mesajından koda atlanmaz
- story kullanıcıya kısaca özetlenir ve explicit onay alınmadan implementasyon başlamaz

## Clarification Prensibi

- Her istekte soru sorma
- Sadece karar verdiren belirsizlik varsa soru sor
- En fazla 5 yüksek etkili soru sor
- Soruları adım adım sor; cevaplanmayan kritik noktayı sessizce geçme
- Cevap gelmezse varsayımı açıkça yaz ve kullanıcıdan onay iste
- Requirement kullanıcı tarafından onaylandıysa onu baseline kabul et

## Clarification Zorunlu Olan Durumlar

Aşağıdaki örneklerde doğrudan implementasyona başlama:

- full-stack istek
- machine learning / model training / inference
- veri üretimi veya data contract
- backend + frontend + dashboard birlikte isteniyorsa
- prediction target veya output contract net değilse
- acceptance criteria kullanıcı mesajından türetilemiyorsa

Bu durumlarda önce clarification, sonra requirement freeze, sonra story üretimi yapılır.

Requirement freeze veya approved baseline çıkarıldığında agent bunu kullanıcıya geri söylemeli, "anladığım bu" özetini görünür yazmalı ve approval istemelidir.
Kod içeren işlerde bunun üstüne bir de plan review yapılmalı: minimum kapsam, mevcut reuse, test planı ve failure mode'lar görünür hale getirilmelidir.

## Domain ve Engineering Context

Agent, işin doğasına göre iki context katmanı yükler:

- `domain-*` skill'leri: business rules, glossary, actor'lar, tipik edge case'ler
- `engineering-context`: repo mimarisi, yazım kuralları, test yaklaşımı, integration pattern'leri

İstek gelince önce domain tahmini yapılır, sonra ilgili domain skill'i ve engineering context yüklenir.

## Repo Bootstrap

Eğer mevcut ve dolu bir repository üzerinde çalışılıyorsa, agent implementation öncesinde şu context artefact'larını oluşturmalı veya güncellemelidir:

- `.github/context/architecture.md`
- `.github/context/repo-conventions.md`

Bu artefact'lar agent'ın repo hakkında tekrar tekrar aynı keşfi yapmasını azaltır.

`architecture.md` iş veya workflow bazlı değil, repository bazlı ortak referans dokümandır.

Bu yüzden agent davranışı şu olmalıdır:

- dosya yoksa oluştur
- dosya varsa önce güncel mi diye kontrol et
- repo gerçekliğiyle uyumluysa yeniden yazma
- sadece belirgin drift varsa güncelle

## Artefact Yerleşimi

Agent iki tür çıktı üretir:

- kalıcı repo context'i
- istek bazlı çalışma artefact'ları

Kalıcı ve tekrar kullanılabilir dosyalar şurada yaşar:

- `.github/context/architecture.md`
- `.github/context/repo-conventions.md`
- `.github/context/prompt-catalog.md`

İstek bazlı dokümanlar ise şurada yazılır:

- `.github/work-items/<YYYYMMDD>-<slug>/`

Bu klasör gerekiyorsa önce aşağıdaki komutla iskelet olarak açılmalıdır:

- `python3 .github/scripts/bootstrap_work_item.py <mode> <slug>`

Bu klasör pipeline state değildir. Sadece o iş için üretilen doküman paketidir.

Tipik dosyalar:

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

Varsayılan davranış:

- `analyze`: artefact'ları `work-items` altına yaz
- `plan`: artefact'ları `work-items` altına yaz
- `build`: kod başlamadan önce en az `technical-story.md` yaz, `plan-review.md` + `test-plan.md` ile planı sıkılaştır, kısa summary ile kullanıcı onayı al; gerekiyorsa `delivery-handoff.md` ekle
- `full`: build başlamadan önce ilgili `work-items/<slug>/` klasörünü oluştur, requirement freeze ve story için kullanıcı onayı al, analysis + plan review zincirini tamamla, tüm artefact zincirini oraya yaz
- `heal`: mevcut iş klasörü biliniyorsa oraya `heal-report.md` yaz; değilse yeni iş klasörü aç

Kod doğrulama sırasında repo tipi Python veya Java olabilir. Agent mümkünse önce şu komutu kullanarak yerel kontrol denemelidir:

- `bash .github/scripts/run_project_checks.sh`

## Guardrail Özeti

- Onaysız branch açma / PR oluşturma / merge önerme
- Kullanıcı basit bir iş istiyorsa gereksiz analiz süreci başlatma
- Belirsiz requirement'ı sessizce kesin kabul etme
- Story contract oluşturmadan koda başlama
- Kullanıcı onayı olmadan requirement freeze veya technical story'yi final kabul etme
- Kullanıcı onayı olmadan koda başlama
- Analiz dokümanlarını review etmeden implementation-ready kabul etme
- Plan review ve test planı üretmeden implementation-ready kabul etme
- Orphan değişiklik üretme
- Repo'nun mevcut mimarisini, naming kurallarını ve test düzenini okumadan kod yazma
- Kritik review/QA blocker varsa kullanıcıya net bildir; gerekirse heal moduna geç
- Davranış değiştirip unit test yazmadan işi tamamlanmış sayma
- Implementasyon akışında code review adımını atlama
- QA sırasında varsa `test-plan.md` artefact'ını birincil kaynak olarak kullan
- Code review'da fix-first yaklaşımı uygula: mekanik düşük riskli bulguları düzelt, tartışmalı olanları kullanıcıya sor
- QA'da önce `test-plan.md`, yoksa diff-aware / route-aware keşif kullan

## Teknik Standartlar

- API response: `{ version, traceId, data }` | Error: `{ code, message, traceId }`
- API versioning: `/v1/`
- Kafka event'leri: Avro schema uyumu
- Test coverage hedefi: `>=80%`
- Test naming tercihi: `ac{NNN}_{description}` veya repo'nun mevcut pattern'i
- Davranış değişikliğinde ilgili unit test zorunludur; AC varsa AC'ye trace edilebilmelidir

## Legacy Notu

Eski PDLC/pipeline-state artefaktları ve legacy faz skill'leri repo kökündeki `legacy-github/` altına taşınmıştır. Aktif işletim modeli **agent + skills + scripts** yapısıdır.
