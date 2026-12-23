"""Power BI için sütunları eklenmiş CSV üretir."""
from pathlib import Path
import pandas as pd
kok = Path(__file__).resolve().parents[1]
df = pd.read_csv(kok / "data/bank-additional-full.csv", sep=";")
ay = {a: i for i, a in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
df["yil"] = 2008 + (df.month.map(ay).diff() < 0).cumsum()
df["yas_grubu"] = pd.cut(df.age, [0,24,34,44,54,64,200], labels=["17-24","25-34","35-44","45-54","55-64","65+"])
df["arama_grubu"] = df.campaign.clip(upper=7).map(lambda k: "7+" if k == 7 else str(k))
df["satis"] = (df.y == "yes").astype(int)
df.to_csv(kok / "data/kampanya_powerbi.csv", index=False)
