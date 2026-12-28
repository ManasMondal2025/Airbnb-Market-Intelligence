<p align="center">
  <img src="docs/assets/nyc.jpg" alt="Airbnb Market Intelligence in New York City" width="100%">
</p>

<h1 align="center">Airbnb Market Intelligence</h1>

<p align="center">
  Explore nightly prices, compare neighbourhoods and test a price estimate across New York City.
</p>

<p align="center">
  <a href="#market-snapshot">Market snapshot</a> ·
  <a href="#dataset-source">Dataset source</a> ·
  <a href="#dashboard">Dashboard</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#data-pipeline">Data pipeline</a> ·
  <a href="#price-model">Price model</a>
</p>

<p align="center">
  <a href="src/transformation.py"><img alt="Python and pandas" src="https://img.shields.io/badge/Python-pandas-172B46?logo=python&amp;logoColor=white"></a>
  <a href="src/warehouse.py"><img alt="SQLite warehouse" src="https://img.shields.io/badge/SQLite-Warehouse-116783?logo=sqlite&amp;logoColor=white"></a>
  <a href="dashboard/app.py"><img alt="Streamlit dashboard" src="https://img.shields.io/badge/Streamlit-Dashboard-D9394C?logo=streamlit&amp;logoColor=white"></a>
  <a href="src/ml_model.py"><img alt="scikit-learn random forest" src="https://img.shields.io/badge/scikit--learn-Random%20forest-B75316?logo=scikitlearn&amp;logoColor=white"></a>
</p>

## Market snapshot

The June 2026 snapshot covers all five boroughs. The median nightly price was **$174.69**, while the mean reached **$278.23**. A small number of expensive listings pulled the mean up, with the highest listed price at $30,972.96.

| Listings | With a price | Hosts | Neighbourhoods |
| :---: | :---: | :---: | :---: |
| **30,259** | **21,515** | **16,474** | **223** |

