# Gün 60 — Sayfalamada Kararlı Sıra ve Eşitlik Anahtarı

## Kavram

Tek başına zaman damgası satırları benzersiz sıralamayabilir. Eşit zamanlarda satır kaybetmemek için değişmez bileşik sıralama anahtarı ve kesin büyüktür karşılaştırması kullan. Satır seçiminden önce doğrulanmış kiracı filtresini uygula. Bellek içi model sabit veri kümesi ve önceden doğrulanmış cursor varsayar; üretimde indeks ve snapshot semantiği gerekir.

## Çözümlü örnek

a kiracısında (10,1), (10,2), (11,3) var. Sayfa boyutu 1 ilk anahtarı döndürür; sonraki sayfa bu anahtardan kesin sonra başlayarak (10,2)'yi içerir. b kiracısının satırları yoktur.

## Yerel uygulama

[Kodu](lab.py) oku, sonucu tahmin et ve testleri çalıştır.

```sh
python -m unittest -v test_lab.py
```

[Testleri](test_lab.py) incele; bir sınır değerini değiştir ve beklenen sonucu kaydet.

## Mini görev

Sabit veri kümesini 1, 2 ve 3 sayfa boyutuyla dolaş; birleştirilen öğelerin aynı olduğunu doğrula. Sayfalar arasındaki eklemelerin varsayımları nasıl değiştirdiğini yaz.

## Tekrar

- Sonucun varsayımları neler?
- Hangi durumda çekimser kalınmalı?
- Üretim ortamında hangi ek kontrol gerekli?

Yalnızca sentetik yerel veriler kullan.

[English](notes.md)
