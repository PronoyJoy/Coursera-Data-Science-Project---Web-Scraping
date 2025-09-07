import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population_density"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

# Find all tables with class 'wikitable'
tables = soup.find_all("table", {"class": "wikitable"})
print("Tables found:", len(tables))

# Choose the first wikitable
target_table = tables[0]

# Extract into DataFrame
population_data = pd.DataFrame(columns=["Rank", "Country", "Population", "Area", "Density"])

for row in target_table.tbody.find_all("tr"):
    cols = row.find_all("td")
    if len(cols) >= 5:
        rank = cols[0].text.strip()
        country = cols[1].text.strip()
        population = cols[2].text.strip()
        area = cols[3].text.strip()
        density = cols[4].text.strip()

        population_data = pd.concat([population_data, pd.DataFrame([{
            "Rank": rank,
            "Country": country,
            "Population": population,
            "Area": area,
            "Density": density
        }])], ignore_index=True)

print(population_data.head(10))

