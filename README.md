# 🏠 Airbnb Multi-City BI & AI Analytics

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![DAX](https://img.shields.io/badge/DAX-FF385C?style=for-the-badge)

## 📌 Project Overview

Airbnb Multi-City BI & AI Analytics is an end-to-end business intelligence and predictive analytics project designed to analyze rental marketplace performance across international cities.

The project integrates automated data processing, SQL analytics, Power BI, DAX, and machine learning to explore rental pricing, geographic market distribution, host performance, property availability, and customer experience.

The primary objective is to transform raw marketplace data into structured, actionable business intelligence that supports data-driven decision-making.

---

## 🚀 Project Highlights

- Multi-city rental market analysis covering 10 international cities.
- Six professionally designed Power BI dashboard layouts.
- 35 DAX measures for business KPI tracking.
- 22 business-focused SQL queries.
- Automated ETL pipeline using Python and Pandas.
- Multi-table analytical data model.
- Random Forest regression for nightly-price prediction.
- Currency-aware pricing analytics.
- Host-group-separated model evaluation.
- Reproducible data processing workflows.
- Airbnb-inspired dashboard design system.

---

## 🎯 Business Objectives

- Understand rental marketplace dynamics across multiple cities.
- Identify pricing patterns and market opportunities.
- Analyze property categories and neighborhood performance.
- Evaluate host performance and market concentration.
- Understand customer reviews and satisfaction indicators.
- Explore seasonal availability patterns where calendar data is available.
- Predict nightly listing prices using machine learning.
- Support strategic pricing and operational decision-making.

---

## 📊 Dashboard Previews

The dashboard designs showcase the proposed analytical interface for Airbnb's multi-city rental marketplace.

Each page follows a consistent Airbnb-inspired design system focused on intuitive navigation, clear visualization, business KPI tracking, and decision support. Preview metrics are illustrative and represent the intended report layout.

### 1. Executive Overview

![Executive Overview](dashboard-screenshots/executive-overview.png)

Provides a centralized overview of marketplace activity and key business indicators.

**Key features:**

- Total property listings
- Total hosts
- Total customer reviews
- City-wise market distribution
- Room-type segmentation
- Executive KPI cards
- Market-level filtering

### 2. Pricing Intelligence

![Pricing Intelligence](dashboard-screenshots/pricing-intelligence.png)

Explores rental pricing patterns across cities, neighborhoods, and property categories.

**Key features:**

- Average nightly price
- Median nightly price
- Price distribution
- Neighborhood pricing analysis
- Room-type price comparison
- Pricing segmentation
- Revenue potential scenarios

### 3. Geographic Intelligence

![Geographic Intelligence](dashboard-screenshots/geographic-intelligence.png)

Explores geographical listing distribution and neighborhood-level market concentration.

**Key features:**

- Geographic property distribution
- Neighborhood rankings
- City-level market segmentation
- Location-based pricing analysis
- Market concentration indicators
- Geographic filtering

### 4. Host Performance

![Host Performance](dashboard-screenshots/host-performance.png)

Evaluates host characteristics, property portfolios, and marketplace participation.

**Key features:**

- Total unique hosts
- Superhost segmentation
- Average listings per host
- Host performance rankings
- Multi-property host analysis
- Host concentration metrics

### 5. Availability & Seasonality

![Availability and Seasonality](dashboard-screenshots/availability-seasonality.png)

Designed to explore calendar availability and seasonal rental patterns when calendar data is available.

**Key features:**

- Calendar availability trends
- Monthly availability analysis
- Seasonal pricing patterns
- Weekday versus weekend comparison
- Calendar heatmaps
- Availability segmentation

### 6. Customer Experience

![Customer Experience](dashboard-screenshots/customer-experience.png)

Explores customer feedback, listing ratings, and review activity.

**Key features:**

- Total customer reviews
- Average listing ratings
- Review trends
- Rating distribution
- Neighborhood satisfaction indicators
- City-wise customer experience analysis

---

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Power BI | Business intelligence and visualization |
| DAX | KPI calculations and business measures |
| Power Query | Data ingestion and transformation |
| Python | Data processing and automation |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical computation |
| PostgreSQL | Business-focused SQL analytics |
| Scikit-learn | Machine learning |
| Random Forest | Nightly-price prediction |
| Matplotlib | Exploratory data visualization |
| Jupyter Notebook | Exploratory data analysis |
| Git & GitHub | Version control and documentation |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Airbnb Raw Datasets] --> B[Python ETL Pipeline]
    B --> C[Data Cleaning and Validation]
    C --> D[Processed Data Tables]
    D --> E[SQL Analytics]
    D --> F[Power Query]
    F --> G[Power BI Data Model]
    G --> H[DAX Measures]
    H --> I[Business Intelligence Report]
    D --> J[Machine Learning Pipeline]
    J --> K[Price Prediction]
    I --> L[Business Decision Support]
    K --> L
