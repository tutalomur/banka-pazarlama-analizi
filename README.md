# Banka Telefon Kampanyası Analizi

**İş sorusu:** Sınırlı arama kapasitesiyle kimi, kaç kez aramalıyız?

![Dashboard](images/dashboard.png)

## Sonuçlar
- 41.188 kayıtta dönüşüm %11,3.
- Model skorunda ilk %20, test dönemindeki satışların %39,4'ünü kapsıyor.
- Aramaların %26,5'i 4. ve sonraki aramalar; bu müşteriler satışların %12'si.
- Zamana göre test, rastgele bölmenin başarıyı abarttığını gösteriyor.

Ayrıntı ve öneriler: [INSIGHTS.md](INSIGHTS.md)

## İçerik
| Yol | İçerik |
|---|---|
| `notebooks/01_eda.ipynb` | Veri kalitesi ve keşifsel analiz |
| `notebooks/02_verimlilik_ve_model.ipynb` | Arama verimliliği ve model |
| `sql/01_eda.sql` | SQL sorguları |
| `dashboard/index.html` | Etkileşimli dashboard (indirip tarayıcıda açın) |
| `powerbi/` | DAX ölçüleri ve Power BI kurulumu |

## Çalıştırma
1. [UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank) verisinden `bank-additional-full.csv` dosyasını `data/` klasörüne koyun.
2. `pip install -r requirements.txt`
3. Notebook'ları sırayla çalıştırın, sonra `python src/dashboard_uret.py`.

## Kaynak
Moro, S., Rita, P., & Cortez, P. (2014). Bank Marketing. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306

---
**EN:** End-to-end analysis of a bank telemarketing campaign: EDA, call efficiency, leakage-aware time-split model and dashboard.
