---
name: domain-transition
description: >
  Use when the request is about state transitions, event-driven workflows, saga orchestration,
  compensating transactions, event sourcing, or inter-service communication patterns.
---

# Domain: Transition

## Alan

- State machine management
- Event-driven architecture
- Saga orchestration & choreography
- Compensating transactions
- Event sourcing
- Inter-service communication
- Workflow orchestration
- Dead letter handling

## Kritik Business Kuralları

- State transition validity
- Saga rollback & compensation
- Event ordering & idempotency
- Dead letter queue management
- Retry & backoff strategies
- Circuit breaker patterns
- Eventually consistency handling

## Clarification Soruları

- Hangi state'ler arası transition var?
- Saga compensation step'leri neler?
- Event retry stratejisi ne?
- Circuit breaker threshold'u nedir?
- Dead letter handling policy ne?
- Event versioning stratejisi var mı?

## Story/Test Odağı

- Invalid transition rejection
- Saga rollback completeness
- Event idempotency
- Dead letter recovery
- Circuit breaker open/close scenarios
- Event ordering guarantee

## Referans

Detaylı glossary, zorunlu clarification ve anti-pattern notları için `references/domain-guide.md` oku.
