SELECT *
FROM dim_fund
LIMIT 10;

SELECT COUNT(*) AS total_funds
FROM dim_fund;

SELECT
category,
COUNT(*) AS total_funds
FROM dim_fund
GROUP BY category
ORDER BY total_funds DESC;

SELECT
amfi_code,
aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

SELECT
AVG(nav) AS average_nav
FROM fact_nav;

SELECT
MAX(nav) AS highest_nav
FROM fact_nav;

SELECT
MIN(nav) AS lowest_nav
FROM fact_nav;

SELECT
transaction_type,
COUNT(*) AS total_transactions
FROM fact_investor
GROUP BY transaction_type;

SELECT
state,
COUNT(*) AS total_transactions
FROM fact_investor
GROUP BY state
ORDER BY total_transactions DESC;

SELECT
amfi_code,
expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;