# Gün 58 — Kiracı Kapsamlı Anahtar Tabanlı Sayfalama

## Temel kavram

Anahtar tabanlı sayfalamadan önce kayıtları yetkilendir. Cursor konumdur, yetki değildir; kapsamı doğrulanmış kullanıcıya bağla. Benzersiz anahtar kaymayı azaltır fakat snapshot sağlamaz. Gerçek opaque cursor bütünlük ve süre kontrolü gerektirir.

## Çözümlü örnek

A: 1,3,5; B: 2. A limit 2 ile önce 1,3 sonra 5 alır; B kapsamındaki cursor reddedilir.

## Yerel uygulama

```sh
python keyset.py
python -m unittest -v test_lab.py
```

[Uygulama](keyset.py) ve [regresyon testlerini](test_lab.py) incele. Çalıştırmadan önce negatif ve sınır durumlarının sonucunu tahmin et.

## Mini görev

Cursor öncesine kayıt ekle; neden sonraki sayfada görünmediğini açıkla.

## Sınırlamalar

Yalnızca sentetik verileri kullan. Varsayımları ve bilinmeyen sonuçları ayrı kaydet; bu model üretim kontrolü değildir.
