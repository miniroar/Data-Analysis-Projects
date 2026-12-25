-- Music store sales analysis (SQLite, Chinook sample database)

-- 1. Revenue and orders by country (JOIN not needed, grouping)
SELECT BillingCountry AS country, COUNT(*) AS orders, ROUND(SUM(Total),2) AS revenue
FROM Invoice GROUP BY BillingCountry ORDER BY revenue DESC LIMIT 10;

-- 2. Top genres by revenue (multi-table JOIN)
SELECT g.Name AS genre, ROUND(SUM(il.UnitPrice*il.Quantity),2) AS revenue
FROM InvoiceLine il
JOIN Track t ON t.TrackId = il.TrackId
JOIN Genre g ON g.GenreId = t.GenreId
GROUP BY g.Name ORDER BY revenue DESC LIMIT 10;

-- 3. Top 3 customers in each country (CTE + window function)
WITH spend AS (
  SELECT c.Country, c.FirstName || ' ' || c.LastName AS customer, SUM(i.Total) AS total
  FROM Customer c JOIN Invoice i ON i.CustomerId = c.CustomerId
  GROUP BY c.CustomerId
), ranked AS (
  SELECT *, RANK() OVER (PARTITION BY Country ORDER BY total DESC) AS rnk FROM spend
)
SELECT Country, customer, ROUND(total,2) AS total, rnk FROM ranked
WHERE rnk <= 3 ORDER BY Country, rnk;

-- 4. Monthly revenue with running total (window function)
WITH m AS (
  SELECT strftime('%Y-%m', InvoiceDate) AS month, SUM(Total) AS revenue
  FROM Invoice GROUP BY month
)
SELECT month, ROUND(revenue,2) AS revenue,
       ROUND(SUM(revenue) OVER (ORDER BY month),2) AS running_total
FROM m ORDER BY month;
