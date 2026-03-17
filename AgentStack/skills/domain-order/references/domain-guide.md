# Order Domain Guide

## Glossary
- ONE Order: sipariş yaşam döngüsünü temsil eden ana kayıt
- State transition: order state değişimi
- Involuntary change: operasyon kaynaklı zorunlu değişiklik

## Mandatory Clarifications
- Hangi state transition etkileniyor?
- Penalty/refund mantığı değişiyor mu?
- PII alanları etkileniyor mu?

## Anti-Patterns
- State machine değişikliğini açıkça modellememek
- Voluntary/involuntary farkını karıştırmak
- PII masking gereksinimini atlamak