```

---

## 🗃️ Data Model

The project uses a structured analytical data model with one-to-many relationships to support efficient filtering, aggregation, and business reporting.

```mermaid
erDiagram
    HOSTS ||--o{ LISTINGS : manages
    LOCATIONS ||--o{ LISTINGS : contains
    LISTINGS ||--o{ CALENDAR : has
    LISTINGS ||--o{ REVIEWS : receives
    DATES ||--o{ CALENDAR : filters
    DATES ||--o{ REVIEWS : filters
```

### Data Tables

| Table | Description |
|---|---|
| Listings | Property information and nightly prices |
| Hosts | Host-level attributes |
| Locations | City and neighborhood information |
| Calendar | Daily pricing and availability |
| Reviews | Customer review records |
| Dates | Date dimension for time-based analytics |

---

## 📈 Key Performance Indicators

| KPI | Business Purpose |
|---|---|
| Total Listings | Marketplace inventory |
| Total Hosts | Host participation |
| Average Nightly Price | Rental pricing analysis |
| Median Nightly Price | Typical listing price |
| Total Reviews | Customer engagement |
| Average Rating | Customer satisfaction indicator |
| Superhost Rate | Host quality indicator |
| Listings per Host | Host portfolio analysis |
| Availability Rate | Calendar inventory availability |
| Market Concentration | Marketplace distribution |
| Neighborhood Ranking | Geographic performance |
| Revenue Potential | Hypothetical revenue scenarios |

The project uses currency-aware measures to prevent misleading comparisons across different local currencies.

---

## 🔍 SQL Analytics

The project contains 22 SQL queries designed to address business-focused analytical questions.

### SQL concepts covered

- Joins
- Common Table Expressions (CTEs)
- Window functions
- Aggregate functions
- Ranking functions
- Conditional aggregation
- Data segmentation
- Subqueries
- Data quality validation
- Time-series aggregation

### Business use cases

- City-wise listing distribution
- Neighborhood pricing analysis
- Host performance evaluation
- Property category segmentation
- Customer review trends
- Market concentration analysis
- Calendar availability analysis

---

## 🤖 Machine Learning

The project incorporates a Random Forest regression pipeline to predict nightly property asking prices based on available listing characteristics.

### Machine Learning Workflow

```mermaid
flowchart LR
    A[Listing Data] --> B[Preprocessing]
    B --> C[Feature Engineering]
    C --> D[Host-Grouped Data Split]
    D --> E[Random Forest]
    E --> F[Model Evaluation]
    F --> G[Price Prediction]
```

### Model Features

Depending on dataset availability, the model uses:

- City
- Neighborhood
- Room type
- Property characteristics
- Accommodation capacity
- Host attributes
- Review-related indicators

### Evaluation Strategy

- Host-group-separated training and testing
- Mean Absolute Error (MAE)
- Baseline model comparison
- City-specific evaluation
- Data leakage prevention

The model predicts listing asking prices rather than realized booking prices.

---

## 📂 Dataset

The project supports three independent data workflows.

### Multi-City Airbnb Dataset

The supplied dataset includes listings and reviews covering 10 international cities.

```text
Airbnb+Data/
├── Listings.csv
└── Reviews.csv
```

Source URLs and snapshot dates were not supplied with these extracts.

### Inside Airbnb Dataset

Additional datasets can be obtained from:

https://insideairbnb.com/get-the-data/

The separate snapshot workflow supports:

- New York
- London
- Paris

Supported files include detailed listings, calendar records, and customer reviews.

### Demonstration Dataset

A reproducible synthetic dataset is available for testing the analytical pipeline.

| Dataset | Records |
|---|---:|
| Property Listings | 600 |
| Unique Hosts | 300 |
| Calendar Records | 54,000 |
| Customer Reviews | 4,774 |
| Cities | 3 |

Demonstration records are intended for development and testing rather than real-world market conclusions.

---

## 📁 Repository Structure

```text
Airbnb-Multi-City-BI-Analytics/
│
├── Airbnb+Data/
│   ├── Listings.csv
│   └── Reviews.csv
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── sources.csv
│
├── scripts/
│   ├── prepare.py
│   └── analyze.py
│
├── notebooks/
│
├── sql/
│
├── powerbi/
│   ├── measures.dax
│   ├── power_query.m
│   ├── theme.json
│   └── report_guide.md
│
├── dashboard-screenshots/
│   ├── executive-overview.png
│   ├── pricing-intelligence.png
│   ├── geographic-intelligence.png
│   ├── host-performance.png
│   ├── availability-seasonality.png
│   └── customer-experience.png
│
├── documentation/
├── requirements.txt
├── .gitignore
└── README.md
```

Source extracts and generated record-level tables are intentionally excluded from the public repository. Add the required datasets locally before executing the pipeline.

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3
- Power BI Desktop
- Git
- VS Code or Jupyter Notebook
- PostgreSQL (optional for SQL execution)

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Airbnb-Multi-City-BI-Analytics
```

### Step 2: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Run the Data Pipeline

For the supplied multi-city dataset:

```bash
python scripts/prepare.py --uploaded
python scripts/analyze.py
```

For the demonstration dataset:

```bash
python scripts/prepare.py --demo
python scripts/analyze.py
```

For separate Inside Airbnb snapshots, configure the file paths in `data/sources.csv` and record the source URLs and snapshot dates.

```bash
python scripts/prepare.py
python scripts/analyze.py
```

Keep demonstration and real-data workflows separate.

### Step 4: Configure Power BI

1. Open Power BI Desktop.
2. Navigate to Home → Transform Data.
3. Create a text parameter named `DataFolder`.
4. Enter the absolute path of the `data/processed/` directory.
5. Create the six queries using `powerbi/power_query.m`.
6. Configure the required data types.
7. Apply the transformations.
8. Create the table relationships.
9. Mark Dates as the date table.
10. Add the measures from `powerbi/measures.dax`.
11. Import `powerbi/theme.json`.
12. Follow `powerbi/report_guide.md` to build the report.
13. Save the completed report locally as `Airbnb.pbix`.

### Step 5: Configure Relationships

| Primary Table | Related Table | Relationship Key |
|---|---|---|
| Hosts | Listings | host_key |
| Locations | Listings | location_key |
| Listings | Calendar | listing_key |
| Listings | Reviews | listing_key |
| Dates | Calendar | date |
| Dates | Reviews | date |

Use single-direction, one-to-many relationships.

Do not connect the Dates table directly to the Listings snapshot.

---

## 🎨 Dashboard Design System

| Element | Color |
|---|---|
| Primary | #FF385C |
| Secondary | #222222 |
| Background | #F7F7F7 |
| Cards | #FFFFFF |
| Positive Indicators | #008A05 |
| Negative Indicators | #C13515 |

The report design incorporates:

- Consistent typography
- KPI cards
- Sidebar navigation
- Dynamic slicer layouts
- Interactive visualization specifications
- Conditional formatting specifications
- Geographic visualizations
- Business-focused reporting layouts

---

## 💼 Business Applications

The analytical framework can be applied to:

- Rental and subscription businesses
- Hospitality marketplaces
- E-commerce platforms
- Pricing strategy
- Product analytics
- Business operations
- Customer experience management
- Inventory planning
- Marketplace intelligence
- Revenue strategy

---

## 🧠 Skills Demonstrated

- Business Intelligence
- Data Analytics
- Business Analytics
- Product Analytics
- Exploratory Data Analysis
- Data Cleaning and Transformation
- ETL Pipeline Development
- SQL Analytics
- Data Modeling
- DAX Programming
- KPI Reporting
- Dashboard Design
- Predictive Analytics
- Machine Learning
- Business Problem Solving
- Technical Documentation

---

## 📋 Project Status

| Component | Status |
|---|---|
| Data preprocessing pipeline | Implemented |
| Data model | Designed |
| SQL analytics library | Developed |
| DAX measure library | Developed |
| Machine learning pipeline | Implemented |
| Power BI theme | Completed |
| Dashboard design | Completed |
| Interactive Power BI report | Implementation in progress |

---

## ⚠️ Analytical Considerations

- Pricing metrics are maintained in their respective local currencies.
- Mixed-currency pricing measures return blank unless a valid conversion workflow is implemented.
- The supplied listings and reviews extracts do not include calendar records.
- Calendar-dependent rates and prices are unavailable for those extracts.
- Reviews are not equivalent to confirmed bookings.
- Unavailable calendar dates do not establish actual occupancy.
- Listing snapshots cannot establish historical listing growth.
- Revenue potential represents a hypothetical scenario assuming 50% occupancy over 365 days.
- Model predictions represent asking prices rather than actual transaction prices.
- Dashboard previews contain illustrative metrics.
- The native Power BI report is assembled and saved locally.

---

## 🔮 Future Enhancements

- Automated dataset refresh pipeline
- Power BI Service deployment
- Currency conversion and normalization
- Advanced pricing optimization
- Customer review sentiment analysis
- AI-powered business insight generation
- Automated KPI anomaly detection
- Advanced geographic intelligence
- Scheduled business reporting
- Time-series forecasting

---

## 👨‍💻 Author

**MD Taukeer Khan**

B.Tech — Electrical Engineering  
Bhagalpur College of Engineering

Passionate about Data Analytics, Business Intelligence, Artificial Intelligence, Product Analytics, and Machine Learning.

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Taukeer1256)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/taukeer-khan/)

---

## ⭐ Support

If you find this project useful, consider giving the repository a star.

**Transforming raw data into meaningful business intelligence.**

*Independent educational and portfolio project. Not affiliated with or endorsed by Airbnb.*
