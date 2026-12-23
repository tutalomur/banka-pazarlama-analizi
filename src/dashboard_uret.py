"""Özet veriden tek dosyalık, internet gerektirmeyen dashboard üretir."""
import csv, json
from pathlib import Path
import pandas as pd

kok = Path(__file__).resolve().parents[1]
df = pd.read_csv(kok / "data/bank-additional-full.csv", sep=";")
ay = {a: i for i, a in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
df["yil"] = 2008 + (df.month.map(ay).diff() < 0).cumsum()
df["yas"] = pd.cut(df.age, [0,24,34,44,54,64,200], labels=["17-24","25-34","35-44","45-54","55-64","65+"]).astype(str)
df["ara"] = df.campaign.clip(upper=7).map(lambda k: "7+" if k == 7 else str(k))
df["satis"] = (df.y == "yes").astype(int)
boyut = ["yil", "contact", "poutcome", "yas", "job", "ara"]
kup = df.groupby(boyut).agg(n=("satis","size"), s=("satis","sum"), c=("campaign","sum")).reset_index()
dilim = list(csv.DictReader(open(kok / "dashboard/model_dilimleri.csv")))
html = (kok / "src/sablon.html").read_text(encoding="utf-8")
html = html.replace("__KUP__", kup.to_json(orient="records")).replace("__DILIM__", json.dumps(dilim))
(kok / "dashboard/index.html").write_text(html, encoding="utf-8")
