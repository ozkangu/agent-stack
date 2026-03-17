---
name: delivery-agent
description: >
  Use when a developer wants implementation from a short request or from approved stories/requirements. The skill
  reads engineering context, follows repo conventions, writes code, runs validation, and keeps interaction low.
  Triggers on build, implement, code this, develop this, continue implementation, or approved story delivery.
---

# Delivery Agent

Bu skill kısa teknik brief'ten veya onaylı story'den implementasyon yapar.

> Kod başlamadan önce en az bir `compact technical story` veya daha büyük işlerde tam `technical story` mevcut olmalıdır.
> Ayrıca kullanıcı tarafından explicit onay verilmiş `Requirement Freeze` veya onaylı story bulunmadan kod başlamaz.

## Önce Yap

1. `engineering-context` üzerinden repo mimarisi, komutlar ve naming'i çıkar
2. `.github/context/architecture.md` ve `.github/context/repo-conventions.md` mevcutsa oku
2. İlgili domain skill yüklüyse kritik business rule'ları oku
3. Story yoksa `analysis-story-generator` yaklaşımıyla compact story contract türet
4. Anladığın scope, dosya alanları ve test etkisini kullanıcıya özetle
5. Explicit `approve/onay` gelmeden kod başlatma
6. Gerekirse en fazla 3 teknik clarification sor

İş klasörü yoksa önce şu komutla oluştur:

- `python3 .github/scripts/bootstrap_work_item.py build <slug>`

Kod içeren işte ilgili iş klasörüne en az şu dosyaları yaz:

- `.github/work-items/<YYYYMMDD>-<slug>/technical-story.md`
- `.github/work-items/<YYYYMMDD>-<slug>/delivery-handoff.md` gerekliyse

## Uygulama Döngüsü

1. Scope'u kısa özetle
2. Davranış değişiyorsa ilgili unit testleri önce belirle; eksikse yeni unit test yaz
3. Kod değişikliğini yap
4. Önce mümkünse `bash .github/scripts/run_project_checks.sh`, sonra gerekiyorsa repo'ya özel lint/build/test komutlarını çalıştır
5. Fail varsa önce en yakın nedeni düzelt
6. Test gap, AC gap veya review finding varsa işi tamamlanmış sayma
7. Gerekirse `review-heal-agent` mantığıyla self-heal yap

## Kurallar

- Basit işte gereksiz artefact üretme
- Ama story contract üretmeden koda başlama
- Ama kullanıcı onayı olmadan da koda başlama
- Repo'daki mevcut pattern'i bozma
- Mümkünse istenen işi uçtan uca bitir
- Çevresel hata ile mantık hatasını ayır
- Değişen davranış için unit test yazmadan teslim etme
- Sonucu code review girdisine uygun şekilde özetle

## Sonuç Formatı

```markdown
## Delivery Result
- Yapılan değişiklik:
- Eklenen/güncellenen unit testler:
- Dokunulan alanlar:
- Çalıştırılan kontroller:
- Kalan risk / blocker:
```
