-- SQLite-style exploratory checks.
-- Adjust table name/schema if using another SQL engine.

SELECT COUNT(*) AS rows FROM ab_data;

SELECT COUNT(DISTINCT user_id) AS unique_users
FROM ab_data;

SELECT
    SUM(CASE WHEN converted IS NULL THEN 1 ELSE 0 END) AS missing_converted,
    SUM(CASE WHEN group IS NULL THEN 1 ELSE 0 END) AS missing_group,
    SUM(CASE WHEN landing_page IS NULL THEN 1 ELSE 0 END) AS missing_landing_page
FROM ab_data;

SELECT
    group,
    landing_page,
    COUNT(*) AS rows
FROM ab_data
GROUP BY group, landing_page
ORDER BY group, landing_page;

SELECT COUNT(*) AS duplicate_user_rows
FROM (
    SELECT user_id
    FROM ab_data
    GROUP BY user_id
    HAVING COUNT(*) > 1
);
