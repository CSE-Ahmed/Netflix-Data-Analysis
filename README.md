# 🎬 Netflix Content Analysis

Exploratory analysis of 8,790 Netflix movies and TV shows with Python.
It looks at how the catalog is spread across release years, formats, genres and countries.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)

## 🎯 Objective & Key Questions

1. How are the titles in the catalog spread across release years?
2. What is the balance between Movies and TV Shows?
3. Which genres appear most often?
4. Which countries are recorded as producing the most titles, and can that field be trusted?

## 🧹 Dataset & Preparation

The public **Netflix Movies and TV Shows** catalog, in a pre-cleaned CSV: [`data/Cleaned_Netflix_Dataset.csv`](data/Cleaned_Netflix_Dataset.csv) (8,790 rows, 10 columns). It covers release years 1925–2021, with titles added up to September 2021.

**Preparation in Python**
- Aggregated titles by `release_year`.
- Split the multi-value `listed_in` field so each genre tag is counted.

**Data quality checks**
- No duplicate `show_id` values.
- `country` is missing for 287 titles.
- `director` reads "Not Given" for 2,588 titles.
- A few titles appear as five-digit numbers, probably converted from dates or times by a spreadsheet.

## 📊 Key Findings & Visuals

### Release year trend
![Titles by release year](assets/release_trend.png)

- Titles peak at release year **2018 (1,146)**, followed by 1,030 in 2019 and 953 in 2020.
- **2021 has 592**, 48% below 2018, but the data stops in September 2021, so the year is incomplete.
- **71%** of titles were released in 2015 or later.

### Movies vs TV Shows
![Movies vs TV Shows](assets/movies_vs_tv.png)

- **69.7% are movies** (6,126) and 30.3% are TV shows (2,664).
- The median movie runs **98 minutes**, and half fall between 87 and 114 minutes.
- **67% of TV shows have one season** (1,791).

### Top genres
![Top genre tags](assets/top_genres.png)

- **International Movies** (2,752), **Dramas** (2,426) and **Comedies** (1,674) lead.
- Movie and TV genres are tagged separately, for example "Dramas" and "TV Dramas".

### Top countries
![Top countries](assets/top_countries.png)

- The **United States (3,240)**, **India (1,057)** and the **United Kingdom (638)** lead.
- ⚠️ **Pakistan's 421 is not reliable:** 95% of those rows have no director, and they include titles such as *Squid Game*, a South Korean series.

### Ratings
- **TV-MA (36.5%)** and **TV-14 (24.5%)** together cover 61% of the catalog.

## 💡 Summary & Takeaways

1. **The catalog leans recent**, so older releases are a thin slice of it.
2. **Movies outnumber TV shows by more than 2 to 1**, by title count, not viewing time.
3. **Mature and teen audiences dominate** the rating mix.
4. **Fix the country field first** before making any market decision from it.

This is a snapshot of catalog contents. It doesn't measure viewing, demand or why counts changed.

## 📁 Repository Structure & How to Run

```text
Netflix-Data-Analysis/
├── assets/            # charts used in this README
├── data/
│   └── Cleaned_Netflix_Dataset.csv
├── src/
│   ├── generate_charts.py
│   └── trend_analysis_by_release_year.py
├── .gitignore
├── requirements.txt
└── README.md
```

```bash
git clone https://github.com/CSE-Ahmed/Netflix-Data-Analysis.git
cd Netflix-Data-Analysis
pip install -r requirements.txt               # needs Python 3.11 or newer
python src/trend_analysis_by_release_year.py   # release-year analysis
python src/generate_charts.py                  # quality checks and charts
```