[![Median nightly prices in USD for entire homes and private rooms across NYC's five boroughs](docs/assets/borough-prices.png)](docs/assets/borough-prices.png)

In Manhattan, an entire home or apartment had a median nightly price of **$262**, about **$64 more** than in Brooklyn. The gap between an entire home and a private room was widest in Manhattan and narrowest on Staten Island.

<details>
<summary><strong>Compare boroughs and see how many listings had prices</strong></summary>

| Borough | All listings | Priced listings | Median nightly price |
| :--- | ---: | ---: | ---: |
| Manhattan | 13,709 | 9,539 | $240.56 |
| Brooklyn | 10,562 | 7,239 | $151.44 |
| Queens | 4,680 | 3,615 | $120.04 |
| Staten Island | 332 | 296 | $107.30 |
| Bronx | 976 | 826 | $106.39 |

The table includes all room types. The chart compares entire homes and private rooms only. Both use the listed price in USD and exclude 8,744 missing prices. The listings were scraped from June 14 to 23, 2026.

</details>

<details>
<summary><strong>Compare room types across the city</strong></summary>

| Room type | Priced listings | Median | Mean |
| :--- | ---: | ---: | ---: |
| Hotel room | 480 | $447.00 | $721.57 |
| Entire home or apartment | 11,537 | $222.87 | $331.41 |
| Private room | 9,306 | $102.97 | $191.78 |
| Shared room | 192 | $54.66 | $164.39 |

</details>

## Dataset source

**Inside Airbnb** published the [New York City dataset](https://insideairbnb.com/get-the-data/) used here under the [Creative Commons Attribution 4.0 International license](https://creativecommons.org/licenses/by/4.0/). The project uses the **June 14, 2026** release. Each original download below matches the corresponding raw CSV after decompression.

| Original file | Contents |
| :--- | :--- |
| [listings.csv.gz](https://data.insideairbnb.com/united-states/ny/new-york-city/2026-06-14/data/listings.csv.gz) | Listing details, host information and prices |
| [calendar.csv.gz](https://data.insideairbnb.com/united-states/ny/new-york-city/2026-06-14/data/calendar.csv.gz) | Daily availability and stay limits |
| [reviews.csv.gz](https://data.insideairbnb.com/united-states/ny/new-york-city/2026-06-14/data/reviews.csv.gz) | Review dates and comments |
| [neighbourhoods.csv](https://data.insideairbnb.com/united-states/ny/new-york-city/2026-06-14/visualisations/neighbourhoods.csv) | Borough and neighbourhood names |

This project converts prices and dates, fills selected missing values, calculates price per guest and host experience, and aggregates the results for charts and model training. The [download script](download_data.py) saves the original CSVs locally in `data/raw/`.

## Dashboard

[![Streamlit overview with property filters, listing counts, prices, ratings and reviews](dashboard/assets/dashboard1.png)](dashboard/assets/dashboard1.png)

Start with **Room Type → Private room** on the overview. Narrow the price range, then download the filtered listings as a CSV. Open **Neighbourhood** and apply the same filters to see where those listings cluster on the map.

<details>
<summary><strong>Explore the dashboard pages</strong></summary>

| Page | What you can do |
| :--- | :--- |
| [Dataset](dashboard/pages/1_Dataset.py) | Inspect columns, missing values and summary statistics. |
| [Price Analytics](dashboard/pages/2_Price_Analytics.py) | Compare price distributions by room and property type. |
| [Neighbourhood](dashboard/pages/3_Neighbourhood.py) | Map listings and compare neighbourhood prices and ratings. |
| [Host Analysis](dashboard/pages/4_Host_Analysis.py) | Compare host portfolios, experience and Superhost status. |
| [Machine Learning](dashboard/pages/5_Machine_Learning.py) | Change the guest count, beds and other inputs to estimate a nightly price. |
| [Business Insights](dashboard/pages/6_Business_Insights.py) | Review price and review trends by room type. |

The dashboard applies its price filter to listings with known prices. The Dataset page shows the full warehouse table. Each page has its own filters.

</details>

<details>
<summary><strong>View price analytics and prediction screenshots</strong></summary>

| Price analytics | Price prediction |
| :---: | :---: |
| [![Price distribution charts](dashboard/assets/dashboard2.png)](dashboard/assets/dashboard2.png) | [![Prediction inputs and estimated price](dashboard/assets/dashboard3.png)](dashboard/assets/dashboard3.png) |

These screenshots show example sessions. The figures above use the June 2026 snapshot.

</details>

## Quick start

Run these commands from the project root with **Python 3.10 or newer** and **curl**. The download script retrieves the four source files and skips existing CSVs. The pipeline builds the SQLite warehouse, reports and model locally.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python download_data.py
python main.py
python -m streamlit run dashboard/app.py
```

Open [localhost:8501](http://localhost:8501) once Streamlit starts. For a terminal estimate, run `python predict.py` in the same environment and press Enter to accept each default.

<details>
<summary><strong>Windows PowerShell</strong></summary>

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python download_data.py
python main.py
python -m streamlit run dashboard/app.py
```

</details>

## Data pipeline

```mermaid
flowchart TD
    A["Listings · Calendar · Reviews · Neighbourhoods"] --> B["Profile and clean CSVs"]
    B --> C["Validate listings"]
    B --> D["Load four SQLite source tables"]
    B --> E["Engineer listing features"]
    E --> F["Transformed CSV"]
    F --> G["Build fact and dimension tables"]
    D --> H[("database/airbnb.db")]
    G --> H
    H --> I["Streamlit dashboard"]
    F --> J["Train random forest"]
    J --> I
    J --> K["Terminal predictor"]
    B --> L["Exploratory charts"]
    F --> M["Statistical summaries"]
    classDef accent fill:#b83346,stroke:#ff8475,color:#fff
    class F,I accent
```

<details>
<summary><strong>Rebuild from the four raw CSVs</strong></summary>

Run `python download_data.py` once to retrieve the [original files](#dataset-source). The dashboard reads the database generated at `database/airbnb.db`.

The rebuild replaces generated CSVs, database tables, reports and the model. With the environment activated, run

```bash
python main.py
python -m streamlit run dashboard/app.py
```

| Stage | Code | Output |
| :--- | :--- | :--- |
| Profile and clean | [Ingestion](src/ingestion.py) · [Cleaning](src/cleaning.py) | Input profiles and cleaned CSVs |
| Transform and validate | [Features](src/transformation.py) · [Checks](src/validation.py) | Price per guest, host tenure, review dates and a quality report |
| Store | [Source tables](src/database.py) · [Warehouse](src/warehouse.py) | SQLite tables in `database/airbnb.db` |
| Analyse | [Charts](src/analysis.py) · [Statistics](src/statistics_analysis.py) | Figures and summary tables in `reports/` |
| Train | [Random forest](src/ml_model.py) | Saved model and `reports/model_results.txt` |

The [exploration notebook](notebooks/01_Data_Exploration.ipynb) reads the raw files. The [SQL examples](sql/queries.sql) use the `listings` table created by the full run.

</details>

<details>
<summary><strong>Query the warehouse after running the pipeline</strong></summary>

The dashboard reads `fact_listings`, with one row per listing. The warehouse also creates `dim_host`, `dim_listing`, `dim_neighbourhood` and `dim_date`.

```sql
SELECT room_type,
       COUNT(*) AS priced_listings,
       ROUND(AVG(price), 2) AS mean_nightly_usd
FROM fact_listings
WHERE price IS NOT NULL
GROUP BY room_type
ORDER BY mean_nightly_usd DESC;
```

</details>

## Price model

The random forest uses 100 trees and a fixed 80/20 split of the 21,515 priced listings. The test set contains 4,303 listings.

| Mean absolute error | Root mean squared error | R² |
| :---: | :---: | :---: |
| **$162.61** | **$471.88** | **0.2037** |

The model explains about **20% of the variation** in test prices. Its mean absolute error is close to the citywide median price, so treat individual estimates as exploratory.

<details>
<summary><strong>See the seven inputs and feature importance</strong></summary>

The inputs are guest capacity, bedrooms, beds, annual availability, review rating, review count and host experience. When the host start date is missing, the pipeline uses the reported years as a host. Location and room type are outside the model.

[![Random forest feature importance for the seven inputs](docs/assets/feature-importance.png)](docs/assets/feature-importance.png)

[Training code](src/ml_model.py) · [Terminal predictor](predict.py)

</details>

---


[Back to top](#airbnb-market-intelligence)
