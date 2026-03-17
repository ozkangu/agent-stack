# Concept Domain Guide

## Glossary

| Terim | Açıklama |
|-------|----------|
| Entity | Kimliği olan domain nesnesi |
| Value Object | Değeri ile tanımlanan immutable nesne |
| Aggregate | Transactional consistency boundary |
| Invariant | Her zaman true olması gereken kural |
| Bounded Context | Domain model'in geçerli olduğu sınır |
| Ubiquitous Language | Takım ortak dili |
| Domain Event | Domain'de önemli olan olay |
| Repository | Entity persistence abstraction |
| Specification | Business rule encapsulation |

## Mandatory Clarifications

- [ ] Entity'nin identity alanı ne (natural key, surrogate key)?
- [ ] Hangi invariant'lar her zaman korunmalı?
- [ ] Aggregate boundary ve root ne?
- [ ] Domain event'ler ne zaman emit edilmeli?
- [ ] Validation stratejisi (eager/lazy, command/query)?
- [ ] Cross-context communication pattern'i?
- [ ] Concurrency conflict resolution stratejisi?

## Domain Event'leri

- `EntityCreated` - Yeni entity oluşturuldu
- `EntityUpdated` - Entity güncellendi
- `EntityDeleted` - Entity silindi
- `InvariantViolated` - Kural ihlali
- `AggregateReconsituted` - Aggregate rebuild edildi
- `DomainRuleApplied` - Business rule uygulandı

## Aggregate Pattern

```
[Aggregate Root]
    ├── [Entity 1]
    ├── [Entity 2]
    └── [Value Object]
    
External access only through Root
Internal consistency within boundary
```

## Integration Points

- Repository (persistence)
- Domain Event Publisher
- Application Services (use cases)
- Other Bounded Contexts (via events)

## Anti-Patterns

| Anti-Pattern | Risk |
|--------------|------|
| Entity identity tanımlamamak | Duplicate detection failure |
| Invariant'ı outside aggregate check etmek | Inconsistent state |
| Aggregate boundary'i geniş tutmak | Performance issues |
| Domain logic'i application layer'a taşımak | Anemic domain model |
| Event emit etmeyi unutmak | Integration break |
| Validation'ı late binding yapmak | Invalid state acceptance |

## Test Coverage Gereksinimleri

- Entity identity equality
- Invariant enforcement (positive/negative)
- Aggregate consistency boundary
- Domain event emission verification
- Value object immutability
- Specification pattern correctness
- Cross-context event handling
- Concurrency conflict resolution
- Repository contract compliance
