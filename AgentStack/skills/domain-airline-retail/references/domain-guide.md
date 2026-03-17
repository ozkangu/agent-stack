# Airline-Retail Domain Guide

## Glossary

| Terim | Açıklama |
|-------|----------|
| Cart | Sepet, seçilen uçuş ve ancillary'lerin tutulduğu yer |
| Checkout | Ödeme ve satın alma süreci |
| Upsell | Daha yüksek değerli ürün/segment satışı |
| Cross-sell | Ek ürün satışı (ancillary) |
| Merchandising | Ürün sunum stratejisi |
| Promotion | İndirim/kampanya |
| Loyalty | Sadakat programı (miles/points) |
| Segment | Müşteri segmentasyonu |
| Personalization | Kişiselleştirilmiş teklif |

## Mandatory Clarifications

- [ ] Cart lock/reservation süresi ne kadar?
- [ ] Promotion stack edilebilir mi, kuralı ne?
- [ ] Loyalty tier bazlı pricing var mı?
- [ ] Hangi payment method'lar destekleniyor?
- [ ] Personalization data kaynağı ne (CRM, behavior, history)?
- [ ] Inventory reservation timeout süresi?
- [ ] Checkout'ta retry/idempotency stratejisi ne?

## Domain Event'leri

- `CartCreated` - Sepet oluşturuldu
- `CartItemAdded` - Ürün eklendi
- `CartExpired` - Sepet süresi doldu
- `CheckoutInitiated` - Ödeme başladı
- `PaymentCompleted` - Ödeme tamamlandı
- `PaymentFailed` - Öleme başarısız
- `PromotionApplied` - Kampanya uygulandı
- `LoyaltyPointsAccrued` - Puan kazanıldı
- `UpsellOffered` - Upsell teklifi sunuldu

## Checkout Flow

```
[Cart] → [Validate] → [Reserve] → [Payment] → [Confirm] → [OrderCreated]
              ↓            ↓           ↓
           [Expired]   [Timeout]   [Failed]
```

## Integration Points

- Offer Service (cart items)
- Inventory Service (reservation)
- Payment Gateway (transactions)
- Loyalty Service (points)
- Promotion Engine (discounts)
- CRM (customer data)
- Personalization Engine (recommendations)

## Anti-Patterns

| Anti-Pattern | Risk |
|--------------|------|
| Cart lock süresini netleştirmemek | Inventory over/under booking |
| Promotion stacking kuralını skip etmek | Aşırı indirim, revenue loss |
| Payment idempotency ignore etmek | Duplicate charge |
| Loyalty calculation'ı late binding yapmak | Tutarlı puan sorunu |
| Personalization olmadan generic offer | Düşük conversion |
| Checkout retry stratejisi tanımlamamak | Payment failure cascade |

## Test Coverage Gereksinimleri

- Cart expiry & recovery scenario
- Payment success/failure/retry flows
- Promotion stacking validation
- Loyalty point accrual accuracy
- Multi-device cart synchronization
- Inventory reservation timeout
- Checkout idempotency verification
- Upsell/cross-sell recommendation accuracy
- Customer segment pricing consistency
