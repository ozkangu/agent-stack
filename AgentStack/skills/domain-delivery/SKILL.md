---
name: domain-delivery
description: >
  Use when the request is about ticketing, reissue, void, boarding pass, notifications, schedule changes,
  disruption handling, fulfillment, coupon management, or post-booking delivery operations.
---

# Domain: Delivery

## Alan

- Ticket issue / void / reissue
- Boarding pass generation
- Schedule change handling
- Disruption management
- Notification orchestration
- Coupon lifecycle
- Fulfillment operations
- Document generation (ETKT, EMD)

## Kritik Business Kuralları

- Auto-ticketing window
- Void deadline (same day, next day)
- Coupon state transitions
- Disruption cascade effects
- Notification timing & channels
- Reissue pricing rules
- Document validity

## Clarification Soruları

- Issue / void / reissue hangisi?
- Void window ne kadar (same day, next day)?
- Notification gereksinimi var mı (channel, timing)?
- Schedule değişikliği diğer domainleri etkiliyor mu?
- Coupon state akışı değişiyor mu?
- Reissue'da fare difference nasıl handle ediliyor?

## Story/Test Odağı

- Ticket lifecycle scenarios
- Coupon transitions (open, used, void, exchanged)
- Disruption cascade handling
- Notification side effects
- Void window edge cases
- Reissue pricing accuracy
- Document generation completeness

## Referans

Detaylı glossary, zorunlu clarification ve anti-pattern notları için `references/domain-guide.md` oku.
