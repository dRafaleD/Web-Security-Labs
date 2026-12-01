# Gün 59 — Sayfalama Cursor Kapsamı Doğrulama

## Kavram

Çözümlenmiş ve kimliği doğrulanmış cursor konumunu kullanmadan önce güvenilir kiracı ve sorgu bağlamını kontrol et. Bu alıştırma token doğrulaması veya veri tabanı yetkilendirmesi yerine geçmez; üretimde ikisi de gereklidir.

## Çözümlü örnek

tenant=a, query=recent, after=10, expires=100: 99 anında 10 döner. 100 anında veya b kiracısında reddedilir.

## Yerel uygulama

1. [Uygulama kodunu](lab.py) oku; örneğin sonucunu tahmin et.
2. Bu klasörde çalıştır:

```sh
python -m unittest -v test_lab.py
```

3. [Regresyon testlerini](test_lab.py) incele ve her sınır durumunu belirle.
4. Bir sentetik girdiyi değiştir; beklenen ve gözlenen sonucu karşılaştır.

## Mini görev

Kimliği doğrulanmış kiracı filtresinin daima uygulandığını gösteren sorgu oluşturucu testi yaz.

## Tekrar soruları

- Sonuç hangi varsayımlara dayanıyor?
- Hangi sınır durumu kararı değiştirir?
- Bu model gerçek bir sistem hakkında neyi kanıtlamaz?

Sadece sentetik yerel veriler kullan; dış servis gerekmez.

[🇬🇧 English](notes.md)
