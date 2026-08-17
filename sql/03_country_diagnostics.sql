-- Optional country-level diagnostics.
-- Requires countries(user_id, country).

WITH clean AS (
    SELECT a.*
    FROM ab_data a
    WHERE (a.group = 'control' AND a.landing_page = 'old_page')
       OR (a.group = 'treatment' AND a.landing_page = 'new_page')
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
    c.country,
    d.group,
    COUNT(*) AS users,
    SUM(d.converted) AS conversions,
    AVG(d.converted) AS conversion_rate
FROM dedup d
JOIN countries c ON d.user_id = c.user_id
WHERE d.rn = 1
GROUP BY c.country, d.group
ORDER BY c.country, d.group;
