# Retail Store Sales — EDA & Insights Dashboard

Exploratory data analysis of 12,575 retail transactions (2022–2024), covering
data cleaning, customer behavior, category performance, and seasonal trends —
presented as an interactive Streamlit dashboard.

## Dataset
[Retail Store Sales — Dirty Data for Cleaning Training](https://www.kaggle.com/datasets/ahmedmohamed2003/retail-store-sales-dirty-for-data-cleaning)
(Kaggle). Intentionally messy: missing values, inconsistent entries, and
`Total Spent` values that don't always match `Price Per Unit × Quantity`.

- 12,575 rows, 11 raw columns
- Categories: Beverages, Butchers, Food, Furniture, Milk Products, Patisserie,
  Electric Household Essentials, Computers & Electric Accessories
- Payment methods: Cash, Credit Card, Digital Wallet
- Channels: Online, In-store

## Project structure
```
retail-store-sales-eda/
├── data/
│   ├── raw/                     # original, untouched CSV
│   └── processed/                # cleaned CSV used by the dashboard
├── notebooks/
│   └── 011eda.ipynb              # step-by-step cleaning + EDA notebook
├── app.py                        # Streamlit dashboard
├── requirements.txt
└── README.md
```

## Data cleaning approach
- `Price Per Unit`, `Quantity`, and `Total Spent` are mathematically linked
  (`Total = Price × Quantity`). Where two of the three were known, the third
  was reconstructed exactly instead of being mean-imputed. Only rows missing
  two or more of these were filled with the column mean.
- Missing `Item` values were labeled `"Unknown"` rather than dropped, since
  Category was still available.
- Missing `Discount Applied` values were labeled `"Unknown"` (a boolean flag
  shouldn't be mean-imputed into a fractional value).
- `Transaction Date` was parsed to datetime; `Month` and `DayOfWeek` columns
  were derived for time-based analysis.



## Key insights
- **Butchers** is the top revenue category (~$217K); **Milk Products** is the
  lowest (~$189K) — roughly a 15% gap between best and worst category.
- **CUST_24** and **CUST_05** are top-5 in both total spend *and* transaction
  frequency — the highest-value customers are repeat buyers, not one-time
  big spenders. This is a natural loyalty-program target segment.
- The top 10% of customers account for ~13% of total revenue — spend is
  fairly evenly distributed across the customer base rather than
  concentrated in a few whales.
- Discount usage has almost no effect on average transaction value
  (~$130 with or without a discount applied).
- **Friday** is the highest-selling day of the week; **Monday** the lowest.
- Online and in-store channels perform almost identically in both revenue
  and average transaction size.


## Dashboard overview
![Dashboard output 1](output/dashboard1.png)
![Dashboard output 2](output/dashboard2.png)
![Dashboard output 3](output/dashboard3.png)

## Running the dashboard
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Tech stack
Python, pandas, NumPy, Matplotlib, Seaborn, Streamlit, Jupyter
