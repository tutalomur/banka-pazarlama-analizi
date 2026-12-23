-- Tablo: kampanya (SQLite). Kaynak: bank-additional-full.csv

-- 1) Genel dönüşüm
SELECT COUNT(*) AS musteri, SUM(y = 'yes') AS satis,
       ROUND(100.0 * AVG(y = 'yes'), 2) AS donusum_yuzde
FROM kampanya;

-- 2) Arama sayısına göre dönüşüm
SELECT MIN(campaign, 7) AS arama_sayisi_7_arti, COUNT(*) AS musteri,
       ROUND(100.0 * AVG(y = 'yes'), 2) AS donusum_yuzde
FROM kampanya
GROUP BY MIN(campaign, 7)
ORDER BY 1;

-- 3) Önceki kampanya sonucuna göre dönüşüm
SELECT poutcome, COUNT(*) AS musteri,
       ROUND(100.0 * AVG(y = 'yes'), 2) AS donusum_yuzde
FROM kampanya
GROUP BY poutcome
ORDER BY donusum_yuzde DESC;
