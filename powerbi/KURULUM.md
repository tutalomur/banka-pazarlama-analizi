# Power BI kurulumu

1. `python src/powerbi_veri.py` komutunu çalıştırın.
2. Power BI Desktop: **Veri al > Metin/CSV** ile `data/kampanya_powerbi.csv` dosyasını yükleyin (ayırıcı virgül, ondalık ayırıcı nokta: yerel ayar İngilizce).
3. `olculer.dax` içindeki her satırı **Yeni ölçü** olarak ekleyin. `%` ölçülerini yüzde biçimine alın.

## Sayfalar
**1. Genel bakış:** Kartlar (Musteri, Satis, Donusum %, Arama / Satis); yıla göre dönüşüm sütunu; dilimleyiciler (yil, contact, poutcome).

**2. Segmentler:** job, yas_grubu ve education için dönüşüm çubukları; müşteri sayısı ipucunda.

**3. Arama verimliliği:** arama_grubu'na göre Donusum % ve Toplam Arama (iki ayrı grafik).

**Kontrol:** Filtresiz görünümde Musteri 41.188, Satis 4.640, Donusum % 11,27, Toplam Arama 105.754 olmalı.
