---
name: domain-airline-offer
description: >
  Use when the request is about flight search, shopping, fare calculation, pricing, offer creation,
  ancillary bundling, currency conversion, TTL management, or repricing flows in airline retailing.
---

# Domain: Airline-Offer

## Alan

- Flight search / shopping
- Fare calculation & pricing
- Offer creation & assembly
- Ancillary bundling (baggage, seat, meal, lounge)
- Currency conversion & rounding
- Offer TTL (time-to-live) management
- Repricing & price guarantee

## Kritik Business Kuralları

- Offer TTL expiry validation
- Multi-currency pricing consistency
- Fare class availability check
- Ancillary compatibility rules
- Price guarantee window
- Pax type differentiation (ADT, CHD, INF)
- Route/segment restrictions

## Clarification Soruları

- Single currency mi multi-currency mi?
- TTL süresi nedir, ne zaman expire olur?
- Pax tipi bazlı fiyat farkı var mı?
- Ancillary bundle kuralı nedir?
- Repricing trigger'lari neler?
- Price guarantee süresi var mı?

## Story/Test Odağı

- Offer expiry edge case'leri
- Currency rounding consistency
- Fare class availability race condition
- Bundle compatibility validation
- Repricing scenario coverage
- TTL refresh mekanizması

## Referans

Detaylı glossary, zorunlu clarification ve anti-pattern notları için `references/domain-guide.md` oku.
