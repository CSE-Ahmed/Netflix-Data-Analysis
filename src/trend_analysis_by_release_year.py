from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "Cleaned_Netflix_Dataset.csv"
movies = pd.read_csv(DATA_PATH)

# Range of release year from 1925 to 2021
min_release_year = movies['release_year'].min()
max_release_year = movies["release_year"].max()

#Calculate yearly content releases.
yearly_content_release = movies['release_year'].value_counts().sort_index()
print(yearly_content_release.tail(10))

# Identify growth and decline trends.
print("Top 5 Years : ", yearly_content_release.sort_values(ascending=False).head(5))
print("Lowest 5 Years : ", yearly_content_release.sort_values(ascending=True).head(5))
print(f"Release Year Range: {min_release_year} - {max_release_year}")

# Visualize the yearly content release trend.
yearly_content_release.plot(kind="bar", figsize=(12, 6), color="skyblue")
plt.title("Yearly Content Release Trend (1925 - 2021)")
plt.xlabel("Release Year")
plt.ylabel("Number of Content Releases")

# Customize x-axis ticks to show every 5 years for better readability
plt.xticks(
    ticks=range(0, len(yearly_content_release), 5),
    labels=yearly_content_release.index[::5],
    rotation=45
)
plt.tight_layout()
plt.show()

#Zoom in on the recent years (2005 - 2021) for a more focused analysis.
recent_years = yearly_content_release[yearly_content_release.index >= 2005]

recent_years.plot(kind="bar", figsize=(10, 5), color="coral", rot=45)
plt.title("Yearly Content Release Trend (2005 - 2021)")
plt.xlabel("Release Year")
plt.ylabel("Number of Content Releases")
plt.tight_layout()
plt.show()

# Key Business Insights:
# 1. Content releases grew steadily starting from 2008, surging rapidly after 2014 to peak in 2018 (1,146 titles).
# 2. Releases began declining after 2018 (592 in 2021, a partial year: the latest title was added in September 2021).
# 3. Releases between 1925 and 2000 were minimal compared to the massive expansion between 2008 and 2021.
