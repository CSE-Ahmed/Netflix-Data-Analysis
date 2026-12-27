"""Run data quality checks and save the README charts to assets/."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
BLUE, GREY, INK = "#2a78d6", "#b8b7b2", "#1f1f1d"

df = pd.read_csv(ROOT / "data" / "Cleaned_Netflix_Dataset.csv")

print("Rows, columns:", df.shape)
print("Duplicate show_id:", df["show_id"].duplicated().sum())
print("Missing country:", df["country"].isna().sum())
print("Director 'Not Given':", (df["director"] == "Not Given").sum())


def save(name, series, title, labels, horizontal=False, colors=BLUE, note=None):
    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=200)
    names = [str(i) for i in series.index]
    draw = ax.barh if horizontal else ax.bar
    bars = draw(names, series.values, color=colors)
    ax.bar_label(bars, labels=labels, padding=3, color=INK, fontsize=10)
    if horizontal:
        ax.invert_yaxis()
        ax.xaxis.set_visible(False)
        ax.margins(x=0.14)
    else:
        ax.yaxis.set_visible(False)
        ax.margins(y=0.1)
    ax.spines[["top", "right", "bottom" if horizontal else "left"]].set_visible(False)
    ax.tick_params(length=0, labelcolor=INK)
    ax.set_title(title, loc="left", color=INK, fontsize=14, pad=14)
    if note:
        fig.text(0.01, 0.01, note, fontsize=9, color="#52514e")
    fig.tight_layout(rect=(0, 0.04 if note else 0, 1, 1))
    fig.savefig(ASSETS / name, facecolor="white")
    plt.close(fig)


ASSETS.mkdir(exist_ok=True)

years = df["release_year"].value_counts().sort_index().loc[2005:]
save("release_trend.png", years, "Titles by release year (2005-2021)",
     [f"{v:,}" for v in years],
     note="2021 is a partial year. 1925-2004 omitted.")

types = df["type"].value_counts()
save("movies_vs_tv.png", types, "Movies vs TV Shows",
     [f"{v:,} ({v / len(df):.1%})" for v in types])

genres = df["listed_in"].str.split(", ").explode().value_counts().head(10)
save("top_genres.png", genres, "Top 10 genre tags",
     [f"{v:,}" for v in genres], horizontal=True,
     note="A title can carry several tags.")

countries = df["country"].dropna().value_counts().head(8)
save("top_countries.png", countries, "Top countries as recorded in the dataset",
     [f"{v:,}" for v in countries], horizontal=True,
     colors=[GREY if c == "Pakistan" else BLUE for c in countries.index],
     note="Grey: Pakistan's count looks like a data error. "
          "Titles with no country are excluded.")
