# CHM – Metalurjik Denge Hesaplama Uygulaması

Cevher hazırlama mühendisliğinde kütle ve metal dengesi hesaplarını Python ve Tkinter ile yapan masaüstü uygulaması. Besleme, konsantre ve artık akımlarının miktar ve tenör değerlerini girince dengeleri kontrol eder, metal kazanma verimini ve zenginleştirme oranını hesaplar.

## Ne yapar?

Girdiler (iki ürünlü devre: konsantre ve artık):

- Besleme miktarı (kg) ve tenörü (%)
- Konsantre miktarı (kg) ve tenörü (%)
- Artık miktarı (kg) ve tenörü (%)

Çıktılar:

- Kütle dengesi kontrolü (sağlandı / sağlanmadı, hata yüzdesi)
- Metal dengesi kontrolü (sağlandı / sağlanmadı, hata yüzdesi)
- Metal kazanma verimi (%)
- Metal kaybı (%)
- Zenginleştirme oranı
- Besleme, konsantre ve artık metal içerikleri (kg)

Hatalı girdilerde (harf, sıfır veya negatif miktar, %0-100 dışı tenör) kullanıcıyı uyarır. Ondalık sayıları nokta veya virgülle girebilirsin.

## Kullanılan formüller

Besleme **F**, konsantre **C**, artık **T** (kg); tenörler **f**, **c**, **t** (%):

| Hesap | Formül |
|---|---|
| Kütle dengesi | `F = C + T` |
| Metal dengesi | `F·f = C·c + T·t` |
| Metal içeriği (kg) | `Miktar · Tenör / 100` |
| Metal kazanma verimi | `R = C·c / (F·f) · 100` |
| Metal kaybı | `T·t / (F·f) · 100` |
| Zenginleştirme oranı | `K = F / C` |

**Denge kontrolü:** Gerçek tesis verilerinde dengeler tam tutmaz. Bu yüzden hata yüzdesi hesaplanır ve `TOLERANS` değerinin (varsayılan %1) altındaysa denge "sağlandı" kabul edilir. Değeri kodun başındaki `TOLERANS` satırından değiştirebilirsin.

- Kütle hatası: `|(C + T) − F| / F · 100`
- Metal hatası: `|(C·c + T·t) − F·f| / (F·f) · 100`

## Kurulum ve çalıştırma

Ek kütüphane gerekmez, Tkinter Python ile birlikte gelir.

```bash
git clone https://github.com/dogukanerbay/CHM-Metalurjik-Denge-Tablo-Hesaplamas-.git
cd CHM-Metalurjik-Denge-Tablo-Hesaplamas-
python metalurjik_denge.py
```

Gereksinim: Python 3.x

## Örnek kullanım

| Akım | Miktar (kg) | Tenör (%) | Metal içeriği (kg) |
|---|---|---|---|
| Besleme | 1000 | 1.0 | 10.00 |
| Konsantre | 100 | 8.2 | 8.20 |
| Artık | 900 | 0.2 | 1.80 |

| Çıktı | Değer |
|---|---|
| Kütle dengesi | Sağlandı |
| Metal dengesi | Sağlandı |
| Metal kazanma verimi | %82.00 |
| Metal kaybı | %18.00 |
| Zenginleştirme oranı (F/C) | 10.00 |



## Geliştirici

**Doğukan Erbay** – Cevher Hazırlama Mühendisi
GitHub: [dogukanerbay](https://github.com/dogukanerbay)
