# AI Domain Guide

## Glossary

| Terim | Açıklama |
|-------|----------|
| Feature Store | ML feature'ların merkezi deposu |
| Model Registry | Modellerin versiyonlandığı repository |
| Inference | Model ile prediction yapma |
| Training | Model eğitme süreci |
| Drift | Model performansında zamanla düşüş |
| A/B Testing | İki model versiyonunu karşılaştırma |
| Canary Release | Yeni modeli kademeli rollout |
| Fallback | Model fail olduğunda alternatif strateji |
| Latency SLA | Prediction yanıt süresi garantisi |
| Feature Freshness | Feature data'nın güncelliği |

## Mandatory Clarifications

- [ ] Model input/output contract nedir?
- [ ] Training data kaynağı ve refresh sıklığı?
- [ ] Prediction latency SLA (p50, p95, p99)?
- [ ] Fallback stratejisi ne (rule-based, cached, default)?
- [ ] A/B testing framework ve measurement criteria?
- [ ] Feature freshness requirement?
- [ ] Privacy/consent constraint'leri (PII, GDPR)?
- [ ] Model rollback trigger ve süreci?

## Domain Event'leri

- `ModelTrained` - Model eğitimi tamamlandı
- `ModelDeployed` - Model production'a alındı
- `PredictionRequested` - Prediction isteği geldi
- `PredictionCompleted` - Prediction tamamlandı
- `DriftDetected` - Model drift tespit edildi
- `FallbackTriggered` - Fallback devreye girdi
- `ABTestStarted` - A/B test başladı
- `ABTestCompleted` - A/B test sonuçlandı

## ML Pipeline

```
[Data Ingestion] → [Feature Engineering] → [Training] → [Validation]
                                                              ↓
[Monitoring] ← [Serving] ← [Deployment] ← [Registry]
```

## Integration Points

- Feature Store (feature serving)
- Model Registry (version management)
- Data Pipeline (training data)
- Serving Infrastructure (inference)
- Monitoring (drift, latency, accuracy)
- A/B Testing Platform (experimentation)

## Anti-Patterns

| Anti-Pattern | Risk |
|--------------|------|
| Input/output contract tanımlamamak | Integration break |
| Fallback stratejisi olmaması | Service unavailability |
| Latency SLA ignore etmek | User experience degradation |
| Drift detection yapmamak | Prediction quality drop |
| Privacy constraint skip etmek | Compliance violation |
| A/B testing olmadan rollout | Unknown impact |
| Feature freshness check'siz | Stale prediction |

## Test Coverage Gereksinimleri

- Model inference accuracy benchmark
- Prediction latency (p50, p95, p99)
- Fallback behavior verification
- Feature drift detection threshold
- Model rollback procedure
- A/B test measurement accuracy
- Privacy/PII handling compliance
- Graceful degradation under load
- Feature store availability failure
- Concurrent prediction handling
