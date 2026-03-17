# Transition Domain Guide

## Glossary

| Terim | Açıklama |
|-------|----------|
| State Machine | Durum geçişlerini yöneten model |
| Saga | Distributed transaction pattern |
| Compensation | Rollback için ters işlem |
| Event Sourcing | State'i event'lerden rebuild etme |
| Orchestration | Merkezi coordinator ile workflow |
| Choreography | Event-driven decentralized workflow |
| Circuit Breaker | Failure detection & prevention |
| Dead Letter Queue | İşlenemeyen mesajların tutulduğu kuyruk |
| Idempotency | Aynı işlemin tekrar edilebilir güvenli olması |

## Mandatory Clarifications

- [ ] State diagram ve valid transition'lar neler?
- [ ] Saga compensation step'leri ve sırası ne?
- [ ] Event retry count ve backoff stratejisi?
- [ ] Circuit breaker threshold ve reset süresi?
- [ ] Dead letter queue processing policy?
- [ ] Event versioning ve backward compatibility?
- [ ] Distributed tracing correlation ID kullanımı?

## Domain Event'leri

- `TransitionInitiated` - Geçiş başladı
- `TransitionCompleted` - Geçiş tamamlandı
- `TransitionFailed` - Geçiş başarısız
- `CompensationTriggered` - Rollback başladı
- `CompensationCompleted` - Rollback tamamlandı
- `CircuitBreakerOpened` - Devre kesici açıldı
- `CircuitBreakerClosed` - Devre kesici kapandı
- `DeadLetterReceived` - İşlenemez mesaj alındı

## Saga Pattern

```
[Start] → [Step1] → [Step2] → [Step3] → [Complete]
              ↓          ↓          ↓
           [Comp1]   [Comp2]    [Comp3]
              ↓          ↓          ↓
           [Rollback Complete]
```

## Integration Points

- Message Broker (Kafka, RabbitMQ)
- Event Store (event sourcing)
- State Database (current state)
- Monitoring & Tracing (observability)
- Dead Letter Queue (failure handling)

## Anti-Patterns

| Anti-Pattern | Risk |
|--------------|------|
| State transition'ı modellememek | Invalid state'lere geçiş |
| Compensation step'i tanımlamamak | Partial rollback, inconsistent state |
| Event idempotency ignore etmek | Duplicate processing |
| Circuit breaker kullanmamak | Cascade failure |
| Dead letter policy tanımlamamak | Lost messages, silent failures |
| Event versioning stratejisi olmaması | Breaking changes |

## Test Coverage Gereksinimleri

- All valid state transitions
- Invalid transition rejection
- Saga happy path
- Saga compensation (each step failure)
- Event idempotency verification
- Circuit breaker open/half-open/close
- Dead letter queue processing
- Event ordering with concurrent producers
- Distributed transaction timeout
- Compensation idempotency
