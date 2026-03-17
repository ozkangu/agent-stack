# Delivery Domain Guide

## Glossary

| Terim | Açıklama |
|-------|----------|
| Ticket Issue | Bilet oluşturma ve kesme |
| Void | Bilet iptali (same-day genellikle) |
| Reissue | Mevcut biletin yeniden kesimi |
| Coupon | Bilet üzerindeki uçuş segment'i |
| ETKT | Electronic Ticket |
| EMD | Electronic Miscellaneous Document (ancillary) |
| Disruption | Operasyonel aksama (delay, cancel) |
| Fulfillment | Ödeme sonrası teslimat işlemleri |
| Schedule Change | Uçuş saat değişikliği |
| Boarding Pass | Biniş kartı |

## Mandatory Clarifications

- [ ] Issue / void / reissue hangisi?
- [ ] Void window ne kadar (same day, next day, carrier rule)?
- [ ] Notification channel ve timing (email, SMS, push)?
- [ ] Schedule change diğer domainleri etkiliyor mu (order, offer)?
- [ ] Coupon state akışı ve valid transitions?
- [ ] Reissue'da fare difference nasıl hesaplanıyor?
- [ ] Document validity period nedir?

## Domain Event'leri

- `TicketIssued` - Bilet kesildi
- `TicketVoided` - Bilet iptal edildi
- `TicketReissued` - Bilet yeniden kesildi
- `CouponUsed` - Coupon kullanıldı
- `CouponVoided` - Coupon iptal edildi
- `BoardingPassGenerated` - Biniş kartı üretildi
- `ScheduleChanged` - Uçuş saati değişti
- `DisruptionDetected` - Aksama tespit edildi
- `NotificationSent` - Bildirim gönderildi

## Coupon State Machine

```
[Open] → [Used] → [Exchanged]
    ↓
[Voided]
```

## Integration Points

- Ticketing System (GDS, NDC)
- Notification Service (email, SMS, push)
- Order Service (order update)
- Payment Service (refund, charge)
- Inventory Service (seat release)
- Document Generator (ETKT, EMD, BP)

## Anti-Patterns

| Anti-Pattern | Risk |
|--------------|------|
| Cascade etkileri yok saymak | Inconsistent state across domains |
| Coupon state akışını modellememek | Invalid coupon transitions |
| Void window'u kontrol etmemek | Carrier penalty, revenue loss |
| Notification side effect'lerini test etmemek | Customer communication gap |
| Reissue pricing'ı netleştirmemek | Fare difference dispute |
| Schedule change propagation yapmamak | Stale offer/order data |

## Test Coverage Gereksinimleri

- Ticket issue happy path
- Ticket void within window
- Ticket void outside window (rejection)
- Reissue with fare difference
- Reissue without fare difference
- Coupon state transitions (all paths)
- Disruption cascade handling
- Schedule change propagation
- Notification delivery verification
- Document generation accuracy
- Concurrent ticket operations
