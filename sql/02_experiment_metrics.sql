-- Primary KPI after applying experiment-integrity rules.
WITH clean AS (
    SELECT *
    FROM ab_data
    WHERE (group = 'control' AND landing_page = 'old_page')
       OR (group = 'treatment' AND landing_page = 'new_page')
),
dedup AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY user_id
               ORDER BY timestamp
           ) AS rn
    FROM clean
)
SELECT
    group,
    COUNT(*) AS users,
    SUM(converted) AS conversions,
    AVG(converted) AS conversion_rate
FROM dedup
WHERE rn = 1
GROUP BY group;
