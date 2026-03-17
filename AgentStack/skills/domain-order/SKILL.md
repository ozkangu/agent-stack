---
name: domain-order
description: >
  Use when the request is about order lifecycle, order creation/change/cancel flows, ONE Order state transitions,
  passenger data, refund triggers, or order orchestration across teams.
---

# Domain Order

## Alan

- order create / retrieve
- change / cancel
- state machine
- refund / penalty trigger
- PII handling

## Kritik Business Kuralları

- offer expiry check
- payment timeout
- cancel/change penalty
- state transition validity
- PII masking

## Clarification Soruları

- Hangi state transition değişiyor?
- Voluntary mi involuntary mi?
- Penalty/refund kuralı nedir?
- PII alanları etkileniyor mu?

## Story/Test Odağı

- state transition coverage
- invalid transition testleri
- PII masking
- payment timeout / saga rollback

## Referans

Detaylı glossary, zorunlu clarification ve anti-pattern notları için `references/domain-guide.md` oku.
