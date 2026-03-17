# Product Domain Guide

## Glossary

| Terim | Açıklama |
|-------|----------|
| Product | Satılabilir öğe (flight, ancillary, service) |
| SKU | Stock Keeping Unit, benzersiz ürün kodu |
| Inventory | Ürün stok/availability durumu |
| Availability | Ürünün satın alınabilirliği |
| Bundle | Birden fazla ürünün paketlenmiş hali |
| Catalog | Tüm ürünlerin listesi |
| Configuration | Ürün özelleştirme seçenekleri |
| Lifecycle | Ürünün yaşam döngüsü (draft, active, deprecated) |
| Category | Ürün sınıflandırması |

## Mandatory Clarifications

- [ ] Product hiyerarşisi nasıl (category → family → type → SKU)?
- [ ] Inventory sync sıklığı ve source'u?
- [ ] Availability cache TTL ve invalidation strategy?
- [ ] Bundle kuralları (mandatory, optional, exclusive, compatible)?
- [ ] Product lifecycle state machine?
- [ ] SKU generation rule (auto, manual, pattern)?
- [ ] Price rule precedence (catalog vs promotion vs contract)?

## Domain Event'leri

- `ProductCreated` - Yeni ürün oluşturuldu
- `ProductUpdated` - Ürün güncellendi
- `ProductDeprecated` - Ürün use'dan kaldırıldı
- `InventoryUpdated` - Stok değişti
- `AvailabilityChanged` - Availability durumu değişti
- `BundleCreated` - Yeni bundle oluşturuldu
- `SKUGenerated` - Yeni SKU üretildi

## Product Lifecycle

```
[Draft] → [Review] → [Active] → [Deprecated] → [Archived]
              ↓          ↓
           [Rejected]  [Suspended]
```

## Integration Points

- Inventory Service (stock levels)
- Availability Service (real-time)
- Pricing Service (prices)
- Search Engine (catalog search)
- Configuration Service (options)

## Anti-Patterns

| Anti-Pattern | Risk |
|--------------|------|
| Inventory sync strategy tanımlamamak | Overselling |
| Availability cache invalidation eksik | Stale availability |
| Bundle compatibility check'siz | Invalid combinations |
| SKU uniqueness constraint olmaması | Duplicate products |
| Lifecycle transition validation'siz | Invalid state |
| Price rule precedence belirsiz | Pricing conflicts |

## Test Coverage Gereksinimleri

- Inventory decrement/increment atomicity
- Availability cache hit/miss scenarios
- Bundle compatibility matrix validation
- Product lifecycle state transitions
- SKU uniqueness enforcement
- Product search accuracy & performance
- Configuration validation completeness
- Price rule precedence correctness
- Catalog filtering edge cases
- Concurrent inventory updates
