# Data Dictionary

## Table: dim_fund

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | INTEGER | Unique AMFI code for each mutual fund |
| scheme_name | TEXT | Name of the mutual fund scheme |
| fund_house | TEXT | Asset Management Company |
| category | TEXT | Fund category |
| plan | TEXT | Plan type (Growth/Direct/Regular) |

---

## Table: dim_date

| Column | Data Type | Description |
|---------|-----------|-------------|
| transaction_date | TEXT | Date of transaction or NAV |

---

## Table: fact_nav

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | INTEGER | Fund identifier |
| transaction_date | TEXT | NAV date |
| nav | REAL | Net Asset Value |

---

## Table: fact_investor

| Column | Data Type | Description |
|---------|-----------|-------------|
| investor_id | INTEGER | Unique investor ID |
| transaction_date | TEXT | Date of transaction |
| amfi_code | INTEGER | Fund identifier |
| transaction_type | TEXT | SIP, Lumpsum, or Redemption |
| amount_inr | REAL | Transaction amount in INR |
| state | TEXT | Investor's state |
| city | TEXT | Investor's city |
| city_tier | TEXT | T30 or B30 classification |
| age_group | TEXT | Investor age group |
| gender | TEXT | Investor gender |
| annual_income_lakh | REAL | Annual income (Lakhs) |
| payment_mode | TEXT | Payment method |
| kyc_status | TEXT | KYC verification status |

---

## Table: fact_performance

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | INTEGER | Fund identifier |
| return_1yr_pct | REAL | One-year return percentage |
| return_3yr_pct | REAL | Three-year return percentage |
| return_5yr_pct | REAL | Five-year return percentage |
| benchmark_3yr_pct | REAL | Benchmark three-year return |
| alpha | REAL | Alpha performance metric |
| beta | REAL | Beta risk metric |
| sharpe_ratio | REAL | Risk-adjusted return ratio |
| sortino_ratio | REAL | Downside risk-adjusted return ratio |
| std_dev_ann_pct | REAL | Annualized standard deviation |
| max_drawdown_pct | REAL | Maximum drawdown percentage |
| aum_crore | REAL | Assets Under Management (Crores) |
| expense_ratio_pct | REAL | Expense ratio percentage |
| morningstar_rating | INTEGER | Morningstar rating |
| risk_grade | TEXT | Risk category |