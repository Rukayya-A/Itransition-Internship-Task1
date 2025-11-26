CREATE TABLE summary_table AS
WITH trans AS (
    SELECT
        year,
        CASE
            WHEN price LIKE '$%' THEN CAST(SUBSTR(price, 2) AS REAL)
            WHEN price LIKE '€%' THEN CAST(SUBSTR(price, 2) AS REAL) * 1.2
            ELSE NULL
        END AS price_usd
    FROM books
)
SELECT
    year AS publication_year,
    COUNT(*) AS book_count,
    ROUND(AVG(price_usd), 2) AS average_price_usd
FROM trans
GROUP BY year
ORDER BY publication_year;
