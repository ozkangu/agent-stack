# Airline-Offer Domain Guide

## Glossary

| Terim | Açıklama |
|-------|----------|
| Offer | Satışa sunulan fiyatlandırılmış uçuş/ürün kombinasyonu |
| Shopping | Uçuş arama ve karşılaştırma süreci |
| Fare | Tarife class'ı ve fiyatlandırma kuralları |
| Ancillary | Bagaj, koltuk, yemek, lounge gibi ek hizmetler |
| Bundle | Birden fazla ancillary'nin paket halinde sunulması |
| Repricing | Mevcut offer'ın güncel kurallarla yeniden fiyatlanması |
| TTL | Time-To-Live, offer'ın geçerlilik süresi |
| Price Guarantee | Fiyat değişmezlik garantisi süresi |
| Pax Type | Yolcu tipi (ADT: Adult, CHD: Child, INF: Infant) |

## Mandatory Clarifications

- [ ] Tek currency mi multi-currency mi?
- [ ] TTL süresi ne kadar, refresh mekanizması var mı?
- [ ] Pax tipi bazlı fiyatlandırma farkı var mı?
- [ ] Ancillary bundle compatibility kuralları neler?
- [ ] Repricing trigger'ları ve koşulları neler?
- [ ] Price guarantee window süresi nedir?
- [ ] Fare class availability real-time mu cache mi?

## Domain Event'leri

- `OfferCreated` - Yeni offer oluşturuldu
- `OfferExpired` - Offer TTL doldu
- `OfferRepriced` - Fiyat yenilendi
- `OfferPricedGuaranteed` - Fiyat garantisi uygulandı
- `AncillaryAdded` - Ancillary eklendi
- `BundleApplied` - Bundle uygulandı

## State Machine

```
[Shopping] → [OfferCreated] → [OfferActive] → [OfferExpired]
                                    ↓
                            [OfferRepriced]
                                    ↓
                            [OfferPricedGuaranteed]
```

## Integration Points

- Inventory Service (availability)
- Fare Engine (pricing)
- Currency Service (conversion)
- Ancillary Catalog (bundle rules)
- Cache Layer (TTL management)

## Anti-Patterns

| Anti-Pattern | Risk |
|--------------|------|
| TTL etkisini sormadan implement etmek | Stale offer satışa açık kalır |
| Currency rounding kurallarını varsaymak | Farklı para birimlerinde tutarsızlık |
| Bundle kuralını test etmeden bırakmak | Incompatible ancillary kombinasyonları |
| Pax tipi farkını ignore etmek | Yanlış fiyatlandırma |
| Fare availability check'siz offer create | Ghost offer sorunu |
| Repricing trigger'larını netleştirmemek | Beklenmedik fiyat değişimleri |

## Test Coverage Gereksinimleri

- Offer TTL expiry scenario
- Multi-currency rounding consistency
- Pax type pricing differentiation
- Ancillary bundle compatibility matrix
- Repricing positive/negative scenarios
- Price guarantee window validation
- Concurrent offer creation race condition
- Fare class availability depletion
