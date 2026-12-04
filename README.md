# 🏠 Airbnb Multi-City BI & AI Analytics

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![DAX](https://img.shields.io/badge/DAX-FF385C?style=for-the-badge)

## 📌 Project Overview

An end-to-end Business Intelligence and AI-powered analytics project designed to explore Airbnb rental markets across multiple international cities.

The project combines automated data preprocessing, SQL analytics, Power BI data modeling, DAX calculations and machine learning to support rental pricing analysis, market segmentation, host performance evaluation and customer experience analytics.

The objective is to transform raw rental marketplace data into structured, decision-ready business intelligence.

## 🚀 Project Highlights

- Multi-city analysis covering 10 cities in the supplied dataset.
- Six Power BI dashboard designs.
- 35 DAX measures for business KPI tracking.
- 22 business-focused SQL queries.
- Automated Python ETL pipeline.
- Random Forest nightly-price prediction.
- Host-group-separated model evaluation.
- Multi-table analytical data model.
- Currency-aware pricing analytics.
- Support for real-world extracts and synthetic demonstration datasets.

## 🎯 Business Objectives

- Analyze rental pricing across different markets.
- Identify high-value neighborhoods and property categories.
- Evaluate host performance and market concentration.
- Understand customer reviews and satisfaction indicators.
- Explore property availability and seasonal trends where calendar data is available.
- Predict listing asking prices using machine learning.
- Support data-driven rental marketplace decisions.

## 📊 Dashboard Design Previews

The following images represent proposed Power BI dashboard designs. They are AI-generated visual mockups containing illustrative values, not verified screenshots or analytical findings from the supplied datasets.

### 1. Executive Overview

![Executive Overview](dashboard-screenshots/executive-overview.png)

- Total listings, hosts and reviews
- City-wise market distribution
- Property segmentation
- Executive KPI tracking

### 2. Pricing Intelligence

![Pricing Intelligence](dashboard-screenshots/pricing-intelligence.png)

- Average and median nightly prices
- Neighborhood pricing analysis
- Room-type price segmentation
- Pricing distribution
- Revenue potential scenarios

### 3. Geographic Intelligence

![Geographic Intelligence](dashboard-screenshots/geographic-intelligence.png)

- Geographic listing distribution
- Neighborhood rankings
- Market concentration
- Location-based pricing opportunities

### 4. Host Performance

![Host Performance](dashboard-screenshots/host-performance.png)

- Host segmentation
- Superhost analysis
- Multi-property host performance
- Host concentration
- Property portfolio analysis

### 5. Availability & Seasonality

![Availability and Seasonality](dashboard-screenshots/availability-seasonality.png)

- Calendar availability analysis
- Seasonal pricing trends
- Weekday versus weekend analysis
- Availability heatmaps

Requires calendar data. Unavailable dates are not necessarily confirmed bookings.

### 6. Customer Experience

![Customer Experience](dashboard-screenshots/customer-experience.png)

- Customer review trends
- Listing rating analysis
- Neighborhood satisfaction indicators
- City-wise customer experience comparison

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Power BI | Business intelligence and visualization |
| DAX | Business metrics and calculated measures |
| Power Query | Data transformation and ingestion |
| Python | Data preprocessing and automation |
| Pandas | Data manipulation |
| NumPy | Numerical analysis |
| PostgreSQL | Business-focused SQL analytics |
| Scikit-learn | Machine learning |
| Random Forest | Nightly asking-price prediction |
| Jupyter Notebook | Exploratory data analysis |
| GitHub | Version control and documentation |

## 🏗️ Data Architecture

```mermaid
flowchart TD
    A[Airbnb Raw Datasets] --> B[Python ETL Pipeline]
    B --> C[Data Cleaning and Validation]
    C --> D[Processed Data Tables]
    D --> E[SQL Analytics]
    D --> F[Power Query]
    F --> G[Power BI Data Model]
    G --> H[DAX Measures]
    H --> I[Interactive BI Report]
    D --> J[Machine Learning Pipeline]
    J --> K[Price Prediction and Evaluation]
    I --> L[Business Decision Support]
    K --> L
```

## 🗃️ Data Model

The analytical model separates listing, host, location, calendar, review and date information to support structured filtering and aggregation.

```mermaid
erDiagram
    HOSTS ||--o{ LISTINGS : manages
    LOCATIONS ||--o{ LISTINGS : contains
    LISTINGS ||--o{ CALENDAR : has
    LISTINGS ||--o{ REVIEWS : receives
    DATES ||--o{ CALENDAR : filters
    DATES ||--o{ REVIEWS : filters
```

## 📈 Key Performance Indicators

| KPI | Description |
|---|---|
| Total Listings | Number of unique properties |
| Total Hosts | Number of unique hosts |
| Average Nightly Price | Mean listing asking price |
| Median Nightly Price | Median listing asking price |
| Total Reviews | Number of review records |
| Superhost Rate | Percentage of hosts with superhost status |
| Listings per Host | Average property portfolio size |
| Availability Rate | Share of available calendar nights |
| Market Concentration | Distribution of listings across markets |
| Revenue Potential | Hypothetical gross revenue scenario |

Pricing measures are currency-aware and return blank when incompatible currencies are selected together.

## 🤖 Machine Learning

The project includes a Random Forest regression pipeline designed to predict nightly listing asking prices.

The workflow includes:

- Data preprocessing
- Feature engineering
- Categorical feature encoding
- Host-group-separated training and testing
- Baseline model comparison
- Mean Absolute Error evaluation
- City-specific performance analysis

The model predicts asking prices rather than realized transaction prices. Model performance must be evaluated separately for each dataset.

## 📂 Dataset

The project supports three data workflows:

### Multi-City Dataset

Place the supplied datasets locally:

```text
Airbnb+Data/
├── Listings.csv
└── Reviews.csv
```

The listings extract contains 10 cities. Source URLs and snapshot dates were not supplied.

### Inside Airbnb

Additional public datasets can be obtained from:

https://insideairbnb.com/get-the-data/

Supported inputs include listings, calendar and reviews snapshots for New York, London and Paris.

### Synthetic Demonstration Dataset

The project also includes a reproducible synthetic data workflow containing:

| Metric | Records |
|---|---:|
| Listings | 600 |
| Hosts | 300 |
| Calendar Records | 54,000 |
| Reviews | 4,774 |
| Cities | 3 |

Synthetic data is intended for testing and demonstration, not real-world market conclusions.

## 📁 Repository Structure

```text
Airbnb-Multi-City-BI-Analytics/
├── Airbnb+Data/
├── data/
│   ├── raw/
│   ├── processed/
│   └── sources.csv
├── scripts/
│   ├── prepare.py
│   └── analyze.py
├── notebooks/
├── sql/
├── powerbi/
│   ├── measures.dax
│   ├── power_query.m
│   ├── theme.json
│   └── report_guide.md
├── dashboard-screenshots/
│   ├── executive-overview.png
│   ├── pricing-intelligence.png
│   ├── geographic-intelligence.png
│   ├── host-performance.png
│   ├── availability-seasonality.png
│   └── customer-experience.png
├── requirements.txt
└── README.md
```

Source extracts and generated record-level tables are intentionally excluded from the public repository.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Airbnb-Multi-City-BI-Analytics
```

### Step 2: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Prepare the Dataset

For the supplied multi-city dataset:

```bash
python scripts/prepare.py --uploaded
python scripts/analyze.py
```

For synthetic demonstration data:

```bash
python scripts/prepare.py --demo
python scripts/analyze.py
```

For separate Inside Airbnb snapshots, configure the paths in `data/sources.csv`, record the source URLs and snapshot dates, then run:

```bash
python scripts/prepare.py
python scripts/analyze.py
```

Do not combine synthetic and real-world inputs.

### Step 4: Configure Power BI

1. Open Power BI Desktop.
2. Create a text parameter named `DataFolder`.
3. Set its value to the absolute path of `data/processed/`.
4. Create the six queries using `powerbi/power_query.m`.
5. Configure column data types.
6. Apply transformations.
7. Create single-direction, one-to-many relationships.
8. Mark Dates as the date table.
9. Add the DAX measures from `powerbi/measures.dax`.
10. Import `powerbi/theme.json`.
11. Build the report using `powerbi/report_guide.md`.
12. Save the report locally as `Airbnb.pbix`.

## 💼 Business Applications

This project demonstrates analytics capabilities applicable to:

- Rental and subscription businesses
- Hospitality marketplaces
- E-commerce platforms
- Product analytics
- Business operations
- Pricing strategy
- Customer experience analytics
- Marketplace intelligence
- Inventory and availability planning

## ⚠️ Data Limitations

- The supplied multi-city extracts do not contain calendar records.
- Calendar-derived metrics are unavailable for those extracts.
- Reviews cannot be treated as confirmed bookings.
- Unavailable calendar dates do not establish actual occupancy.
- Cross-currency pricing comparisons require documented exchange rates.
- Listing snapshots cannot establish historical listing growth.
- Revenue scenarios assume 50% occupancy and 365 days and do not represent actual revenue.
- Synthetic coordinates are intentionally excluded.
- Machine learning performance does not guarantee future prediction accuracy.
- Dashboard design previews contain illustrative values.
- The native Power BI PBIX report is not included.

## 🔮 Future Enhancements

- Automated Airbnb dataset refresh
- Documented foreign exchange conversion
- Advanced pricing optimization
- AI-generated business insight summaries
- Customer review sentiment analysis
- Interactive geographic intelligence
- Automated KPI anomaly detection
- Power BI Service deployment
- Scheduled reporting workflows

## 📌 Project Status

| Component | Status |
|---|---|
| Data preprocessing pipeline | Implemented |
| SQL analytics queries | Written |
| DAX measure library | Written |
| Machine learning pipeline | Implemented |
| Power BI theme | Created |
| Dashboard design previews | Created |
| Native Power BI report | Implementation and validation pending |

## 👨‍💻 Author

**MD Taukeer Khan**

B.Tech — Electrical Engineering  
Bhagalpur College of Engineering

Interested in Data Analytics, Business Intelligence, Artificial Intelligence, Product Analytics and Machine Learning.

- GitHub: https://github.com/Taukeer1256
- LinkedIn: https://www.linkedin.com/in/taukeer-khan/

---

⭐ If you find this project useful, consider starring the repository.

*Independent educational portfolio project. Not affiliated with or endorsed by Airbnb.*
