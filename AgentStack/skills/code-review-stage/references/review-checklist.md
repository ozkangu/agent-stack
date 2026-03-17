# Code Review Checklist

## Pass 1: Critical

- Scope approved story ile uyumlu mu?
- Güvenlik veya robustness açığı var mı?
- Silent failure riski var mı?
- Davranış değişikliğini koruyan unit test var mı?
- `test-plan.md` içindeki target behavior'lar gerçekten karşılanıyor mu?

## Pass 2: Informational

- Naming / convention sapması var mı?
- Gereksiz tekrar veya over-engineering var mı?
- Comment veya doküman stale kaldı mı?
- Traceability zayıf mı?

## Fix-First

- Mekanik ve düşük riskli bulguları `AUTO-FIX`
- Karar gerektiren, davranış etkileyen veya geniş yüzeyli bulguları `ASK`
